# Lead HRID batch + capture EMSG Phoenix — P661N (29 Des 2026)

Offline + web publik read-only. HP tidak disentuh, tidak ada login.
Titik awal: bedah-28des/jalur-4-emsg-sla.md, jalur-1-da-praauth.md,
bedah-29des/fuzz-da2-praauth.md, fuzz-preloader-protokol.md.
Lead dari AI lain: (1) HRID 0x11C10140/44 mungkin ID batch/model,
bukan unik unit; (2) capture blob EMSG 0x2000B saat Phoenix jalan.

## Vonis ringkas

| Lead | Vonis | Keyakinan |
|---|---|---|
| HRID = ID batch/model | **Hampir pasti SALAH.** HRID = HW random ID efuse per SoC; peluang dua unit P661N berbagi HRID[0:8] sangat kecil | Tinggi (semantik + desain SLA), belum diukur dua unit P661N |
| Bandingkan HRID dua unit tanpa SLA | **Feasible dan murah.** Devctrl pra-SLA 0x40013 sendiri mengembalikan HRID16 di struct challenge; tidak perlu baca register efuse | Tinggi (kode DA2) |
| Capture EMSG saat Phoenix | **Wajib disiapkan sebelum sesi.** Yang ditangkap blob host→device devctrl 0x2000B (ciphertext RSA-OAEP, diperkirakan 256 byte) + challenge 0x40013 pendahulunya | Tinggi mekanismenya; format sesi Phoenix persis belum teramati |
| Replay EMSG tertangkap | **Sah seunit tanpa expiry menurut kode DA2 ini**, lintas reboot/sesi; tidak terikat random sesi, timestamp, versi/hash DA, atau model secara eksplisit — hanya HRID[0:8] + modulus SLA | Tinggi (kode), belum uji perangkat |
| Risiko latch | **Satu percobaan SLA gagal per sesi DA2** (latch dispatcher), bukan lockout permanen; sesi DA diulang dari awal untuk coba lagi | Tinggi (kode jalur-1/fuzz-da2) |

## 1. HRID unik per SoC atau per model?

### Bukti lokal (kode DA2 terbukti P661N)
- `sla_get_random` 0x10974 membaca HRID 16 byte dari efuse
  0x11C10140..0x11C1014C (FUN_40012268, jalur-4). Efuse = OTP yang
  diprogram per die saat manufaktur, bukan konstanta firmware/model;
  nilai yang sama untuk semua unit tidak akan ditaruh di efuse.
- Ikatan EMSG hanya HRID[0:8] (chipid = hex16(SHA256(HRID[0:8]||HRID[0:8]))).
  Desain SLA Transsion ("Transsion Customized. 2025-01-16") mengikat
  otorisasi berbayar ke nilai ini; kalau nilainya per model, satu EMSG
  membuka semua unit model itu dan model bisnis auth per unit runtuh
  oleh desainnya sendiri. Inferensi desain, tapi kuat.
- Random challenge = SHA256(HRID[0:8]||HRID[0:8]) — diperlakukan sebagai
  rahasia per unit (deterministik, hanya di-XOR 1 byte TRNG).

### Bukti publik
- Source ATF MediaTek (mt8173, platform.h): `hwuid[4]` = "HW Unique id",
  `HRID[2]` = **"HW random id"** untuk TEE. Random ID per hardware,
  bukan kode model/batch.
  https://git.kaerulabs.com/mediatek-stuff/android_vendor_mediatek_trustzone_atf-mt8173/src/branch/master/v0.4/include/plat/common/platform.h
- Kernel MTK: DEVINFO_HRID_0 adalah indeks efuse devinfo (mt6885
  mtk_eem_config.h) — wilayah efuse per-chip (kalibrasi/identitas),
  bukan tabel model.
  https://os.unplugged.com/werunplugged/unplugged-kernel/src/commit/d30235b04cd3197d935dd42181b0730359fa010c/drivers/misc/mediatek/base/power/eem_v2/mt6885/inc/mtk_eem_config.h
- Log tool publik (OdinDay, MT6768): HRID 16 byte tampil sebagai nilai
  heksadesimal acak per perangkat, berdampingan ME_ID/SOCID yang juga
  unik per unit; log GSM forum berbagai model menunjukkan "Read HRID
  OK [16 bytes]" sebagai langkah identitas perangkat sebelum auth.
  Tidak ditemukan satu pun log dua unit model sama berbagi HRID, dan
  tidak ada dokumentasi HRID sebagai ID batch.
  https://odinday.com/operations/mediatek/mtk-v5/read-keys-1638
- mtkclient: efuse dibaca per perangkat (`da efuse`), HRID termasuk
  hardware keys per unit; README menyatakan perangkat DAA+SLA+Remote-Auth
  tidak punya solusi publik — konsisten auth terikat unit.
  https://github.com/bkerler/mtkclient/blob/HEAD/README-USAGE.md

### Yang belum terbukti
Belum ada pengukuran dua unit P661N langsung. Peluang lead ini benar
dinilai sangat kecil (<1% penilaian), tapi uji penutupnya murah dan
biner, jadi tetap layak dilakukan sekali — bukan karena peluangnya,
tapi karena biayanya nol kredit.

## 2. Cara baca HRID pra-SLA + feasibility banding dua unit

**Jalur utama, sudah ada di kode: devctrl 0x40013.**
- Registry pra-auth DA2 hanya 0x40013/0x2000B/0x2000C/0x40016
  (jalur-1 §2.1). 0x40013 `devc_get_dev_fw_info` 0x6890 tidak menerima
  input host; ia mengembalikan struct 0x44 byte:
  +0x00 versi 0x00010005, +0x04 random16, **+0x14 HRID16**,
  +0x24 HRID16 lagi + nol. Jadi HRID terbaca pra-SLA secara resmi oleh
  desain SLA sendiri (server membutuhkannya untuk menerbitkan EMSG).
- Prosedur banding: sesi DA stok biasa di tiap unit (preloader 0x2000,
  DA lolos DAA seperti yang sudah terbukti), panggil 0x40013 sekali,
  catat HRID[0:8] dari offset +0x14. Tanpa 0x2000B, tanpa tulis,
  tanpa kredit. Unit sehat memakai jalur yang sama persis supaya
  formatnya identik.
- Yang dibandingkan cukup 8 byte pertama (itu satu-satunya ikatan
  EMSG). Bandingkan sebagai hash di lokal; HRID adalah identifier
  unit — jangan dipublikasikan/diunggah mentah.

**Jalur yang TIDAK bisa:**
- Whitelist usbdl preloader (fuzz-preloader-protokol): read32/write32
  hanya WDT 0x10007000 len 0x1000 rw, 0x1001a080 len 4 rw, SRAM
  0x11f10000 len 0x1000 ro. Efuse 0x11C10140 di luar whitelist, ditolak
  validator. Jadi saran AI lain "baca 0x11C10140/44" tidak bisa lewat
  usbdl P661N — tapi tidak perlu, 0x40013 sudah memberi nilainya.
- Chip ID usbdl 0xe1: 16 byte MEID, bukan HRID. Berguna sebagai
  pembanding identitas kedua, tidak menggantikan HRID.
- DA peek/poke: tidak terdaftar pra-SLA (registry besar hanya sesudah
  sla_verify).

## 3. Capture EMSG saat Phoenix jalan

### Format sesi SLA (dari kode DA2)
1. Host memanggil devctrl **0x40013** → device balas struct challenge
   0x44 byte (versi, random16, HRID16, HRID16+nol), flag sesi = 1.
2. Host mengirim challenge/HRID ke server auth; server membalas EMSG:
   plaintext 0x48 byte (8 byte bebas pilihan penerbit + hex64
   SHA256(plain[0:8] || chipid32)) dibungkus **RSA-2048 OAEP** kunci
   publik modulus 0x4FF38 e=65537 → ciphertext diperkirakan **256 byte**
   (satu chunk OAEP; handler menerima blob ≤2MB dan mendekripsi per
   chunk 0x100, tapi plaintext sah hanya butuh satu chunk).
3. Host mengirim devctrl **0x2000B** dengan blob EMSG itu
   (transport DA: header 12 byte magic 0xFEEEEEEF + type + length,
   lalu payload). DA mendekripsi, cek flag pernah-0x40013, cek hash
   vs chipid(HRID[0:8]) → "SLA PASS" → registrasi perintah tulis.

### Persisnya yang harus ditangkap
- **Blob payload devctrl 0x2000B host→device utuh** (ciphertext EMSG),
  beserta panjangnya. Ini artefaknya; tanpa ini tidak ada replay.
- **Challenge 0x40013 pendahulunya** (struct 0x44) dalam sesi yang sama,
  untuk membuktikan EMSG itu terikat HRID unit mana.
- Konteks sesi: DA yang dipakai Phoenix (nama/hash bila terlihat),
  status balasan sesudah 0x2000B (SLA PASS / error code), timestamp,
  versi Phoenix, operasi yang dijalankan, kredit terpotong berapa.
- Cara: USB capture di PC yang menjalankan Phoenix (USBPcap+Wireshark
  di Windows) dimulai SEBELUM device dicolok, simpan pcap mentah;
  salin juga folder log/cache Phoenix sesudahnya. Capture harus dari
  sesi sah milik sendiri. Jangan mengandalkan log UI Phoenix — blob
  biner hampir pasti tidak dicetak di log teks.
- Risiko praktis: Phoenix mungkin memakai DA/jalur auth sendiri yang
  tidak persis devctrl DA2 stok. Capture mentah tetap menangkap apa
  pun yang dikirim; identifikasi blob 0x2000B dilakukan sesudahnya dari
  framing transport (magic 0xFEEEEEEF) di pcap. Kalau Phoenix ternyata
  tidak melewati SLA DA2 sama sekali (mis. DA lain yang sudah terbuka),
  capture tetap bernilai sebagai bukti jalur apa yang dipakai.

### Replay: sah, tanpa expiry, dengan syarat
- Menurut kode: sesi DA baru → panggil 0x40013 (flag=1) → kirim EMSG
  lama ke 0x2000B. Random sesi tidak dibandingkan, tidak ada timestamp/
  expiry/counter di sla_verify, plaintext di luar 0x48 byte diabaikan.
- Tidak terikat versi/hash DA atau model secara eksplisit — hanya
  modulus SLA + HRID[0:8]. Klaim AI lain soal ini benar: jangan buang
  waktu mencari DA yang "cocok", yang menentukan modulusnya sama.
  DA masa depan bisa mengubah ini; replay mengandalkan DA build ini.
- **Latch (koreksi penting atas jalur-4):** sla_verify sendiri tidak
  punya counter dan flag tidak dinolkan, TAPI dispatcher DA2 melatch
  sesi pada satu error serius (0xC002004A dekripsi gagal / 0xC0020004
  mismatch termasuk): sesudah satu 0x2000B gagal, devctrl lain dibalas
  0xC0010001 sampai sesi DA diulang dari awal (jalur-1 §2.1,
  fuzz-da2-praauth). Jadi **satu percobaan SLA per sesi DA2**, bukan
  lockout permanen — pulih dengan sesi DA baru. Implikasi uji: jangan
  kirim EMSG tebakan/EMSG unit lain dulu "buat coba-coba" dalam sesi
  yang sama dengan rencana flash; dan capture yang salah potong
  membakar satu sesi, bukan unitnya.
- EMSG tertangkap = kredensial bearer seunit permanen menurut kode ini.
  Simpan seperti kunci: offline, jangan disebar/diunggah.

## 4. Uji termurah, urut
1. **Banding HRID dua unit** (nol kredit, read-only): 0x40013 di unit
   target + unit sehat, bandingkan HRID[0:8] sebagai hash lokal.
   Beda (hampir pasti) → lead batch mati dengan bukti. Sama →
   EMSG jadi per model, dampak sangat besar.
2. **Siapkan capture sebelum Phoenix dijalankan**: USBPcap terpasang
   dan teruji merekam port preloader, ruang simpan pcap, salin log
   Phoenix sesudah sesi. Ini tidak bisa diulang sesudah kredit terpotong.
3. Sesudah capture: identifikasi blob 0x2000B di pcap, simpan EMSG +
   challenge + konteks sesi sebagai satu paket privat.
4. Uji replay (hanya bila EMSG tertangkap): sesi DA read-only,
   0x40013 → 0x2000B EMSG lama, cek SLA PASS, tanpa menulis apa pun.
   Satu percobaan per sesi; gagal = ulang sesi, bukan ulang tebakan
   dalam sesi yang sama.
