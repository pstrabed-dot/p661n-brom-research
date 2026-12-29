#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verifikasi READ-ONLY P661N (Itel P55 5G, MT6833) - Paket A, 29 Des 2026.

Yang dilakukan skrip ini, dan hanya ini:
  1. Memantau enumerasi port COM, mencatat VID/PID + timing kemunculan.
  2. Handshake preloader (PID 0x2000) / BROM (PID 0x0003) gaya AIO:
     byte 0xA0 terpisah untuk preloader, lalu A0 0A 50 05 dengan gema
     TERBALIK (5F F5 AF FA), retry 5x.
  3. Baca HW code (0xFD), target config (0xD8), chip ID/MEID (0xE1).
  4. Baca BOOT_MISC0 di 0x1001A080 lewat usbdl READ32 (0xD1), count=1.
     Alamat ini satu-satunya register di whitelist read preloader
     selain WDT dan SRAM (fuzz-preloader-protokol.md §4).
  5. OPSIONAL, hanya bila --hrid diberikan: kirim DA1 stok terpin hash
     (SEND_DA 0xD7 + JUMP_DA 0xD5, DA hidup di SRAM saja), sinkron DA1,
     BOOT_TO DA2 stok (terpotong sig), lalu devctrl GET_DEV_FW_INFO
     0x040013 untuk membaca struct challenge 0x44 byte (HRID di +0x14).
     HRID TIDAK bisa dibaca dari usbdl preloader: efuse 0x11C10140 di
     luar whitelist, dan 0x40013 hanya terdaftar di DA2 pra-SLA.
     Tanpa --hrid, skrip berhenti sesudah langkah 4 dan menyatakan
     HRID belum dibaca. Itu disengaja, bukan kegagalan.

Yang TIDAK PERNAH dilakukan skrip ini:
  - Tulis register/memori (WRITE32 0xD4, WRITE16 0xA1/0xD3 dilarang).
  - Tulis PMIC (0xC7), reset/power (0x80), dramtest proinfo (0x95).
  - Tulis/hapus partisi DA (DOWNLOAD/WRITE_DATA/FORMAT/dll).
  - Kirim EMSG/auth apa pun (SET_REMOTE_SEC_POLICY 0x02000B dilarang;
    skrip ini tidak menyentuh SLA, tidak membakar percobaan SLA).
  - Force-BROM / tulis BOOT_MISC0. Nilai BOOT_MISC0 hanya DIBACA.

Transport: pyserial di atas driver MediaTek USB VCOM (port COM).
Alasan pilihan ini ada di README-SKRIP.md (singkatnya: itu driver yang
sudah dipakai SP Flash Tool/Phoenix di Windows; pyusb/libusb menuntut
penggantian driver ke WinUSB yang justru merusak jalur VCOM itu).

Pola protokol diport dari kode yang sudah ada di workspace:
  - files/AIO-BROM-PC-P661N.zip -> aio-brom-pc/brom_core.py
    (handshake, READ32, SEND_DA/JUMP_DA, ekstrak DA1, pin hash DA).
  - DaSessionClient.kt / DaSessionLogic.kt AIO (framing paket DA
    header 12 byte magic 0xFEEEEEEF, sinkron DA1, BOOT_TO, devctrl).
Status bukti: BELUM teruji di perangkat. Uji offline ada di
test_verifikasi_readonly.py (perangkat palsu di memori).

Contoh pakai (Windows, di folder ini):
  py verifikasi_readonly_p661n.py                 # pantau, colok HP
  py verifikasi_readonly_p661n.py --hrid --da MT6833_2.bin
  py verifikasi_readonly_p661n.py --port COM7 --stage preloader
  py verifikasi_readonly_p661n.py --list-ports
Semua log masuk ke logs/verifikasi-YYYYMMDD-HHMMSS.log (+ .json ringkas).
"""

import argparse
import hashlib
import json
import struct
import sys
import time
from datetime import datetime
from pathlib import Path

# ---------------------------------------------------------------- konstanta

VID_MEDIATEK = 0x0E8D
PID_BROM = 0x0003
PID_PRELOADER = 0x2000
PID_DA_MODE = 0x2001

HW_CODE_MT6833 = 0x0989
BOOT_MISC0_ADDR = 0x1001A080
USBDL_MAGIC = 0x444C0000
USBDL_TIMEOUT_MASK = 0x0000FFFC
USBDL_BIT_EN = 0x1
USBDL_BIT_BROM = 0x2

HANDSHAKE_BYTES = bytes([0xA0, 0x0A, 0x50, 0x05])
HANDSHAKE_MAX_ATTEMPTS = 5
HANDSHAKE_RETRY_PAUSE_S = 0.025

# Perintah usbdl yang BOLEH dikirim skrip ini. Di luar daftar ini =
# tidak ada di kode, jadi mustahil terkirim.
CMD_GET_TARGET_CONFIG = 0xD8
CMD_READ32 = 0xD1
CMD_GET_ME_ID = 0xE1
CMD_GET_HW_CODE = 0xFD
CMD_SEND_DA = 0xD7   # hanya jalur --hrid, DA terpin hash saja
CMD_JUMP_DA = 0xD5   # hanya jalur --hrid
USBDL_ALLOWED = frozenset([
    CMD_GET_TARGET_CONFIG, CMD_READ32, CMD_GET_ME_ID, CMD_GET_HW_CODE,
    CMD_SEND_DA, CMD_JUMP_DA,
])
# Nama untuk log/audit. Perintah ini TIDAK PERNAH dikirim.
USBDL_FORBIDDEN = {
    0x80: "reset/power", 0x95: "dramtest proinfo (tulis storage)",
    0xA1: "write16", 0xD3: "write16+status", 0xD4: "write32",
    0xC7: "write PMIC",
}

DA_SHA256_PIN = "fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02"
DA1_LOAD_ADDR = 0x00200000
DA2_LOAD_ADDR = 0x40000000

# DA XFlash: framing + kode yang boleh dikirim.
PACKET_MAGIC = 0xFEEEEEEF
DATA_TYPE_FLOW = 1
DATA_TYPE_MESSAGE = 2
SYNC_SIGNAL = 0x434E5953
SYNC_BYTE = 0xC0

DA_CMD_BOOT_TO = 0x010008
DA_CMD_DEVICE_CTRL = 0x010009
DA_CMD_SETUP_ENVIRONMENT = 0x010100
DA_CMD_SETUP_HW_INIT_PARAMS = 0x010101
DEVCTRL_GET_CONNECTION_AGENT = 0x04000A
DEVCTRL_SET_CHECKSUM_LEVEL = 0x020003  # mesin sesi DA1, nilai 0 saja
DEVCTRL_GET_PACKET_LENGTH = 0x040007
DEVCTRL_SLA_ENABLED_STATUS = 0x040016
DEVCTRL_GET_DEV_FW_INFO = 0x040013     # <-- HRID ada di sini (DA2)
DA_ALLOWED = frozenset([
    DA_CMD_BOOT_TO, DA_CMD_DEVICE_CTRL, DA_CMD_SETUP_ENVIRONMENT,
    DA_CMD_SETUP_HW_INIT_PARAMS, DEVCTRL_GET_CONNECTION_AGENT,
    DEVCTRL_SET_CHECKSUM_LEVEL, DEVCTRL_GET_PACKET_LENGTH,
    DEVCTRL_SLA_ENABLED_STATUS, DEVCTRL_GET_DEV_FW_INFO,
])
DA_FORBIDDEN = {
    0x010001: "DOWNLOAD (tulis partisi)", 0x010003: "FORMAT",
    0x010004: "WRITE_DATA", 0x010006: "FORMAT_PARTITION",
    0x010007: "SHUTDOWN", 0x01000E: "WRITE_EFUSE",
    0x02000B: "SET_REMOTE_SEC_POLICY (EMSG/auth - DILARANG di skrip ini)",
}

CHALLENGE_SIZE = 0x44
CHALLENGE_VERSION = 0x00010005
HRID_OFFSET = 0x14
HRID_SIZE = 16


# ---------------------------------------------------------------- log

class Logger:
    """Log ke layar + file bertimestamp. Baris: [jam] [+detik] pesan."""

    def __init__(self, log_dir):
        self.t0 = time.monotonic()
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        log_dir = Path(log_dir)
        log_dir.mkdir(parents=True, exist_ok=True)
        self.path = log_dir / ("verifikasi-%s.log" % stamp)
        self.json_path = log_dir / ("verifikasi-%s.json" % stamp)
        self._fh = open(self.path, "a", encoding="utf-8")
        self.result = {"started": datetime.now().isoformat(timespec="seconds")}

    def log(self, msg):
        line = "[%s] [+%7.3fs] %s" % (
            datetime.now().strftime("%H:%M:%S.%f")[:-3],
            time.monotonic() - self.t0, msg)
        print(line, flush=True)
        self._fh.write(line + "\n")
        self._fh.flush()

    def set(self, key, value):
        self.result[key] = value

    def finish(self):
        self.result["finished"] = datetime.now().isoformat(timespec="seconds")
        self.result["log_file"] = str(self.path)
        with open(self.json_path, "w", encoding="utf-8") as fh:
            json.dump(self.result, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        self.log("Ringkasan JSON: %s" % self.json_path)
        self._fh.close()


# ---------------------------------------------------------------- parsing murni

def classify(vid, pid):
    if vid == VID_MEDIATEK and pid == PID_BROM:
        return "BROM"
    if vid == VID_MEDIATEK and pid == PID_PRELOADER:
        return "PRELOADER"
    if vid == VID_MEDIATEK and pid == PID_DA_MODE:
        return "DA_MODE"
    return "UNKNOWN"


def parse_boot_misc0(value):
    """Tafsir BOOT_MISC0 apa adanya. RST_CON tidak terbaca dari host,
    jadi nilai ini TIDAK membuktikan retention sesudah reset."""
    return {
        "value": "0x%08X" % value,
        "magic_ok": (value & 0xFFFF0000) == USBDL_MAGIC,
        "timeout_field": "0x%04X" % (value & USBDL_TIMEOUT_MASK),
        "usbdl_bit_en": bool(value & USBDL_BIT_EN),
        "usbdl_bit_brom": bool(value & USBDL_BIT_BROM),
    }


def parse_challenge(data):
    """Struct devctrl 0x40013: +0x00 versi, +0x04 random16,
    +0x14 HRID16, +0x24 HRID16 lagi + nol. Kembalikan dict atau None."""
    if data is None or len(data) < CHALLENGE_SIZE:
        return None
    version = struct.unpack_from("<I", data, 0)[0]
    random16 = data[0x04:0x14]
    hrid = data[HRID_OFFSET:HRID_OFFSET + HRID_SIZE]
    hrid_again = data[0x24:0x24 + HRID_SIZE]
    return {
        "version": version,
        "version_ok": version == CHALLENGE_VERSION,
        "random16_hex": random16.hex().upper(),
        "hrid_hex": hrid.hex().upper(),
        "hrid_repeat_matches": hrid == hrid_again,
        "hrid_first8_sha256": hashlib.sha256(hrid[:8]).hexdigest(),
        "hrid16_sha256": hashlib.sha256(hrid).hexdigest(),
        "raw_len": len(data),
    }


def build_packet(payload, data_type=DATA_TYPE_FLOW):
    """Header 12 byte LE {magic, type, length} + payload."""
    return struct.pack("<III", PACKET_MAGIC, data_type, len(payload)) + payload


def parse_packet_header(header):
    if len(header) < 12:
        return None
    magic, data_type, length = struct.unpack_from("<III", header, 0)
    if magic != PACKET_MAGIC:
        return None
    return data_type, length


def _u16le(b, off):
    return b[off] | (b[off + 1] << 8)


def _u32le(b, off):
    return struct.unpack_from("<I", b, off)[0]


def extract_da_regions(container):
    """Ekstrak region DA1 (0x00200000) + DA2 (0x40000000) dari
    kontainer AllInOne. Sama pola brom_core.py/DaPatchLogic.kt:
    entri pertama yang punya DA1, DA2 dari entri yang sama."""
    if not container.startswith(b"MTK_DOWNLOAD_AGENT"):
        return None
    if len(container) < 0x6C + 0xD8:
        return None
    soc_count = _u32le(container, 0x68)
    if soc_count <= 0 or soc_count > 64:
        return None
    legacy = (len(container) >= 0x6C + 0xD8 + 2
              and container[0x6C + 0xD8] == 0xDA
              and container[0x6C + 0xD8 + 1] == 0xDA)
    entry_size = 0xD8 if legacy else 0xDC
    for i in range(soc_count):
        off = 0x6C + i * entry_size
        if off + entry_size > len(container):
            break
        if _u16le(container, off) != 0xDADA:
            break
        hw_code = _u16le(container, off + 2)
        region_count = _u16le(container, off + 0x12)
        regions = {}
        ro = off + 0x14
        for _ in range(min(region_count, 8)):
            if ro + 20 > len(container):
                break
            offset = _u32le(container, ro)
            length = _u32le(container, ro + 4)
            addr = _u32le(container, ro + 8)
            sig_len = _u32le(container, ro + 16)
            ro += 20
            if length <= 0 or offset + length > len(container):
                continue
            regions[addr] = {
                "offset": offset, "length": length, "addr": addr,
                "sig_len": sig_len,
                "bytes": container[offset:offset + length],
            }
        if DA1_LOAD_ADDR in regions:
            return {"entry_hw_code": hw_code, "regions": regions}
    return None


def check_da_file(data):
    sha = hashlib.sha256(data).hexdigest()
    return sha == DA_SHA256_PIN, sha


# ---------------------------------------------------------------- klien

class ReadOnlyClient:
    """ser: objek mirip pyserial Serial (write/read/timeout/in_waiting)."""

    def __init__(self, ser, logger):
        self.ser = ser
        self.log = logger.log
        self.hw_code = None
        self.config_raw = None
        self.write_pkt_len = 0x8000
        self.last_da_status = None

    # --- transport dasar ---
    def _write(self, data):
        try:
            return self.ser.write(data) == len(data)
        except Exception as e:  # transport putus = berhenti jujur
            self.log("Tulis gagal: %s" % e)
            return False

    def _read(self, count, timeout_s=2.0):
        deadline = time.time() + timeout_s
        buf = bytearray()
        while len(buf) < count:
            remaining = deadline - time.time()
            if remaining <= 0:
                return None
            self.ser.timeout = remaining
            try:
                chunk = self.ser.read(count - len(buf))
            except Exception as e:
                self.log("Baca gagal: %s" % e)
                return None
            if chunk:
                buf += chunk
        return bytes(buf)

    def _flush_stale(self):
        try:
            waiting = self.ser.in_waiting
            if waiting:
                stale = self.ser.read(waiting)
                self.log("Handshake: membuang %d byte basi: %s"
                         % (len(stale), stale.hex(" ").upper()))
            else:
                self.ser.reset_input_buffer()
        except Exception:
            pass

    def _send_usbdl_cmd(self, cmd):
        if cmd not in USBDL_ALLOWED:
            raise ValueError("perintah usbdl 0x%02X di luar allowlist "
                             "read-only - ditolak sebelum kirim" % cmd)
        if not self._write(bytes([cmd])):
            self.log("Gagal kirim perintah 0x%02X." % cmd)
            return False
        echo = self._read(1)
        if echo is None:
            self.log("Perintah 0x%02X tidak digemakan perangkat." % cmd)
            return False
        if echo[0] != cmd:
            self.log("Gema perintah salah: kirim 0x%02X, terima 0x%02X."
                     % (cmd, echo[0]))
            return False
        return True

    def _read_status_le(self, timeout_s=2.0):
        s = self._read(2, timeout_s)
        return -1 if s is None else (s[0] | (s[1] << 8))

    def _read_word_be(self, timeout_s=2.0):
        s = self._read(2, timeout_s)
        return -1 if s is None else ((s[0] << 8) | s[1])

    def _write_echo32(self, value):
        data = struct.pack(">I", value & 0xFFFFFFFF)
        return self._write(data) and self._read(4) == data

    # --- handshake: gema TERBALIK, retry 5x (AIO v1.1.1) ---
    def handshake(self, stage):
        if stage == "PRELOADER":
            self.log("Handshake varian PRELOADER: byte 0xA0 terpisah dulu.")
            if not self._write(bytes([0xA0])):
                self.log("Handshake: gagal tulis byte persiapan 0xA0.")
                return False
        self._flush_stale()
        last_reason = ""
        for attempt in range(1, HANDSHAKE_MAX_ATTEMPTS + 1):
            ok = True
            for byte in HANDSHAKE_BYTES:
                expected = (~byte) & 0xFF
                if not self._write(bytes([byte])):
                    last_reason = "tulis 0x%02X ditolak transport" % byte
                    ok = False
                    break
                echo = self._read(1)
                if echo is None:
                    last_reason = ("tidak ada jawaban untuk 0x%02X "
                                   "(gema diharapkan 0x%02X)" % (byte, expected))
                    ok = False
                    break
                if echo[0] != expected:
                    last_reason = ("gema salah untuk 0x%02X: terima 0x%02X, "
                                   "diharapkan 0x%02X"
                                   % (byte, echo[0], expected))
                    ok = False
                    break
            if ok:
                self.log("Handshake %s BERHASIL (percobaan %d/%d) - sesi "
                         "tertahan." % (stage, attempt, HANDSHAKE_MAX_ATTEMPTS))
                return True
            self.log("Handshake percobaan %d/%d belum cocok: %s"
                     % (attempt, HANDSHAKE_MAX_ATTEMPTS, last_reason))
            if attempt < HANDSHAKE_MAX_ATTEMPTS:
                self._flush_stale()
                time.sleep(HANDSHAKE_RETRY_PAUSE_S)
        self.log("Handshake GAGAL sesudah %d percobaan: %s. Cabut kabel, "
                 "sesi baru. Jangan ulang-ulang di sesi yang sama."
                 % (HANDSHAKE_MAX_ATTEMPTS, last_reason))
        return False

    # --- bacaan usbdl read-only ---
    def get_hw_code(self):
        if not self._send_usbdl_cmd(CMD_GET_HW_CODE):
            return None
        data = self._read(4)
        if data is None:
            self.log("GET_HW_CODE: respons tidak terbaca.")
            return None
        hw, status = struct.unpack(">HH", data)
        self.log("GET_HW_CODE mentah %s (hw=0x%04X status=0x%04X)"
                 % (data.hex(" ").upper(), hw, status))
        if status == 0:
            self.hw_code = hw
        return hw, status

    def get_target_config(self):
        if not self._send_usbdl_cmd(CMD_GET_TARGET_CONFIG):
            return None
        data = self._read(6)
        if data is None:
            self.log("GET_TARGET_CONFIG: respons tidak terbaca.")
            return None
        raw, status = struct.unpack(">IH", data)
        self.log("GET_TARGET_CONFIG mentah %s (config=0x%08X status=0x%04X)"
                 % (data.hex(" ").upper(), raw, status))
        if status == 0:
            self.config_raw = raw
            self.log("SBC %s | SLA %s | DAA %s"
                     % ("AKTIF" if raw & 1 else "nonaktif",
                        "AKTIF" if raw & 2 else "nonaktif",
                        "AKTIF" if raw & 4 else "nonaktif"))
        return raw, status

    def get_me_id(self):
        if not self._send_usbdl_cmd(CMD_GET_ME_ID):
            return None
        len_bytes = self._read(4)
        if len_bytes is None:
            self.log("GET_ME_ID: panjang tidak terbaca.")
            return None
        length = struct.unpack(">I", len_bytes)[0]
        if length > 64:
            self.log("GET_ME_ID: panjang tidak masuk akal (%d) - berhenti."
                     % length)
            return None
        payload = self._read(length) if length else b""
        if payload is None:
            self.log("GET_ME_ID: data tidak terbaca.")
            return None
        status = self._read_status_le()
        self.log("GET_ME_ID (MEID, BUKAN HRID): %s (status=0x%04X)"
                 % (payload.hex(" ").upper() or "-", status & 0xFFFF))
        return payload, status

    def read32_boot_misc0(self):
        """READ32 0xD1 ke 0x1001A080 count=1. Pola persis probe
        watchdog brom_core.py, alamat diganti register whitelist ini."""
        addr = BOOT_MISC0_ADDR
        if not self._send_usbdl_cmd(CMD_READ32):
            self.log("READ32 BOOT_MISC0: perintah 0xD1 tidak digemakan.")
            return None
        if not self._write_echo32(addr):
            self.log("READ32 BOOT_MISC0: gema alamat tidak cocok.")
            return None
        if not self._write_echo32(1):
            self.log("READ32 BOOT_MISC0: gema jumlah dword tidak cocok.")
            return None
        status = self._read_word_be()
        if status < 0 or status > 0xFF:
            self.log("READ32 BOOT_MISC0: status awal 0x%04X - ditolak/di "
                     "luar whitelist (temuan, catat apa adanya)."
                     % (status & 0xFFFF))
            return None
        raw = self._read(4)
        if raw is None:
            self.log("READ32 BOOT_MISC0: data tidak terbaca.")
            return None
        value = struct.unpack(">I", raw)[0]
        status2 = self._read_word_be()
        if status2 < 0 or status2 > 0xFF:
            self.log("READ32 BOOT_MISC0: status ekor 0x%04X - bacaan "
                     "tidak dipercaya." % (status2 & 0xFFFF))
            return None
        info = parse_boot_misc0(value)
        self.log("BOOT_MISC0 @0x%08X = %s (magic 0x444C %s, timeout-field "
                 "%s, BIT_EN=%d, BIT_BROM=%d). Ini baseline saja: "
                 "RST_CON retention TIDAK terbaca dari host, jadi nilai "
                 "ini tidak membuktikan apa pun sesudah reset. "
                 "JANGAN tulis register ini sebelum capture Phoenix."
                 % (addr, info["value"],
                    "cocok" if info["magic_ok"] else "tidak cocok",
                    info["timeout_field"],
                    info["usbdl_bit_en"], info["usbdl_bit_brom"]))
        return value

    # --- jalur --hrid: DA1 -> DA2 -> devctrl 0x40013 (tanpa auth) ---
    def send_da1(self, container):
        ok, sha = check_da_file(container)
        if not ok:
            self.log("SEND_DA DITOLAK: SHA-256 file %s bukan DA terpin "
                     "%s... Skrip hanya menerima DA stok terpin."
                     % (sha, DA_SHA256_PIN[:12]))
            return None
        ext = extract_da_regions(container)
        if ext is None or DA2_LOAD_ADDR not in ext["regions"]:
            self.log("SEND_DA DITOLAK: region DA1/DA2 tidak ditemukan.")
            return None
        da1 = ext["regions"][DA1_LOAD_ADDR]
        payload, sig_len = da1["bytes"], da1["sig_len"]
        self.log("SEND_DA: DA1 entri HW 0x%04X, %d byte @0x%08X "
                 "(sig %d byte). DA dimuat ke SRAM saja, tidak menulis "
                 "flash." % (ext["entry_hw_code"], len(payload),
                             DA1_LOAD_ADDR, sig_len))
        if not self._send_usbdl_cmd(CMD_SEND_DA):
            return None
        for label, val in (("alamat", DA1_LOAD_ADDR),
                           ("panjang", len(payload)),
                           ("sig_len", sig_len)):
            if not self._write_echo32(val):
                self.log("SEND_DA: gema %s tidak cocok - batal." % label)
                return None
        status = self._read_status_le()
        self.log("SEND_DA: parameter terkirim, status=0x%04X"
                 % (status & 0xFFFF))
        if status != 0:
            self.log("SEND_DA ditolak di tahap parameter. Sesi selesai, "
                     "cabut kabel. Satu sesi satu percobaan.")
            return None
        sent = 0
        while sent < len(payload):
            chunk = payload[sent:sent + 1024]
            if not self._write(chunk):
                self.log("SEND_DA: transfer gagal di byte %d." % sent)
                return None
            sent += len(chunk)
        tail = self._read(4, timeout_s=3.0)
        if tail is None:
            self.log("SEND_DA: jawaban akhir tidak terbaca - TIDAK "
                     "dianggap berhasil.")
            return None
        checksum = tail[0] | (tail[1] << 8)
        final = tail[2] | (tail[3] << 8)
        self.log("SEND_DA: checksum=0x%04X status akhir=0x%04X"
                 % (checksum, final))
        if final != 0:
            self.log("SEND_DA DITOLAK di tahap akhir (verifikasi DA). "
                     "Berhenti aman, tidak ada yang ditulis.")
            return None
        return ext

    def jump_da1(self):
        if not self._send_usbdl_cmd(CMD_JUMP_DA):
            return False
        if not self._write(struct.pack(">I", DA1_LOAD_ADDR)):
            return False
        raw = self._read(4)
        if raw is None:
            self.log("JUMP_DA: balasan 4 byte tidak terbaca utuh.")
            return False
        dword = struct.unpack(">I", raw)[0]
        self.log("JUMP_DA: gema alamat=0x%08X (%s)"
                 % (dword, "cocok" if dword == DA1_LOAD_ADDR else "TIDAK cocok"))
        if dword != DA1_LOAD_ADDR:
            return False
        status = self._read_word_be(timeout_s=6.0)
        self.log("JUMP_DA: status ekor=0x%04X" % (status & 0xFFFF))
        # Byte sinkron 0xC0 dari DA1 adalah penentu hidupnya DA1
        # (pola AIO: status ekor belum menentukan pun lanjut ke 0xC0).
        sync = self._read(1, timeout_s=4.0)
        if sync is None or sync[0] != SYNC_BYTE:
            self.log("Sinkron DA1: byte 0xC0 tidak terbaca (%s). DA1 "
                     "dianggap tidak hidup. Berhenti aman."
                     % ("kosong" if sync is None else "0x%02X" % sync[0]))
            return False
        self.log("Sinkron DA1: byte 0xC0 terbaca. DA1 hidup di SRAM "
                 "(umur sesi DA1 terbatas, lanjut tanpa jeda).")
        return True

    # --- framing paket DA (header 12 byte magic 0xFEEEEEEF) ---
    def _da_write_packet(self, payload, timeout_s=5.0):
        packet = build_packet(payload)
        header, body = packet[:12], packet[12:]
        try:
            self.ser.write_timeout = timeout_s
        except Exception:
            pass
        if not self._write(header):
            return False
        pos = 0
        while pos < len(body):
            chunk = body[pos:pos + self.write_pkt_len]
            if not self._write(chunk):
                return False
            pos += len(chunk)
        return True

    def _da_read_packet(self, timeout_s=10.0):
        deadline = time.time() + timeout_s
        while time.time() < deadline:
            header = self._read(12, max(0.1, deadline - time.time()))
            if header is None:
                return None
            parsed = parse_packet_header(header)
            if parsed is None:
                self.log("DA: header paket magic salah (%s) - sesi rusak."
                         % header.hex(" ").upper())
                return None
            data_type, length = parsed
            if length > 4 * 1024 * 1024:
                self.log("DA: panjang paket tidak masuk akal (%d)." % length)
                return None
            payload = self._read(length, max(0.1, deadline - time.time())) \
                if length else b""
            if payload is None:
                return None
            if data_type == DATA_TYPE_MESSAGE:
                text = payload[4:].decode("utf-8", "replace").strip() \
                    if len(payload) > 4 else ""
                if text:
                    self.log("Log DA: %s" % text)
                continue
            return payload
        return None

    def _da_read_status(self, timeout_s=10.0):
        payload = self._da_read_packet(timeout_s)
        if payload is None or len(payload) < 4:
            self.last_da_status = None
            return None
        self.last_da_status = struct.unpack_from("<I", payload, 0)[0]
        return self.last_da_status

    def _da_send_data(self, parts, timeout_s=10.0):
        for part in parts:
            if not self._da_write_packet(part):
                self.log("DA: gagal menulis paket.")
                return False
        status = self._da_read_status(timeout_s)
        if status not in (0, SYNC_SIGNAL):
            self.log("DA: status %s."
                     % ("tidak terbaca" if status is None
                        else "0x%08X" % status))
            return False
        return True

    def _da_send_cmd(self, code, timeout_s=10.0):
        if code not in DA_ALLOWED:
            raise ValueError("kode DA 0x%06X di luar allowlist read-only "
                             "- ditolak sebelum kirim" % code)
        return self._da_send_data([struct.pack("<I", code)], timeout_s)

    def _devctrl_get(self, sub, timeout_s=10.0):
        if not self._da_send_cmd(DA_CMD_DEVICE_CTRL, timeout_s):
            return None
        if not self._da_send_cmd(sub, timeout_s):
            return None
        data = self._da_read_packet(timeout_s)
        if data is None:
            self.log("DA: data devctrl 0x%06X tidak terbaca." % sub)
            return None
        status = self._da_read_status(timeout_s)
        if status != 0:
            self.log("DA: devctrl 0x%06X status akhir %s."
                     % (sub, "tidak terbaca" if status is None
                        else "0x%08X" % status))
            return None
        return data

    def _devctrl_set_checksum_zero(self):
        # Satu-satunya devctrl SET di skrip ini: mesin sesi DA1,
        # nilai 0 persis acuan AIO/mtkclient. Bukan auth, bukan tulis.
        if not self._da_send_cmd(DA_CMD_DEVICE_CTRL):
            return False
        if not self._da_send_cmd(DEVCTRL_SET_CHECKSUM_LEVEL):
            return False
        return self._da_send_data([struct.pack("<I", 0)])

    def sync_da1(self):
        """Urutan acuan AIO: SYNC_SIGNAL -> SETUP_ENVIRONMENT
        (log_channel=1 UART) -> SETUP_HW_INIT_PARAMS -> status SYNC
        -> GET_CONNECTION_AGENT -> SET_CHECKSUM_LEVEL=0
        -> GET_PACKET_LENGTH."""
        if not self._da_write_packet(struct.pack("<I", SYNC_SIGNAL)):
            self.log("DA1: gagal mengirim SYNC_SIGNAL.")
            return False
        env = struct.pack("<IIIII", 2, 1, 1, 0, 0)  # level, UART, Linux
        if not self._da_send_data(
                [struct.pack("<I", DA_CMD_SETUP_ENVIRONMENT), env],
                timeout_s=5.0):
            self.log("DA1: SETUP_ENVIRONMENT gagal.")
            return False
        if not self._da_send_data(
                [struct.pack("<I", DA_CMD_SETUP_HW_INIT_PARAMS), b"\0" * 4],
                timeout_s=5.0):
            self.log("DA1: SETUP_HW_INIT_PARAMS gagal.")
            return False
        status = self._da_read_status(timeout_s=5.0)
        if status != SYNC_SIGNAL:
            self.log("DA1: status sesudah setup bukan SYNC_SIGNAL (%s)."
                     % ("tidak terbaca" if status is None
                        else "0x%08X" % status))
            return False
        agent = self._devctrl_get(DEVCTRL_GET_CONNECTION_AGENT)
        agent_text = agent.decode("utf-8", "replace").strip() \
            if agent else "tidak terbaca"
        self.log("DA1: connection agent = %s" % agent_text)
        if not self._devctrl_set_checksum_zero():
            self.log("DA1: SET_CHECKSUM_LEVEL=0 gagal.")
            return False
        pkt = self._devctrl_get(DEVCTRL_GET_PACKET_LENGTH)
        if pkt is not None and len(pkt) >= 8:
            write_len, read_len = struct.unpack_from("<II", pkt, 0)
            self.write_pkt_len = max(0x400, min(write_len, 0x100000))
            self.log("DA1: packet length tulis=%d baca=%d."
                     % (write_len, read_len))
        self.log("DA1: sinkronisasi selesai.")
        return True

    def boot_to_da2(self, ext):
        """BOOT_TO DA2 stok terpotong sig (pola stockDa2NoSig AIO:
        DA1 stok hanya menerima DA2 stok tanpa sig)."""
        da2 = ext["regions"][DA2_LOAD_ADDR]
        sig = da2["sig_len"]
        if sig < 0 or sig > len(da2["bytes"]):
            self.log("BOOT_TO: sig_len DA2 tidak masuk akal (%d)." % sig)
            return False
        data = da2["bytes"][:len(da2["bytes"]) - sig]
        self.log("BOOT_TO: upload DA2 stok %d byte @0x%08X (sig %d byte "
                 "dipotong). Ini memuat kode DA2 ke DRAM, bukan menulis "
                 "partisi." % (len(data), DA2_LOAD_ADDR, sig))
        if not self._da_send_cmd(DA_CMD_BOOT_TO, timeout_s=30.0):
            self.log("BOOT_TO ditolak DA1. Sesi selesai, cabut kabel, "
                     "sesi baru. Jangan ulang di sesi yang sama.")
            return False
        param = struct.pack("<QQ", DA2_LOAD_ADDR, len(data))
        if not self._da_send_data([param, data], timeout_s=60.0):
            self.log("BOOT_TO gagal di transfer/status (%s). Berhenti aman."
                     % ("tidak terbaca" if self.last_da_status is None
                        else "0x%08X" % self.last_da_status))
            return False
        tail = self._da_read_status(timeout_s=60.0)
        if tail not in (0, SYNC_SIGNAL):
            self.log("BOOT_TO: status ekor %s - DA2 dianggap tidak boot."
                     % ("tidak terbaca" if tail is None
                        else "0x%08X" % tail))
            return False
        self.log("BOOT_TO: DA2 boot (status ekor 0x%08X). Tahap DA2 "
                 "pra-SLA: hanya devctrl baca yang dipakai skrip ini, "
                 "tidak ada auth/EMSG yang dikirim." % tail)
        return True

    def read_hrid_via_da2(self):
        sla = self._devctrl_get(DEVCTRL_SLA_ENABLED_STATUS)
        if sla is not None and len(sla) >= 4:
            self.log("DA2: SLA_ENABLED_STATUS = %d (1 = SLA aktif, "
                     "auth tetap TIDAK dicoba skrip ini)."
                     % struct.unpack_from("<I", sla, 0)[0])
        else:
            self.log("DA2: SLA_ENABLED_STATUS tidak terbaca - lanjut, "
                     "0x40013 tetap dicoba sekali.")
        data = self._devctrl_get(DEVCTRL_GET_DEV_FW_INFO)
        if data is None:
            self.log("DA2: GET_DEV_FW_INFO 0x040013 gagal. HRID belum "
                     "terbaca. Jangan tebak-tebakan perintah lain; "
                     "cabut kabel, sesi baru bila mau ulang.")
            return None
        info = parse_challenge(data)
        if info is None:
            self.log("DA2: struct challenge terlalu pendek (%d byte, "
                     "diharapkan 0x44). Data mentah: %s"
                     % (len(data), data.hex(" ").upper()))
            return None
        self.log("DA2: challenge 0x40013 terbaca %d byte, versi "
                 "0x%08X (%s), HRID ulang di +0x24 %s."
                 % (info["raw_len"], info["version"],
                    "cocok 0x10005" if info["version_ok"] else "TIDAK cocok",
                    "sama" if info["hrid_repeat_matches"] else "BEDA"))
        self.log("HRID16 (PRIVAT, jangan sebar/unggah mentah): %s"
                 % info["hrid_hex"])
        self.log("SHA256(HRID[0:8]) untuk banding antar-unit: %s"
                 % info["hrid_first8_sha256"])
        self.log("SHA256(HRID16): %s" % info["hrid16_sha256"])
        return info


# ---------------------------------------------------------------- enumerasi

def list_mtk_ports():
    from serial.tools import list_ports
    found = []
    for p in list_ports.comports():
        if p.vid == VID_MEDIATEK:
            found.append(p)
    return found


def watch_for_device(logger, timeout_s):
    """Pantau port COM sampai PID preloader/BROM muncul. Catat timing
    enumerasi: pertama terlihat, perubahan, dan hilangnya port lain."""
    from serial.tools import list_ports
    logger.log("Memantau port COM (maks %.0f detik). Colok HP sekarang. "
               "Jangan buka Phoenix/SP Flash Tool bersamaan - port COM "
               "hanya bisa dipegang satu program." % timeout_s)
    seen = {}
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        current = {}
        for p in list_ports.comports():
            if p.vid is not None:
                current[p.device] = p
        for device, p in current.items():
            key = (p.vid, p.pid)
            if seen.get(device) != key:
                seen[device] = key
                logger.log("Enumerasi: %s VID:PID %04X:%04X (%s) %s"
                           % (device, p.vid, p.pid or 0,
                              classify(p.vid, p.pid or 0),
                              (p.description or "").strip()))
                if p.vid == VID_MEDIATEK and p.pid in (PID_PRELOADER,
                                                      PID_BROM):
                    return p.device, classify(p.vid, p.pid)
        for device in list(seen):
            if device not in current:
                logger.log("Enumerasi: %s hilang." % device)
                del seen[device]
        time.sleep(0.05)
    logger.log("Timeout memantau: tidak ada PID 0x2000/0x0003 yang "
               "muncul. Kalau tidak ada port COM baru sama sekali saat "
               "HP dicolok, itu masalah driver MediaTek USB VCOM di PC, "
               "bukan skrip ini.")
    return None, None


def open_serial(port):
    import serial
    ser = serial.Serial()
    ser.port = port
    ser.baudrate = 921600
    ser.bytesize = serial.EIGHTBITS
    ser.parity = serial.PARITY_NONE
    ser.stopbits = serial.STOPBITS_ONE
    ser.timeout = 2
    ser.write_timeout = 2
    ser.dtr = True
    ser.rts = True
    ser.open()
    return ser


# ---------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Verifikasi READ-ONLY P661N: BOOT_MISC0 + (opsional) HRID.")
    ap.add_argument("--port", help="port COM manual, mis. COM7 "
                                   "(default: pantau otomatis)")
    ap.add_argument("--stage", choices=["preloader", "brom"],
                    help="tahap untuk --port manual (default preloader)")
    ap.add_argument("--watch-timeout", type=float, default=120.0,
                    help="detik memantau enumerasi (default 120)")
    ap.add_argument("--hrid", action="store_true",
                    help="lanjut ke DA1+DA2 untuk baca HRID via "
                         "devctrl 0x40013 (butuh --da). Tanpa flag ini "
                         "HRID tidak dibaca dan skrip berhenti aman.")
    ap.add_argument("--da", help="file DA stok MT6833_2.bin terpin hash "
                                 "(wajib bila --hrid)")
    ap.add_argument("--log-dir", default=str(Path(__file__).parent / "logs"),
                    help="folder log (default logs/ di samping skrip)")
    ap.add_argument("--list-ports", action="store_true",
                    help="daftar port COM lalu keluar")
    args = ap.parse_args(argv)

    try:
        import serial  # noqa: F401
    except ImportError:
        print("pyserial belum terpasang. Jalankan: py -m pip install "
              "--user pyserial  (lihat README-SKRIP.md)", file=sys.stderr)
        return 2

    if args.list_ports:
        from serial.tools import list_ports
        for p in list_ports.comports():
            print("%s  VID:PID %s  %s" % (
                p.device,
                ("%04X:%04X" % (p.vid, p.pid or 0)) if p.vid else "-",
                p.description or ""))
        return 0

    if args.hrid and not args.da:
        print("--hrid butuh --da MT6833_2.bin (DA stok terpin hash). "
              "HRID hanya ada di DA2; tanpa DA skrip tidak bisa "
              "membacanya dan tidak akan mengarang jalan lain.",
              file=sys.stderr)
        return 2

    logger = Logger(args.log_dir)
    logger.log("Verifikasi READ-ONLY P661N mulai. Log: %s" % logger.path)
    logger.log("Skrip ini tidak menulis register/partisi/PMIC, tidak "
               "mengirim auth/EMSG, tidak force-BROM.")
    exit_code = 1
    ser = None
    try:
        if args.port:
            port = args.port
            stage = "BROM" if args.stage == "brom" else "PRELOADER"
            logger.log("Mode manual: %s sebagai %s." % (port, stage))
        else:
            port, stage = watch_for_device(logger, args.watch_timeout)
            if port is None:
                logger.set("hasil", "tidak ada perangkat terenumerasi")
                return 1
        logger.set("port", port)
        logger.set("stage", stage)
        logger.set("pid", "0x%04X" % (PID_BROM if stage == "BROM"
                                       else PID_PRELOADER))
        try:
            ser = open_serial(port)
        except Exception as e:
            logger.log("Gagal buka %s: %s. Port mungkin dipegang program "
                       "lain (Phoenix/SPFT) atau driver VCOM bermasalah."
                       % (port, e))
            logger.set("hasil", "gagal buka port")
            return 1
        client = ReadOnlyClient(ser, logger)
        if not client.handshake(stage):
            logger.set("hasil", "handshake gagal")
            return 1
        hw = client.get_hw_code()
        if hw:
            logger.set("hw_code", "0x%04X" % hw[0])
        cfg = client.get_target_config()
        if cfg:
            logger.set("target_config", "0x%08X" % cfg[0])
        meid = client.get_me_id()
        if meid:
            logger.set("meid_hex", meid[0].hex().upper())
        boot_misc0 = client.read32_boot_misc0()
        if boot_misc0 is not None:
            logger.set("boot_misc0", parse_boot_misc0(boot_misc0))

        if not args.hrid:
            logger.log("HRID BELUM dibaca: HRID hanya bisa lewat DA2 "
                       "devctrl 0x40013, bukan usbdl preloader. Jalankan "
                       "ulang dengan --hrid --da MT6833_2.bin bila memang "
                       "mau membacanya (sesi baru, colok ulang).")
            logger.set("hrid", "tidak dibaca (tanpa --hrid)")
            logger.set("hasil", "selesai read-only usbdl")
            exit_code = 0 if boot_misc0 is not None else 1
            return exit_code

        if client.hw_code != HW_CODE_MT6833:
            logger.log("Jalur HRID DITOLAK: HW code belum terbukti "
                       "0x0989 (MT6833). DA tidak dikirim.")
            logger.set("hasil", "hrid ditolak: hw code bukan MT6833")
            return 1
        da_path = Path(args.da)
        if not da_path.is_file():
            logger.log("File DA tidak ditemukan: %s" % da_path)
            logger.set("hasil", "file DA tidak ada")
            return 1
        container = da_path.read_bytes()
        logger.log("File DA: %s (%d byte)" % (da_path, len(container)))
        ext = client.send_da1(container)
        if ext is None:
            logger.set("hasil", "SEND_DA gagal/ditolak")
            return 1
        if not client.jump_da1():
            logger.set("hasil", "JUMP_DA/sinkron DA1 gagal")
            return 1
        if not client.sync_da1():
            logger.set("hasil", "sinkron DA1 gagal")
            return 1
        if not client.boot_to_da2(ext):
            logger.set("hasil", "BOOT_TO DA2 gagal")
            return 1
        info = client.read_hrid_via_da2()
        if info is None:
            logger.set("hasil", "HRID gagal dibaca di DA2")
            return 1
        logger.set("challenge_version", "0x%08X" % info["version"])
        logger.set("hrid_hex_privat", info["hrid_hex"])
        logger.set("hrid_first8_sha256", info["hrid_first8_sha256"])
        logger.set("hrid16_sha256", info["hrid16_sha256"])
        logger.set("hasil", "selesai read-only + HRID")
        logger.log("Selesai. Cabut kabel. DA hanya hidup di SRAM/DRAM, "
                   "tidak ada partisi yang ditulis. Log ini memuat "
                   "HRID mentah: simpan privat, jangan sebar.")
        exit_code = 0
        return exit_code
    finally:
        if ser is not None:
            try:
                ser.close()
            except Exception:
                pass
        logger.finish()


if __name__ == "__main__":
    sys.exit(main())
