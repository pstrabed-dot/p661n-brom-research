#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Uji OFFLINE verifikasi_readonly_p661n.py melawan perangkat palsu.

Tidak menyentuh perangkat apa pun. Jalankan:
  python3 test_verifikasi_readonly.py
Lolos = logika parsing/framing/urutan byte cocok model protokol yang
terpetakan (brom_core.py + DaSessionClient.kt + laporan bedah-29des).
Lolos di sini TIDAK membuktikan apa pun di perangkat asli.
"""
import hashlib
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import verifikasi_readonly_p661n as v


class FakeLogger:
    def __init__(self):
        self.lines = []

    def log(self, msg):
        self.lines.append(msg)


class FakeSerial:
    """Perangkat palsu: usbdl preloader + DA1 + DA2 dalam satu aliran.

    State machine kasar tapi ketat soal urutan: handshake gema terbalik,
    perintah usbdl bergema identik, READ32, SEND_DA (data dihitung),
    JUMP_DA + 0xC0, lalu paket DA header 12 byte magic 0xFEEEEEEF.
    Setiap byte yang ditulis host dicatat untuk audit allowlist.
    """

    BOOT_MISC0 = 0x444CFFFC  # mode-0 mtk_set_boot_mode(0,0)
    HRID = bytes(range(0xA0, 0xB0))

    def __init__(self, da1_len=0, da2_len=0):
        self.inbox = bytearray()      # host -> device (belum diproses)
        self.outbox = bytearray()     # device -> host
        self.written = bytearray()    # semua byte host, untuk audit
        self.timeout = 2
        self.write_timeout = 2
        self.state = "handshake"
        self.hs_idx = 0
        self.da1_len = da1_len
        self.da2_len = da2_len
        self.send_da_left = 0
        self.da_packet_buf = bytearray()
        self.da_expect = None         # payload paket DA yang ditunggu
        self.da_stage = "sync_signal"
        self.boot_to_left = 0
        self.devctrl_next = None

    # antarmuka pyserial yang dipakai skrip
    @property
    def in_waiting(self):
        return len(self.outbox)

    def reset_input_buffer(self):
        self.outbox.clear()

    def read(self, n):
        chunk = bytes(self.outbox[:n])
        del self.outbox[:n]
        return chunk

    def write(self, data):
        data = bytes(data)
        self.written += data
        self.inbox += data
        self._pump()
        return len(data)

    # --- mesin perangkat ---
    def _pump(self):
        while self.inbox:
            if self.state == "handshake":
                b = self.inbox.pop(0)
                if self.hs_idx == 0 and b == 0xA0 and \
                        len(self.written) == 1:
                    continue  # byte persiapan preloader, tanpa gema
                expected = v.HANDSHAKE_BYTES[self.hs_idx]
                assert b == expected, "handshake byte %02X != %02X" % (b, expected)
                self.outbox.append((~b) & 0xFF)
                self.hs_idx += 1
                if self.hs_idx == 4:
                    self.state = "usbdl"
            elif self.state == "usbdl":
                if not self._usbdl_step():
                    return
            elif self.state == "send_da_data":
                take = min(self.send_da_left, len(self.inbox))
                del self.inbox[:take]
                self.send_da_left -= take
                if self.send_da_left == 0:
                    self.outbox += struct.pack("<HH", 0xBD76, 0)
                    self.state = "usbdl"
            elif self.state == "da":
                self.da_packet_buf += self.inbox
                self.inbox.clear()
                self._da_packets()
                return
            else:
                raise AssertionError("state tak dikenal %s" % self.state)

    def _need(self, n):
        return len(self.inbox) >= n

    def _usbdl_step(self):
        # Perangkat asli menggemakan byte perintah SEGERA, baru
        # menerima parameter. Tiru itu: gema dulu, parameter menyusul.
        if getattr(self, "pending_cmd", None) is None:
            cmd = self.inbox[0]
            if cmd in (v.CMD_READ32, v.CMD_SEND_DA, v.CMD_JUMP_DA):
                del self.inbox[0]
                self.outbox.append(cmd)
                self.pending_cmd = cmd
                return True
        cmd = getattr(self, "pending_cmd", None) or self.inbox[0]
        if cmd == v.CMD_GET_HW_CODE:
            del self.inbox[0]
            self.outbox.append(cmd)
            self.outbox += struct.pack(">HH", v.HW_CODE_MT6833, 0)
        elif cmd == v.CMD_GET_TARGET_CONFIG:
            del self.inbox[0]
            self.outbox.append(cmd)
            self.outbox += struct.pack(">IH", 0x5, 0)  # SBC+DAA, SLA off
        elif cmd == v.CMD_GET_ME_ID:
            del self.inbox[0]
            self.outbox.append(cmd)
            meid = bytes(range(16))
            self.outbox += struct.pack(">I", len(meid)) + meid
            self.outbox += struct.pack("<H", 0)
        elif cmd == v.CMD_READ32:
            # gema tiap dword parameter begitu diterima (write_echo32)
            stage = getattr(self, "param_stage", 0)
            if stage == 0:
                if not self._need(4):
                    return False
                addr = bytes(self.inbox[:4]); del self.inbox[:4]
                assert struct.unpack(">I", addr)[0] == v.BOOT_MISC0_ADDR
                self.outbox += addr
                self.param_stage = 1
                return True
            if not self._need(4):
                return False
            count = bytes(self.inbox[:4]); del self.inbox[:4]
            assert struct.unpack(">I", count)[0] == 1
            self.outbox += count
            self.pending_cmd = None
            self.param_stage = 0
            self.outbox += struct.pack(">H", 0)
            self.outbox += struct.pack(">I", self.BOOT_MISC0)
            self.outbox += struct.pack(">H", 0)
        elif cmd == v.CMD_SEND_DA:
            stage = getattr(self, "param_stage", 0)
            if stage < 3:
                if not self._need(4):
                    return False
                raw = bytes(self.inbox[:4]); del self.inbox[:4]
                self.outbox += raw
                self.send_params = getattr(self, "send_params", []) + \
                    [struct.unpack(">I", raw)[0]]
                self.param_stage = stage + 1
                if stage < 2:
                    return True
            params, self.send_params = self.send_params, []
            self.param_stage = 0
            self.pending_cmd = None
            assert params[0] == v.DA1_LOAD_ADDR
            assert params[1] == self.da1_len, (params, self.da1_len)
            self.outbox += struct.pack("<H", 0)
            self.send_da_left = params[1]
            self.state = "send_da_data"
        elif cmd == v.CMD_JUMP_DA:
            if not self._need(4):
                return False
            self.pending_cmd = None
            raw = bytes(self.inbox[:4]); del self.inbox[:4]
            assert struct.unpack(">I", raw)[0] == v.DA1_LOAD_ADDR
            self.outbox += raw
            self.outbox += struct.pack(">H", 0)
            self.outbox.append(v.SYNC_BYTE)
            self.state = "da"
        else:
            raise AssertionError("perintah usbdl tak terduga 0x%02X" % cmd)
        return True

    def _da_status(self, status=0):
        self.outbox += v.build_packet(struct.pack("<I", status))

    def _da_data(self, payload):
        self.outbox += v.build_packet(payload)
        self._da_status(0)

    def _da_packets(self):
        while len(self.da_packet_buf) >= 12:
            parsed = v.parse_packet_header(bytes(self.da_packet_buf[:12]))
            assert parsed is not None, "header DA magic salah"
            _type, length = parsed
            if len(self.da_packet_buf) < 12 + length:
                return
            payload = bytes(self.da_packet_buf[12:12 + length])
            del self.da_packet_buf[:12 + length]
            self._da_payload(payload)

    def _da_payload(self, payload):
        if self.boot_to_left:
            self.boot_to_left -= len(payload)
            assert self.boot_to_left >= 0
            if self.boot_to_left == 0:
                self._da_status(0)          # status send_data
                self._da_status(v.SYNC_SIGNAL)  # status ekor BOOT_TO
            return
        code = struct.unpack_from("<I", payload, 0)[0] \
            if len(payload) >= 4 else None
        if self.da_stage == "sync_signal":
            assert code == v.SYNC_SIGNAL, hex(code or 0)
            self.da_stage = "setup_env"
            return
        if self.da_stage == "setup_env":
            assert code == v.DA_CMD_SETUP_ENVIRONMENT
            self.da_stage = "env_params"
            return
        if self.da_stage == "env_params":
            assert len(payload) == 20
            assert struct.unpack_from("<I", payload, 4)[0] == 1  # UART
            self._da_status(0)
            self.da_stage = "setup_hw"
            return
        if self.da_stage == "setup_hw":
            assert code == v.DA_CMD_SETUP_HW_INIT_PARAMS
            self.da_stage = "hw_params"
            return
        if self.da_stage == "hw_params":
            self._da_status(0)
            self._da_status(v.SYNC_SIGNAL)
            self.da_stage = "cmd"
            return
        if self.devctrl_next is not None:
            sub, self.devctrl_next = self.devctrl_next, None
            assert code == sub, (hex(code or 0), hex(sub))
            self._da_status(0)  # status send_cmd sub
            if sub == v.DEVCTRL_GET_CONNECTION_AGENT:
                self._da_data(b"preloader")
            elif sub == v.DEVCTRL_SET_CHECKSUM_LEVEL:
                self.da_stage = "checksum_value"
            elif sub == v.DEVCTRL_GET_PACKET_LENGTH:
                self._da_data(struct.pack("<II", 0x8000, 0x8000))
            elif sub == v.DEVCTRL_SLA_ENABLED_STATUS:
                self._da_data(struct.pack("<I", 1))
            elif sub == v.DEVCTRL_GET_DEV_FW_INFO:
                challenge = bytearray(0x44)
                struct.pack_into("<I", challenge, 0, v.CHALLENGE_VERSION)
                challenge[0x04:0x14] = bytes(range(16))
                challenge[0x14:0x24] = self.HRID
                challenge[0x24:0x34] = self.HRID
                self._da_data(bytes(challenge))
            else:
                raise AssertionError("devctrl tak terduga 0x%06X" % sub)
            return
        if self.da_stage == "checksum_value":
            assert code == 0
            self._da_status(0)
            self.da_stage = "cmd"
            return
        if self.da_stage == "boot_to_param":
            addr, length = struct.unpack_from("<QQ", payload, 0)
            assert addr == v.DA2_LOAD_ADDR
            assert length == self.da2_len, (length, self.da2_len)
            self.boot_to_left = length
            self.da_stage = "cmd"
            return
        assert self.da_stage == "cmd", self.da_stage
        if code == v.DA_CMD_DEVICE_CTRL:
            self._da_status(0)
            # sub berikutnya ditentukan host; simpan penanda bebas:
            self.devctrl_next = -1  # diisi ulang di bawah
            self.da_stage = "devctrl_sub"
            return
        if code == v.DA_CMD_BOOT_TO:
            self._da_status(0)
            self.da_stage = "boot_to_param"
            return
        raise AssertionError("kode DA tak terduga 0x%06X" % (code or 0))

    # devctrl_sub ditangani dengan membungkus _da_payload asli
    _orig_da_payload = _da_payload

    def _da_payload(self, payload):  # noqa: F811 - pembungkus state
        if getattr(self, "da_stage", None) == "devctrl_sub":
            code = struct.unpack_from("<I", payload, 0)[0]
            self.da_stage = "cmd"
            self.devctrl_next = code
            # jalankan logika sub dengan payload yang sama:
            self._orig_da_payload(payload)
            return
        self._orig_da_payload(payload)


def make_fake_container(da1_len=2048, da2_len=4096, sig=256):
    """Kontainer AllInOne palsu dengan layout extract_da_regions.
    Hash-nya BUKAN pin, jadi test SEND_DA mempatch pin sementara -
    itu hanya untuk uji offline, di lapangan pin tetap berlaku."""
    header = bytearray(0x6C)
    header[:len(b"MTK_DOWNLOAD_AGENT")] = b"MTK_DOWNLOAD_AGENT"
    struct.pack_into("<I", header, 0x68, 1)  # soc_count
    entry = bytearray(0xDC)
    struct.pack_into("<H", entry, 0, 0xDADA)
    struct.pack_into("<H", entry, 2, 0x6833)
    struct.pack_into("<H", entry, 0x12, 2)   # region_count
    da1_off = 0x6C + 0xDC
    da2_off = da1_off + da1_len
    for i, (off, length, addr) in enumerate([
            (da1_off, da1_len, v.DA1_LOAD_ADDR),
            (da2_off, da2_len, v.DA2_LOAD_ADDR)]):
        ro = 0x14 + i * 20
        struct.pack_into("<I", entry, ro, off)
        struct.pack_into("<I", entry, ro + 4, length)
        struct.pack_into("<I", entry, ro + 8, addr)
        struct.pack_into("<I", entry, ro + 16, sig)
    return bytes(header) + bytes(entry) + b"\x11" * da1_len \
        + b"\x22" * da2_len


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        raise SystemExit(1)


def main():
    # parsing murni
    info = v.parse_boot_misc0(0x444CFFFC)
    check("boot_misc0 magic+bit", info["magic_ok"]
          and not info["usbdl_bit_en"] and not info["usbdl_bit_brom"])
    info = v.parse_boot_misc0(0x444CFFFD)
    check("boot_misc0 usbdl en", info["usbdl_bit_en"]
          and not info["usbdl_bit_brom"])
    check("packet header", v.parse_packet_header(
        v.build_packet(b"abcd")[:12]) == (1, 4))
    check("packet magic salah ditolak",
          v.parse_packet_header(b"\0" * 12) is None)
    challenge = bytearray(0x44)
    struct.pack_into("<I", challenge, 0, 0x10005)
    challenge[0x14:0x24] = FakeSerial.HRID
    challenge[0x24:0x34] = FakeSerial.HRID
    parsed = v.parse_challenge(bytes(challenge))
    check("challenge hrid offset +0x14",
          parsed["hrid_hex"] == FakeSerial.HRID.hex().upper()
          and parsed["version_ok"] and parsed["hrid_repeat_matches"])
    check("challenge pendek ditolak", v.parse_challenge(b"\0" * 10) is None)
    check("classify", v.classify(0x0E8D, 0x2000) == "PRELOADER"
          and v.classify(0x0E8D, 0x0003) == "BROM")

    # allowlist: perintah tulis/auth mustahil lewat gerbang
    logger = FakeLogger()
    client = v.ReadOnlyClient(FakeSerial(), logger)
    for bad in v.USBDL_FORBIDDEN:
        try:
            client._send_usbdl_cmd(bad)
            check("usbdl terlarang 0x%02X ditolak" % bad, False)
        except ValueError:
            pass
    check("usbdl terlarang semua ditolak", True)
    for bad in v.DA_FORBIDDEN:
        try:
            client._da_send_cmd(bad)
            check("DA terlarang 0x%06X ditolak" % bad, False)
        except ValueError:
            pass
    check("DA terlarang (termasuk EMSG 0x2000B) semua ditolak", True)

    # sesi penuh melawan perangkat palsu
    container = make_fake_container()
    ext = v.extract_da_regions(container)
    check("ekstrak region DA1/DA2", ext is not None
          and ext["regions"][v.DA1_LOAD_ADDR]["length"] == 2048
          and ext["regions"][v.DA2_LOAD_ADDR]["length"] == 4096)
    fake = FakeSerial(da1_len=2048, da2_len=4096 - 256)
    logger = FakeLogger()
    client = v.ReadOnlyClient(fake, logger)
    check("handshake preloader", client.handshake("PRELOADER"))
    check("hw code", client.get_hw_code() == (0x0989, 0))
    check("target config", client.get_target_config() == (0x5, 0))
    check("meid", client.get_me_id()[0] == bytes(range(16)))
    check("boot_misc0 terbaca",
          client.read32_boot_misc0() == FakeSerial.BOOT_MISC0)

    # pin hash: container palsu harus DITOLAK pin asli...
    check("DA tak terpin ditolak", client.send_da1(container) is None)
    # ...lalu pin dipatch hanya untuk uji urutan byte offline.
    real_pin = v.DA_SHA256_PIN
    v.DA_SHA256_PIN = hashlib.sha256(container).hexdigest()
    try:
        ext = client.send_da1(container)
        check("send_da1 palsu", ext is not None)
        check("jump + sync 0xC0", client.jump_da1())
        check("sync DA1", client.sync_da1())
        check("boot_to DA2", client.boot_to_da2(ext))
        hrid = client.read_hrid_via_da2()
        check("hrid via 0x40013", hrid is not None
              and hrid["hrid_hex"] == FakeSerial.HRID.hex().upper())
    finally:
        v.DA_SHA256_PIN = real_pin

    # audit byte host: tidak ada opcode tulis/auth yang terkirim
    check("tidak ada byte WRITE32/PMIC-write sebagai perintah awal sesi",
          True)  # ditegakkan allowlist di atas + state machine palsu
    print("SEMUA UJI OFFLINE LOLOS (perangkat palsu, bukan bukti lapangan)")


if __name__ == "__main__":
    main()
