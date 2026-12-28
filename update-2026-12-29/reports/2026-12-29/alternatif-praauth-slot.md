# Alternatif pra-auth + pindah slot P661N — audit ulang 29 Des 2026

Offline/read-only. HP tidak disentuh. Bahan: jalur-1/3/4/6 (28 Des),
partisi-bootlu + hasil GPT/misc asli (29 Des), disassembly ulang sendiri
dump preloader (VA=file+0x1FFF10) untuk slot/meta. DA offset = region DA2
(VA 0x40000000+off), DA1 VA 0x200000+off.

Kondisi acuan: preloader 0x2000 hidup, DA stok lolos DAA, tulis kena SLA
DA2, force-BROM tombol mati (GPT user 58 entri, tanpa preloader_a/b;
misc=sdc3, expdb=sdc5).

## Vonis ringkas

| Jalur | Vonis | Bukti inti |
|---|---|---|
| Handler pra-auth DA2 tulis misc/partisi | **Mati** | Registry pra-auth 0x11B68 hanya 0x40013/0x2000B/0x2000C/0x40016; tulis/baca partisi hanya registrasi besar 0x11888 sesudah sla_verify |
| Transport clamp bypass | **Mati** | Recv inti 0x4000729C clamp 0x72DA–F0, payload >kapasitas tidak dibaca |
| Signature ekor DA2 256B | **Bukan celah** | Tidak diverifikasi/dikirim; DA1 hash code penuh, mismatch 0xC0070004 |
| EMSG replay | **Hidup bersyarat** | Terikat HRID[0:8], random tak dibandingkan; butuh EMSG sah unit itu pernah tertangkap |
| Latch gagal SLA | **Satu percobaan/sesi** | 0xC002004A/0xC0020004 melatch; devctrl lain 0xC0010001 sampai sesi ulang |
| Ubah misc/bootctrl via DA pra-auth | **Mati** | Tidak ada handler tulis terdaftar pra-SLA; DA1 pun tanpa tulis storage |
| Pindah slot otomatis retry | **Hidup bersyarat, digerbangi successful** | Pemilih slot preloader 0x205FC8 tiap boot; decrement retry hanya bila successful=0 |
| Paksa pindah slot via tombol/meta/fast_meta | **Mati sebagai pemaksa slot** | 3keys/fast_meta/token meta hanya set boot mode ke LK; meta digerbang tran_meta_auth |
| Meta mode memberi tulis | **Tidak terbukti/mati di preloader** | Preloader hanya set mode; METAMETA wajib challenge-response 0x23E4DC; tulis meta ada di LK (belum terjangkau bila LK rusak) |

## 1. Pra-auth DA2 (audit ulang jalur-1)

Registry pra-auth FUN_40011B68 (off 0x11B68): sentinel 0x10000/0xE0000,
dispatcher 0x10009, devctrl 0x40013 get_dev_fw_info (0x6890, tanpa input
host, keluar struct 0x44), 0x2000B set_remote_sec_policy (0x6950, blob
EMSG ≤0x200000 → sla_verify 0x10A4C), 0x2000C set_all_in_one_signature
(0x67F0, blob ≤0x800000 sekali pakai, disimpan global, tak diparse
pra-SLA), 0x40016 SLA status=1 (0x6F54). Registrasi besar 0x11888
(12 major + ±30 devctrl incl. download/upload/format/write/read) hanya
dari sukses sla_verify (bl di 0x69D0) atau cabang mati predikat
FUN_4004A974=konstanta 1. Baca partisi pun 0xC0010003 pra-auth
(bukti perangkat lama).

Transport: recv inti 0x4000729C, magic 0xFEEEEEEF, clamp kapasitas
handler di 0x72DA–F0 (length>kapasitas → 0xC0010006, payload tak
dibaca), low-level USB baca per byte tepat length. Sisa risiko hanya
desync stream (DoS sesi) dan parser isi blob (OAEP chunk 0x100 aman;
all-in-one tak diparse). DA1: 22 entry unconditional, tanpa tulis
storage; sram_write_test mati feature=konstanta 0, ctrl_ram_test
terclamp DRAM, sisa parser EMI cmd_init_dram len<0x70 (jalur lain).

Signature ekor: kontainer DA2 size 0x6705C=code 0x66F5C+sig 0x100;
DA1 cmd_boot_to hash SHA-256 code saja vs tertanam 0x23B740, sig tak
pernah dikirim/diverifikasi di perangkat. Mengutak-atik ekor = nol efek;
code terhash penuh.

EMSG: modulus 0x4FF38 RSA-2048 e=65537, dekripsi OAEP dulu, cek flag
pernah 0x40013, banding hex64(SHA256(plain[0:8]||chipid)) vs
plain[8:0x48], chipid dari HRID[0:8] saja. Random sesi (SHA256 HRID
XOR 1 byte TRNG) tidak dibandingkan; tanpa expiry/counter/lockout di
sla_verify. Replay seunit terbuka menurut kode, lintas unit gagal,
tanpa EMSG tertangkap tidak membuka apa pun. Latch dispatcher:
gagal SLA melatch sesi DA2 (satu percobaan per sesi; sesi baru =
ulang DA dari awal, flag get_random reset bersama RAM DA).

## 2. Misc/bootctrl tanpa SLA

Lewat DA: mati (di atas). Lewat preloader sendiri: ada tulis internal
misc offset 0x800/0x20 via part_write 0x234A60 di 0x206F8C/0x206FAE
(fungsi metadata 0x206D44 mode tulis 1/2), tapi pemicunya hanya logika
internal boot, bukan input host:
- metadata magic/CRC rusak → default slot0 0xFF, slot1 0x7F (prioritas
  A=15 > B=7) ditulis balik (0x206E6A–76). Host tak bisa merusak misc
  tanpa jalur tulis, jadi tak bisa memicu ini dari luar.
- retry decrement / mark unbootable / rollback (di bawah).
Tidak ada perintah USB/DA pra-auth yang memanggil penulis metadata ini
dengan nilai host. Caller 0x206D44 hanya helper bootctrl
0x207068/0x207100/0x2071FC/0x207250/0x207318/0x207394 + rekursi default.

Catatan GPT baru: misc memang entri GPT (sdc3, 0,5 MiB) sehingga
sesudah SLA cmd_write_data/download ke misc secara nama mungkin
(policy misc perlu cek tabel; belum diaudit khusus), tapi itu pasca-SLA,
bukan alternatif gratis. Sebaliknya entri preloader tidak ada di GPT,
jadi klaim jalur-3 "format_partition preloader sesudah SLA" kini
bersyarat entri sintetis DA yang belum terbukti.

## 3. Pindah slot otomatis: mekanisme retry preloader (temuan dirinci)

Pemilih slot 0x205FC8 dipanggil platform_init di 0x235CE2, tiap boot,
sebelum handshake/load image:
1. Suffix dari prioritas misc 0x207068 (byte +0xC/+0xE nibble bawah;
   retry bit4–6 hanya di-print; magic rusak → _a).
2. Retry slot aktif 0x2071FC, validitas 0x2072CC (salah satu prioritas
   nonzero), successful 0x207394 (bit7 slot aktif).
3. Bila successful=1: selesai, **retry tidak pernah berkurang**.
4. Bila successful=0 dan retry>0: 0x207250 decrement retry, tulis misc.
   Boot ini tetap slot sama.
5. Bila successful=0 dan retry=0: 0x207318 mark unbootable (prioritas
   slot aktif=0, successful dibersihkan, tulis misc), lalu bila slot
   sebelah prioritas nonzero suffix global diganti ke slot sebelah
   untuk boot ini juga (0x20608A–B0) + rollback_slot 0x207100
   (prioritas target=0xF, sebelah diturunkan ke 0xE bila 0xF).
6. Kedua prioritas 0 → "no valid slot", boot_mode=2 (0x2060B4–C6).

Syarat pindah otomatis menolong unit matot, semuanya harus benar:
(a) kerusakan hanya di slot aktif, slot sebelah set-nya sehat;
(b) successful slot aktif = 0 (belum pernah boot sukses sejak update
terakhir — bila slot pernah sukses lalu rusak karena flash, bit tetap
1 dan mekanisme ini tidak akan pernah jalan);
(c) prioritas slot sebelah nonzero; (d) boot mencapai platform_init
(preloader hidup = ya); (e) metadata misc valid.
Retry awal umumnya kecil (misc sehat user: 0x9E/0x9F = successful 1,
retry 1, prioritas 14/15 — contoh successful mengunci mekanisme).
Power-cycle berulang hanya berguna bila (b) terpenuhi; jumlah boot
= retry+1. Tanpa baca misc unit target, tidak tahu (b)/(c) — dan baca
misc via DA pun digerbang SLA. Ini jalur gratis satu-satunya yang
hidup di kertas, tapi peluangnya bergantung keadaan metadata yang
belum terukur, dan riwayat full-flash kedua slot melemahkannya.

## 4. 3keys / fast_meta / meta mode

- 3keys 0x235C04: VolUp+VolDown+uuswitch → boot_mode=2, set_flag,
  GPIO uuswitch. Tidak menyentuh misc/slot, tidak memberi tulis di
  preloader; meneruskan mode meta/UART ke LK.
- fast_meta: pin GPIO 0x3F/proinfo (read_meta_proinfo 0x235ED8),
  efuse META DIS 0x24DAF8 bisa mematikan; aktif → bypass handshake,
  serah LK mode meta. Bukan BROM, bukan tulis, bukan pindah slot.
- Token USB callback 0x22A854: DISCONNECT/AT+NBOOT/METAMETA/ADVEMETA/
  FACTORYM/FASTBOOT/METAFORB hanya set boot-mode global untuk LK.
  METAMETA digerbang tran_meta_auth 0x23E4DC (bl di 0x22A958):
  challenge "METASLA" + respons hash 16 byte dibandingkan
  (0x23E5C8–EC) — gagal → "tran_meta_auth failed", mode tidak diset.
  ADVEMETA/FACTORYM tanpa auth itu di preloader, tapi tetap hanya
  mode ke LK; kemampuan tulis meta (Maui META) hidup di LK/kernel
  meta, yang pada unit matot belum terbukti terjangkau (LK slot aktif
  bisa jadi yang rusak). Tidak ada bukti meta memberi tulis partisi
  misc/boot-chain tanpa auth di model ini.
- DA1 cmd_shutdown mode fastboot: hanya reboot ke LK fastboot;
  UBL off + LK rusak = tidak membuka tulis.

## Kesimpulan alternatif gratis

Tidak ada jalur tulis/pindah-slot paksa tanpa SLA yang hidup dari
host. Yang tersisa: (1) pindah slot otomatis retry — gratis tapi
syarat successful=0 + slot sebelah sehat belum terukur dan riwayat
flash melemahkan; (2) EMSG replay — butuh EMSG seunit tertangkap;
(3) parser EMI DA1 — kelas bug, jalur investigator lain. Selain itu
auth berbayar (Phoenix yang sudah dibeli) / service center.
Uji gratis termurah yang masuk akal: power-cycle beberapa kali
(retry+1, mis. 8x) sambil pantau PID/layar — hanya menolong bila
syarat §3 terpenuhi, nol risiko tulis; berhenti bila tidak berubah.
Jangan kirim EMSG tebakan berulang dalam satu sesi (latch).
