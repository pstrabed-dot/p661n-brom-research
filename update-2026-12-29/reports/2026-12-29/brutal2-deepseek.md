# Panel debat DeepSeek — sudut 5 brutal-2, 29 Des 2026

Model `hms/deepseek-v4.1-flash-free` via 9Router lokal
(`POST /v1/chat/completions`, GET /v1/models dicek dulu; API langsung
401 tanpa key lokal, key dipakai programatis dari konfigurasi OpenCode
yang sudah ada, tidak ditampilkan/dicatat). 5 putaran: (1) serang vonis +
permukaan terlewat, (2) rantai TXWIN, (3) uji donor, (4) serang klaim
sendiri, (5) revisi sesudah bukti verifikasi + temuan paralel DA2-FIFO/
PMIC dilempar balik. Yang dikirim hanya ringkasan teknis anonim dari
ledger publik repo; nama orang diganti "unit brick", nol data pribadi/
token/password. HP tidak disentuh, tidak ada pesan ke orang.
Transkrip mentah: `brutal2-deepseek-raw.json` (folder sama).

Catatan proses: percobaan pertama via OpenCode agent menggantung
>9 menit lalu runtime restart (9Router ikut mati, dinyalakan ulang);
jalur POST langsung menjawab 20–109 dtk/putaran. Putaran 1–3 terpotong
batas completion (reasoning menghabiskan kuota output, usage
completion mentok 8.000/putaran) — ekor putaran 1 dan sebagian putaran 2
hilang; putaran 5 menutup celah terpentingnya.

## Token terpakai (dari usage API)

| Putaran | Prompt | Completion | Total |
|---|---|---|---|
| 1 | 3.680 | 8.000 | 11.680 |
| 2 | 6.748 | 8.000 | 14.748 |
| 3 | 7.974 | 8.000 | 15.974 |
| 4 | 10.703 | 6.545 | 17.248 |
| 5 | 3.398 | 2.832 | 6.230 |
| **Total tercatat** | **32.503** | **33.377** | **65.880** |

Di luar itu: 2 ping uji (±2.670 token yang tercatat usage-nya, satu
lagi sekelas) + percobaan OpenCode yang terputus restart (usage tidak
tercatat, tidak bisa dihitung). Total keseluruhan jauh di bawah
ratusan ribu; kuota 100M praktis utuh.

## Ringkasan debat

**Serangan terkuat DeepSeek (putaran 1–2):** vonis kita mencampur
"cacat ada" dengan "cacat tercapai" — reachability EP OUT sebelum
handshake belum dibuktikan perangkat; "read TX sedang-tinggi" tidak
konsisten karena read adalah superset prasyarat write (5 paket tembus
+ konsumen TX jalan + host baca IN); probabilitas rantai penuh TXWIN
ke tulis flash ia hitung <0,1–0,5% (putaran 2), lalu probabilitas
terkalibrasi putaran 4: overflow teramati 15–20%, read 8–12%, write
EP0 4–7%, kontrol aliran 1–2,5%, unbrick 0,3–0,7%. Prioritasnya:
dump descriptor unit brick (gratis) > uji donor > capture berbayar.

**Koreksi diri putaran 4 (bernilai):** mencabut argumen GPT-nya
sendiri, mencabut angka risiko donor karangannya, mengakui perkalian
probabilitasnya presisi palsu, dan membingkai ulang endgame: bila
kontrol aliran tercapai, SLA bukan gate — kode sendiri di preloader
bisa memanggil rutin storage preloader langsung; gate sebenarnya
verifikasi image boot berikutnya. Ini koreksi bingkai yang benar
secara konsep (lihat tabel).

**Putaran 5** (sesudah bukti descriptor/pointer/EMI + temuan paralel
dilempar balik): S1 naik hanya ke 22–28%, read 8–11%, write 5–8%,
kontrol 1,5–3%, unbrick tetap 0,3–0,7%. Ia menilai temuan DA2-FIFO
pra-SLA (sudut 3, C3) satu-satunya yang bisa menyalip TXWIN bila flag
DMA terbukti nol, dan menjadikannya prioritas offline tunggal;
PMIC 0xc7 dinilai primitif kuat tapi rantai dampak lemah (~15%
melampaui TXWIN).

## Tabel klaim + verifikasi

Status: **T** terverifikasi ke binary/laporan kita, **S** salah,
**?** tidak bisa dicek offline / spekulasi berlabel.

| # | Klaim DeepSeek | Status | Bukti verifikasi |
|---|---|---|---|
| 1 | Reachability EP OUT pra-handshake belum terbukti; "pre-auth terbukti" overclaim | **T sebagian** | Kode: descriptor template binary EP1 OUT/IN bulk HS 512 (file 0x690ac, dicek byte langsung), SET_CONFIGURATION 0x2448e0→0x2453ec konfigurasi 4 endpoint, loop handshake 0x227f6e memanggil service 0x24542c berulang sebelum sukses, handler bulk OUT 0x244b72→RX 0x244288 (disassembly ulang sesi ini). Sisa belum terbukti: enumerasi+SET_CONFIGURATION host selesai dalam jendela 2500 ms di unit nyata + perilaku DMA count. Jadi gerbangnya jauh lebih sempit dari klaim DeepSeek, tapi belum nol. |
| 2 | Read TX harus di bawah write; "sedang-tinggi" inkonsisten | **T (logika)** | Aritmetika layout txwin-layout-ram: EP0 +0x424 (paket ke-3), TX +0x964 (paket ke-5); read butuh semua prasyarat write + konsumen TX + IN. Label kita sebaiknya: primitif geometris sedang-tinggi, probabilitas observasi rendah-sedang. |
| 3 | Korupsi pointer EP0 sebelum TX bisa memutus loop sebelum paket ke-5 | **?** | Plausibel; apakah EP0 struct dipakai di antara paket OUT bulk belum dibuktikan offline (handler EP0 vs bulk terpisah 0x2445c8). Uji donor yang memutuskan. |
| 4 | BOOT_MISC0 85–90% (bukan 90–95%); residual efuse vs GFH | **T sebagian** | brutal-bootmisc: keduanya dicek, efuse bit8 ATAU GFH+0x2c==0xc975e033, record ada di preloader stok; jadi sumbernya tidak mengubah hasil selama record terbawa. Sisa ketidakpastian asli = ekstrapolasi BootROM MT6833, sudah dinyatakan laporan. Angka DeepSeek tidak lebih berdasar. |
| 5 | DA1 EMI "<2%" angka tanpa mekanisme pemblokir | **S** | alternatif-da1-emi punya mekanismenya: malloc-wrap → memset(buf,0,len~4GB) sebelum recv, nilai tulis nol, fault/hang sebelum data host; OOB read ke konfigurasi DRAM. DeepSeek menyerang ringkasan ledger, bukan laporan penuhnya. |
| 6 | GPT 58 entri tanpa preloader = kontradiksi, force-BROM hidup | **S, dicabut sendiri R4** | peta-forcebrom addendum: preloader_a/b = boot LU mmcblk0boot0/1, GPT user tanpa preloader normal UFS A/B. |
| 7 | Dump descriptor brick = uji termurah penentu, prioritas di atas capture | **S sebagian** | Template descriptor sudah diketahui dari binary (klaim 1); dump runtime hanya mengonfirmasi HS/konfigurasi, tidak menjawab DMA/timing. Capture Phoenix tetap nomor satu: kredit/sesi berbayar bisa hangus, descriptor bisa kapan saja. Urutan DeepSeek ditolak. |
| 8 | Permukaan terlewat: depth≥4/indirect call, controller USB, DA1/DA2 pra-auth, bignum timing oracle, META/LK, DRAM-aktif, downgrade | **T sebagai daftar, bukan temuan** | Hampir semua sudah di tabel brutal2-cakupan (A12/A14/A15, B7, C3/C7/C8, E1) dengan status BT/TI. Yang benar-benar ia tangkap generik: DA2 pra-auth (tanpa mekanisme FIFO-nya) dan LK/META. Yang ia lewatkan total: PMIC cmd 0xc6/0xc7 tanpa whitelist (A9) dan mekanisme persis DA2-FIFO (C3) — dua lubang teratas sudut 3 tidak ditemukan panel ini. |
| 9 | Probabilitas rantai R2 (S1 55% → flash ~0,05%) lalu R4 (S1 15–20%, unbrick 0,3–0,7%) lalu R5 (S1 22–28%) | **?** | Angka subjektif, berayun 3× antar-putaran tanpa data baru di antara R2→R4; ia sendiri mengakui presisi palsu. Dipakai hanya sebagai urutan besar: unbrick via TXWIN <1% usaha wajar. S1 R5 juga salah alasan ("clamp/geometri belum terbukti" — padahal terbukti kode+layout; konteks putaran 5 memang diringkas). |
| 10 | Paket ke-5 menimpa +0x8bc…+0x91c dan TX pointer | **S aritmetika** | Paket ke-5 = offset +0x800…+0x9ff; TX pointer +0x964 di dalamnya, rentang +0x8bc salah hitung. Kesimpulan (paket ke-3 kena EP0, ke-5 kena TX) tetap benar. |
| 11 | Tangga uji butuh short-packet; tanpa itu lompatan pertama 0x600 | **? cenderung S** | Bulk OUT host lazim mengirim transfer pendek (<512) dan count register membaca panjang aktual — tapi perilaku controller MT6833 persisnya belum teruji perangkat (A15). Diperlakukan sebagai variabel uji donor, bukan premis. |
| 12 | O1: nilai pointer asli tak diketahui, tulis buta | **S** | txwin-layout-ram: pointer awal = struct+0x1c dari init 0x24500c → EP0 0x275e38, TX 0x276378. Sudah diketahui sebelum debat; DeepSeek tidak menurunkan dari konteks yang diberikan. |
| 13 | Risiko donor mati permanen 40–70% (T3–T5); donor terkunci tak bisa backup | **S, dicabut sendiri R4** | Tulis hanya RAM sesi preloader; tidak ada jalur tulis storage di overflow ini (txwin-layout §5: hang pulih power-cycle). Premis "donor = unit brick" juga keliru dari tugas (donor cadangan). |
| 14 | Endgame bukan SLA bypass: kode sendiri → rutin storage preloader; gate = verifikasi boot berikutnya | **T konsep, ? angka** | Preloader memang memuat driver UFS/partisi (cakupan A12/D9); SLA menggerbangi jalur DA, bukan CPU. P(S7\|S4) 60% karangannya tidak berdasar; verifikasi preloader oleh BootROM tiap boot memang belum terverifikasi di ledger kita. |
| 15 | DA2-FIFO bisa menyalip TXWIN bila flag DMA nol; uji offline flag+BSS penentu (R5) | **T sejalan sudut 3** | brutal2-cakupan C3 persis: flag 0x4006C7F0, setter 0x41428 tak terpanggil sesi normal, asumsi BSS. Usulan emulasinya salah arah tulis (count<sisa; yang benar count>sisa) — detail, bukan substansi. |
| 16 | PMIC 0xc7 primitif kuat, rantai lemah, ~15% melampaui TXWIN | **?** | Primitif terverifikasi fuzz-preloader-protokol (0xc6/0xc7 tanpa whitelist, sesudah handshake usbdl, tanpa SLA). Efek per-register memang belum dipetakan (A9 BT). Angka 15% subjektif. |
| 17 | MT6833 bisa eMMC atau UFS; storage belum diketahui | **S untuk unit ini** | Laporan kita: dump_preloader_ufs, GPT UFS A/B, boot LU. DeepSeek generik dari nama SoC. |
| 18 | Kenapa belum ada unbrick publik: gerbang S1, observasi buta, endgame besar, insentif sempit | **? masuk akal** | Konsisten ledger (nol log/PoC, brutal2-web). Bukan bukti, tapi penjelasan yang tidak bertentangan. |

Tidak ditemukan halusinasi offset/CVE baru yang berbahaya: DeepSeek
memakai offset dari konteks, menandai spekulasi, dan mencabut klaimnya
sendiri di R4. Kesalahan utamanya kelas lain: menyerang ringkasan
seolah laporan penuh (klaim 5, 12), aritmetika paket (10), premis
donor (13), dan probabilitas berayun (9).

## Vonis sesudah panel

Tidak berubah arah. Panel menguatkan dua penajaman label kita:
(1) "read TX sedang-tinggi" → primitif geometris sedang-tinggi,
observasi rendah-sedang; (2) endgame TXWIN dibingkai kontrol aliran →
storage langsung, bukan SLA bypass. Serangan reachability-nya
menyempit sesudah verifikasi descriptor/loop service, sisa gerbang
nyata = timing enumerasi + perilaku DMA di perangkat. Panel tidak
menemukan permukaan baru di luar tabel cakupan sudut 3, dan melewatkan
dua lubang teratasnya (DA2-FIFO mekanisme, PMIC 0xc7) sampai dilempar
balik di putaran 5 — sesudah itu ia sepakat DA2-FIFO prioritas offline
berikutnya. Prioritas lapangan tetap: capture Phoenix dulu, descriptor
dump bukan pengganti, uji TXWIN/DA2-FIFO hanya donor sesudah capture.
