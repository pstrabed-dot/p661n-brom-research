# P661N Unbrick Research

Riset unbrick gratis Itel P55 5G (P661N, MT6833, UFS A/B) yang brick:
bootloader terkunci, layar hitam, terdeteksi preloader USB PID `0x2000`
(bukan BROM `0x0003`). DA stok lolos DAA/sync, target config `0x5`
(SBC+DAA aktif), tapi DA2 menuntut jawaban SLA per sesi dari server
Transsion untuk operasi tulis/flash.

Repo ini adalah serah-terima konteks lengkap: semua jalur yang sudah
dibedah, statusnya, bukti offset/hash, dan yang masih terbuka — supaya
AI/teknisi lain bisa melanjutkan tanpa konteks ulang.

## Baca urut

1. `STATUS.md` — vonis terbaru per jalur + langkah berikutnya.
2. `LAPORAN-GABUNGAN.txt` — laporan utuh semua yang dicoba (29 Des 2026).
3. `reports/2026-12-29/` — bedah permukaan lengkap (DA1, DA2, protokol
   preloader, parser, CVE, REA, alternatif, lead BOOT_MISC, HRID/EMSG).
4. `reports/2026-12-28/` — bedah semua jalur + sapuan web saturasi.
5. `HANDOFF-PROMPT.txt` — prompt siap tempel untuk AI lain.

## Aturan bukti

- Pisahkan fakta terbukti / inferensi / tidak tahu. Beri keyakinan.
- Klaim web wajib URL + tanggal akses. Jangan mengarang offset/log/kasus.
- Jalur berstatus MATI jangan diulang tanpa bukti baru yang spesifik.
- Offline code analysis bukan bukti jalan di perangkat.

## Bahan bukti

- Dump preloader A/B build `20250106-150845`, 4.194.304 byte,
  SHA-256 `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73`,
  VA = file offset + `0x1FFF10`.
- GPT asli user LU unit sehat: 58 entri, CRC cocok, SHA-256
  `8d9ef3dcc5d17968a679ba14e8c29a637162963b8b45fbd0f31d62c172f6a603`.
- DA stok MT6833 (DA1/DA2), LK/TEE/SSPM slot B, MCUPM A/B, DTBO, expdb sehat.
- Belum ada file dari unit brick itu sendiri (expdb/GPT/misc/log Phoenix).
