# Brutal89 — Sintesis mentok: semua sudut offline brutal83 tertutup/dikerjakan, sisa hanya fakta lapangan/donor — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
prosedur host/flash/kirim/beli/login. Bahan dibaca asli
run ini: `brutal83-audit-lengkap.md` (daftar sudut +
vonis mentok bersyarat), `brutal84-korpus-era-g.md`,
`brutal85-dts-trm.md`, `brutal86-servis-closure.md`,
`brutal87-formal-model.md`,
`brutal88-parser-diferensial.md`, dan laporan staging
`repo-staging-52-86.md` untuk keadaan repo. Ini sintesis
penutup sudut, bukan panel: tidak ada titik digeser,
tidak ada vonis mati dibuka ulang, tidak ada lead baru.

## Vonis

**Sudut offline brutal83 selesai. Riset offline mentok
penuh untuk pertanyaan yang mengikat, dan kini juga
mentok untuk daftar kebersihan ledger yang brutal83
sisakan.** Setiap sudut §1 brutal83 sudah dikerjakan
di brutal84–88 (§1 tabel di bawah) dengan hasil persis
kelas yang brutal83 ramalkan: penyempitan event,
denominator, atau pembuktian ulang mekanisme — ΔU
eksak 0,00pp di kelima putaran. Angka berdiri tidak
bergerak satu digit pun: **U kontinuitas
0.6176377227799%**, **plafon sensitivitas garpu-b
S_b=5.2048781706700%** pada S_b=1, jarak ke target 60%
adalah **59.3823622772201pp** di titik kontinuitas dan
**54.79512182933pp** di plafon aljabar (dihitung run
ini dari dua angka ledger). **Free unbrick BELUM
tercapai; target kemungkinan ≥60% belum tercapai dan
tidak bisa dicapai dari bahan offline yang ada** —
pengali yang mengikat (era signer unit, reaksi silikon,
dinamika diversi, residu S_b, distribusi w_i, massa
event 0,85) adalah fakta keadaan unit/silikon/populasi,
bukan fakta kode, dan brutal84–88 menutup satu per satu
jalan offline terakhir untuk menyentuhnya tanpa fakta
itu. Yang tersisa menentukan massa hanya dua kelas:
**fakta lapangan** (keadaan unit dan sesi yang sudah
terjadi) dan **fakta donor** (dinamika silikon unit
lain) — keduanya di luar izin dan jangkauan kerja
offline, dicatat sebagai gerbang keputusan terpisah,
bukan prosedur.

## 1. Peta penutupan sudut brutal83 §1

| Sudut brutal83 | Dikerjakan | Hasil penutup | ΔU |
|---|---|---|---|
| §1.1 Denominator korpus publik untuk g | brutal84 | Korpus terbangun: 25 build bertanggal/5 model MT6833, era ≤2023 12,0% / 2024 56,0% / Jan–19Feb2025 8,0% / pasca-19Feb2025 24,0%; signer K2 stabil 3/3 preloader terverifikasi Okt-2024–Feb-2025 + 2/2 generasi DA, rotasi teramati 0, nol sampel isi pasca-19-Feb-2025. Kelas bukti g **tidak berubah** (tetap 0,561 placeholder campuran skenario): tanggal build sistem tidak menentukan preloader (OTA tanpa preloader), frekuensi listing bukan distribusi populasi unit, P(rotasi\|era pasca-Feb-2025) tetap nol sampel. Sudut tertutup sebagai denominator; yang tersisa satu kelas sampel isi pasca-era, aksesnya premium/password/toko — fakta lapangan/akses, bukan listing offline lagi. | 0,00pp |
| §1.2 Sumber kernel/DTS MT6833 untuk default DEVAPC/EMI (E8/E18) | brutal85 | DTS vendor publik mengkonfirmasi base DEVAPC + aperture sramrom, EMI MPU 32×16 dengan `slverr=<0>`; driver menaruh SRAMROM satu slave vio 394 tanpa indeks kontrol, nol entri cache-share/subregion, klasifikasi SRAMROM hanya ≤0x1FFFFF. Nilai default/reset DEVAPC tahap DA **terbukti tidak terpublikasi** (izin dipegang TrustZone/ATF, kernel hanya clear status/unmask IRQ/baca via SMC) — sudut offline mentok di batas TrustZone, bukan ketiadaan DTS. E8 terbuka-formal menyusut lagi, E18 terkupas sebagian, keduanya tidak tertutup. | 0,00pp |
| §1.3 TRM Cortex-A55/A76 external-abort (E11) | brutal85 | TRM A76 mencatat UE untuk external abort respons data-cache-maintenance; A55 tidak memuat klausul itu; copyback SERR tertutup nol line dirty; sync/async tetap IMPLEMENTATION DEFINED menurut RAS Arm, halaman Responses spesifik A55/A76 tetap tidak ditemukan. Celah brutal81 menyusut, tidak hilang: E11 terbuka-kecil menyempit, penutupnya fakta silikon donor. | 0,00pp |
| §1.4 Verifikasi simbolik/formal dispatcher & registry | brutal87 | Sertifikat bersyarat terbit: model keadaan inert dari tabel lama + BFS exhaustif + invarian induktif membuktikan handler pasca-SLA tak tercapai pra-auth dalam model, flag preloader hanya dari D7-sukses, registry DA1 ∩ storage = ∅ kedua generasi — dengan enam premis transkripsi eksplisit sebagai satu-satunya titik serang. Pembuktian ulang mekanisme persis ramalan brutal83, bukan permukaan baru. | 0,00pp |
| §1.5 Fuzzing diferensial parser antar-implementasi | brutal87 (antar-generasi) + brutal88 (antar-implementasi) | Antar-generasi: persis divergensi ledger, nol baru (pra-SLA identik, satu baca-status DA1-2023, wrap ram_test 2023 terkarakterisasi tertutup, bounds-check pasca 2024). Antar-implementasi cert/seccfg/GPT: cert beda persis kelas OID.12 DA2, seccfg beda persis kelas brutal38 (343 kasus terdefinisi), GPT kernel↔preloader beda struktural terkarakterisasi penuh tapi taint-nya storage internal terpercaya — prasyaratnya sudah punya tulis storage. Sudut tertutup sebagai daftar divergensi, bukan jalur pra-auth. Sisa cakupan dinyatakan: 49 kasus seccfg bak-hash-salah dan parser GPT LK/DA2 tidak dispesifikasikan bahan, dikeluarkan bukan direka; kelasnya tetap penyempitan taint. | 0,00pp |
| §1.6 Penyebut closure total per binary | brutal86 | Terhitung 4/5 binary dari bahan laporan: preloader 327/1.331 target BL = 24,57% (batas bawah semu), DA1 371/599 = 61,94% (metode ops-table tidak sebanding), DA2 pra-SLA 181/639 = 28,33%, LK 360/2.255 = 15,96% direplikasi dua enumerasi, recovery tanpa numerator fungsi — persen tidak terdefinisi, bukan nol. Klaim kelengkapan kini punya penyebut; persen antar-binary tidak sebanding dan tidak dirata-rata. | 0,00pp |
| §1.7 Kanal dokumen servis untuk L | brutal86 | Kanal resmi ada dan terdokumentasi publik; perbaikan gratis hanya dalam garansi untuk kerusakan non-artifisial, pengecualian tertulis modifikasi tidak sah di kebijakan wilayah lain, software gratis hanya promo wilayah/tanggal untuk unit berfungsi, nol manual servis/skematik model ini terindeks. Nol full-flash gratis terdokumentasi untuk unit brick di luar syarat garansi; kelayakan garansi adalah fakta unit nol data. L tetap 0,0013 di definisi sekarang; memasukkan servis adalah redefinisi panel, bukan temuan dokumen. | 0,00pp |
| §1.8 Di luar cakupan sah (hardware/keadaan) | — | Tetap di luar cakupan, bukan sisa offline: fault injection/glitch, rowhammer/cold boot, side-channel timing, USB-PD/charger-IC, firmware TEE/SCP/SSPM/modem/GPU/audio/NFC. Tertutup oleh aturan tanpa-HP/hardware atau oleh keadaan unit; tidak dikerjakan dan tidak diklaim sebagai pekerjaan tertunda. | — |

Tidak ada sudut §1.1–1.7 yang tersisa belum
dikerjakan. Tiga pekerjaan kebersihan ledger yang
brutal83 §4 sebut masih bernilai (denominator korpus
g, sumber kernel/DTS, penyebut closure) semuanya
selesai di brutal84/85/86, ditambah dua sudut
pembuktian/penyempitan (§1.4/1.5) di brutal87/88 dan
kanal servis (§1.7) di brutal86. Hasil gabungannya
mengkonfirmasi, bukan melemahkan, vonis struktural
brutal83 §4: plafon aljabar paling longgar yang
teridentifikasi tetap 5.2048781706700%, dan tidak satu
pun sudut offline menyentuh pengali yang mengikat.

Gap proses brutal83 §2 **tidak** tertutup oleh
brutal84–88 dan tetap dinyatakan apa adanya: putaran
50 hanya platform (investigator gagal file kebijakan),
putaran 60 tanpa laporan, panel hilang di
53–59/64/67–70/72–88 (termasuk sintesis ini — penulis
tunggal tanpa debat panel), raw panel79 yatim tanpa
laporan panel, platform menipis sesudah 66, work-dir
tidak merata. Itu gap bukti proses, bukan sudut
mekanisme; menutupnya retroaktif tidak mengubah massa
dan tidak dilakukan.

## 2. Yang tersisa: hanya fakta lapangan/donor

Sesudah penutupan §1, daftar sisa yang menentukan
massa tidak lagi memuat satu pun item yang bisa
dikerjakan dari meja:

- **Keadaan unit brick** — build/era signer preloader
  unit (satu bit g yang korpus brutal84 tidak bisa
  putuskan), slot, isi misc/GPT/seccfg/RPMB, efuse,
  keadaan WP/counter, kelayakan garansi (brutal86).
  Semua nol data; semuanya fakta unit.
- **Tiga fakta sesi berbayar yang sudah terjadi** —
  capture ada/tidak+utuh, error persis, keadaan unit
  sesudahnya (brutal83 §3.1). Nol data di ledger;
  fakta lapangan yang sudah ada di suatu tempat,
  bukan yang perlu dibuat.
- **Dinamika silikon donor** — reaksi QMU/fabric
  terhadap wilayah gap (kelas p(QMU)/S_b), penutup
  formal E8 (isi chunk kode berubah/tidak), transaksi
  maintenance-miss E11, massa dan isi residu E18,
  E2/E14 yang mentok donor secara definisi
  (brutal80/83/85). Donor membuktikan mekanisme/kelas,
  bukan massa unit target (brutal82).
- **Satu sampel isi preloader pasca-19-Feb-2025**
  (brutal84 §4) — memutus P(rotasi|era) biner untuk
  build itu; aksesnya saat ini premium/password/toko/
  placeholder semua, jadi fakta akses/lapangan, bukan
  listing offline.
- **Distribusi w_i Q_DA dan residu S_b numerik** —
  tidak ada diskriminator offline untuk keduanya
  (brutal83 §3); mentok donor/lapangan secara definisi.

Putaran offline berikutnya yang mengulang lapis yang
sama akan menghasilkan Δ0 yang sama — pola itu kini
terbukti bukan delapan ronde (brutal72–81) tapi
tiga belas ronde beruntun sampai brutal88, dengan
daftar sudut brutal83 sendiri habis. Kerja offline
yang masih sah nilainya tinggal pemeliharaan ledger
(staging repo, manifest, sanitasi) — kejujuran arsip,
bukan kedekatan ke target, dan tidak boleh diklaim
sebaliknya.

## 3. Diskriminator termurah yang tersisa

Urut biaya, bukan nilai massa. Menyebutnya bukan izin
menjalankannya; tahap lapangan/donor tetap keputusan
eksplisit terpisah. Tidak ada prosedur host di sini.

1. **Tiga fakta sesi berbayar yang sudah terjadi**
   (capture ada/tidak+utuh, error persis, keadaan unit
   sesudahnya) — biaya nol, tanpa perangkat baru,
   tanpa sesi baru. Tetap diskriminator termurah dan
   paling menggerakkan sesudah brutal84–88: meruntuhkan
   R biner sekaligus menggerakkan g/B/0,90 bersama
   (korelasi terkuat tersembunyi), dan menjadi gerbang
   dokumen seluruh paket donor. Selama tiga fakta ini
   belum terbaca, diskriminator di bawahnya tertahan
   atau tak terdefinisi pemiliknya. Tidak ada kerja
   offline yang bisa menggantikannya — brutal84–88
   membuktikan itu dengan menghabiskan alternatifnya.
2. **Satu sampel isi preloader pasca-19-Feb-2025**
   dari daftar korpus brutal84 — memutus satu bit
   rotasi signer untuk build tersebut. Biayanya akses
   (premium/password/toko), bukan komputasi; listing
   tambahan tanpa isi bernilai nol.
3. **Satu boot LK read-only bila tercapai** —
   diskriminator biner gerbang L; fakta lapangan unit,
   bukan offline.
4. **Ambang donor tunggal kelas QMU** sesudah gerbang
   dokumen di atas bersih (tangga brutal82) —
   memutuskan kelas reaksi donor itu; bukan massa,
   bukan keadaan unit target.

Tidak ada diskriminator offline tersisa untuk E2, E14,
massa E18, S_b numerik, atau w_i Q_DA.

## 4. Angka berdiri (tidak bergerak)

- **U kontinuitas 0.6176377227799%** — titik
  placeholder warisan panel71, Δ0 di brutal83–89.
  Bukan posterior.
- **Plafon sensitivitas S_b 5.2048781706700%** pada
  S_b=1 (brutal71 opsi 3) — plafon aljabar kondisional,
  bukan klaim Δ. Laporan utama tetap sensitivitas
  kondisional U(S_b).
- **Jarak ke 60%:** 59.3823622772201pp di titik
  kontinuitas; 54.79512182933pp di plafon S_b=1.
  Bahkan plafon paling longgar yang teridentifikasi
  berhenti 54,8pp dari target; satu faktor sempurna
  mana pun berhenti jauh di bawah 60% (brutal71/83).
- **Target kemungkinan free unbrick ≥60%: BELUM
  tercapai**, dan tidak ada jalan offline tersisa
  yang bisa mencapainya. Mencapainya menuntut fakta
  lapangan/donor §2 yang mengubah pengali yang
  mengikat, bukan putaran bedah berikutnya.

## 5. Pengecualian eksplisit (99%)

(a) Sintesis ini bertumpu pada laporan brutal83–88
yang dibaca asli run ini; isi penuh brutal18–82 tidak
dibaca ulang — vonis mekanisme diwarisi dari ledger
dengan pengecualian tiap putarannya (premis transkripsi
brutal87 P1–P6, model-vs-binary brutal88, cakupan
kueri brutal84–86). (b) "Sudut tertutup" berarti
dikerjakan sampai batas bahan publik/offline yang
dinyatakan tiap laporan, bukan terbukti mustahil
selamanya: material privat/berbayar/login, sampel isi
pasca-era, dan dokumen internal di luar cakupan dan
tidak disentuh; nol temuan publik bukan nol mutlak.
(c) Sisa cakupan yang dinyatakan laporan asal tetap
sisa: 49 kasus seccfg bak-hash-salah, parser GPT
LK/DA2, halaman Responses A55/A76, persen closure
recovery, syarat garansi wilayah unit. (d) Gap
proses brutal83 §2 (50/60/panel/platform/work-dir)
tetap terbuka sebagai gap bukti proses. (e) Keadaan
unit/sesi tetap nol data; semua titik U placeholder
judgment kecuali yang ledger labeli terindeks publik.
(f) Build acuan bisa beda dari build unit (faktor
0,90). (g) Nol uji perangkat; diskriminator §3 adalah
interpretasi keadaan untuk keputusan terpisah, bukan
prosedur dan bukan izin — jangan unit brick/HP
satu-satunya, tanpa PoC.

**Vonis akhir brutal89: semua sudut offline brutal83
§1.1–1.7 tertutup/dikerjakan — korpus denominator g
(brutal84, kelas bukti g tidak berubah), DTS/TRM
E8/E11/E18 (brutal85, default DEVAPC terbukti tak
terpublikasi, sync/async IMP-DEF), dokumen servis +
penyebut closure (brutal86, L tetap, LK 15,96% paling
bersih), sertifikat formal dispatcher/registry
(brutal87, bersyarat premis transkripsi), fuzz
diferensial parser antar-generasi dan
antar-implementasi (brutal87/88, persis divergensi
ledger, GPT storage-trusted) — dan §1.8 tetap di luar
cakupan sah. ΔU eksak 0,00pp di setiap putaran; U
kontinuitas tetap 0.6176377227799%, plafon sensitivitas
S_b tetap 5.2048781706700%, jarak ke 60% adalah
59.3823622772201pp di titik kontinuitas dan
54.79512182933pp di plafon. Riset offline mentok
penuh: yang tersisa menentukan massa hanya fakta
lapangan (keadaan unit, tiga fakta sesi berbayar,
kelayakan garansi, satu sampel isi pasca-era) dan
fakta donor (reaksi QMU/S_b, penutup E8/E11, massa
E18/E2/E14, w_i) — tidak satu pun bisa dikerjakan
dari meja. Diskriminator termurah tetap tiga fakta
sesi berbayar yang sudah terjadi, biaya nol,
meruntuhkan R dan menggerakkan g/B/0,90 bersama,
gerbang dokumen paket donor. Free unbrick BELUM
tercapai, target ≥60% belum tercapai. Keyakinan
tinggi pada peta penutupan dan aritmetika (dibaca dan
dihitung run ini); keyakinan vonis mekanisme =
keyakinan laporan brutal83–88 dengan pengecualiannya.**
