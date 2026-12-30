# Brutal80 — Sintesis sisa event 0,85 sesudah brutal72–79 — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
langkah eksekusi/flash/kirim/beli/login. Bahan dibaca
asli: brutal72 (daftar E1–E18, konvensi lolos/K1),
brutal73 (DEVAPC/abort), brutal74 (carveout DRAM),
brutal75 (EMI MPU), brutal76 (slave gap; berkas
platform senama tidak relevan), brutal77 (penghuni
SRAM), brutal78 (TTBR/TLB), brutal79 (koherensi/
stream). Ini sintesis audit, bukan panel: tidak ada
titik digeser. Diskriminator donor di bawah adalah
interpretasi keadaan teramati, bukan prosedur.

## Vonis

**Ya, 0,85 kini residu yang terdefinisi dan daftarnya
kecil — tujuh kelas terbuka: E2, E3, E4, E8, E11,
E14, E18. Tidak, itu tidak berarti massa kegagalannya
terbukti kecil, dan nilainya tetap tak teridentifikasi.**
Brutal73–79 menutup sebagai event mandiri: E1
(carveout mati tahap DA), E5 bentuk langsung (slave
periferal di luar jendela koheren), E6a/E6b (IRQ
DEVAPC tertahan mask; abort sinkron nol pemulihan
DA1, pemicunya milik event lain), E7 (penghuni SRAM
pasif), E9 (fetch basi rezim B, kondisional), dan
E12/E13/E15 sebagai massa terpisah (anak E14).
E10 tetap pilihan rezim, E16/E17 tertutup sejak
brutal72. Tetapi event yang tertutup tidak pernah
dihargai terpisah di dalam 0,85, jadi penutupannya
menghapus nama dari daftar tanpa mengukur berapa
massa yang ikut pergi. Sisa tujuh kelas — terutama
E14 induk, E3, E4, dan E18 — secara logika masih
bisa memuat hampir seluruh massa gagal 15% itu.
`0,85 = 1 − P(E2∪E3∪E4∪E8∪E11∪E14∪E18 | lolos)`
adalah identitas definisi di bawah konvensi brutal72
§1 (lolos epistemik, p(QMU) sempit, p(sesi) berhenti
di boot_to diterima, kontrol bersih = K1), bukan
persamaan yang menentukan nilainya: probabilitas
per event, dependensinya (E4↔E8 lewat respons
QMU/DEVAPC; E11↔E18 lewat SEA; E2↔E3 lewat
power/EMI; E3 bisa tampak sebagai E4), dan massa
E18 tidak punya denominator offline.

**Arah bias: komponen bernama cenderung membuat
0,85 terlalu rendah; bias neto tidak teridentifikasi.**
Tiga lapis searah: (i) kredit penutupan pasca-panel24
sudah dibayar di p(sesi)/p(QMU) sementara penalti
0,85 tidak pernah diturunkan ulang (brutal72 §4.2);
(ii) brutal73–79 berulang menghapus alasan menurunkan
0,85 (E1/E5/E6a/E7/E9/E12/E13/E15) tanpa menaikkan
titiknya; (iii) beberapa sisa kini formal/kecil
(E8, E11). Lapis berlawanan: lubang traversal
E1/E3 di bacaan temporal "lolos" tidak pernah
dihargai di mana pun sebelum konvensi brutal72
memindahkannya ke 0,85 (brutal72 §4.3), dan E14/E18
tidak berdenominator. Jadi tanda bias hanya sah
untuk komponen bernama — 0,85 konservatif/rendah
terhadap daftarnya — bukan koreksi angka dan bukan
vonis bias neto.

**ΔU audit ini eksak 0,00pp. U kontinuitas tetap
0,6176377227799%, B tetap 0,14025.** Sensitivitas
bukan ΔU: 0,85 = 1 sekalipun hanya U =
0,6902270221751% (+0,0725892993952pp, brutal72 §5),
dan 0,85 bergerak di plateau floor
[0,8443093549, 0,8780817291) tanpa mengubah U.
Sensitivitas garpu-b `U(S_b) = 0,16395460156% +
5,04092356911·S_b` pp berplafon **5,2048781706700%
pada S_b = 1** (+4,5872404478901pp terhadap titik
kontinuitas, berjarak 54,79512182933pp dari 60%;
S_b < 1 struktural, plafon aljabar bukan posterior).
Sintesis ini tidak menyentuh vonis ≥60%.

## 1. Per event sisa

| # | Mekanisme + bukti | Diskriminator donor termurah (interpretasi) | Tutup offline lagi / mentok donor |
|---|---|---|---|
| E2 EMI unit | Desain decode DRAM tertutup bersyarat RAM ≥4 GiB, carveout mati tahap DA, region EMI MPU dinolkan pra-handshake (brutal72 E2; brutal74; brutal75). Sisa murni keadaan unit: EMI/DRAM rusak, partial-self-refresh, instabilitas marginal di bawah beban stream panjang. Catatan penyempit: kegagalan EMI kasar sudah terkondisi keluar oleh "lolos" — sesi DA tidak terbangun bila platform_init/dram_init gagal — jadi E2 sisa hanya degradasi yang lolos inisialisasi lalu gagal selama traversal | Sesi normal donor/unit stabil atau tidak, dan tahap chunk saat instabilitas muncul; donor segenerasi hanya membatasi kelas, tidak membuktikan keadaan unit target | **Mentok donor/unit.** Offline hanya bisa menyempitkan lagi lewat audit jalur gagal dram_init (sudah sebagian terkondisi keluar); keadaan silikon unit tidak ada di binary |
| E3 disconnect/power | Transport tanpa timeout/retry/resync: disconnect = poll selamanya, retry host = desync; WDT mati sesudah platform_init, jadi nol penyelamat dan nol pembunuh dari WDT; stream ±3 GiB jendela paparan terpanjang (brutal72 E3; brutal74 §4 tidak berubah). Paparan bersifat lingkungan (kabel/host/power/PMIC), bukan sifat kode | Enumerasi USB hilang vs QISAR diam dengan enumerasi utuh, plus tahap chunk saat putus — membedakan E3 dari E4 (queue stop ber-bit error) dan E14 (derail tahap akhir) | **Mentok donor untuk massa; mekanisme bisa disempitkan offline** (audit timer PMIC/suspend/jalur disconnect-flag di binary), tapi laju paparan lingkungan tidak teridentifikasi dari kode |
| E4 queue-stop non-gap | Handler menelan bit error 25–28 tanpa resume; resume sesudah error hanya ZLP recv kecil, di recv besar hanya sesudah done (brutal72 E4). Pemicu EMI-MPU-carveout tertutup (brutal75); sisa pemicu LEN/CS/ZLP/EP di chunk DRAM/SRAM/kode — mekanisme sama dengan p(QMU), pemilik beda menurut wilayah chunk. Sebagian pemicu bersifat kebenaran framing host, bukan keberuntungan silikon, tapi reaksi QMU MT6833 terhadapnya tidak terukur | QISAR bit25/26 + field RQEIR (LEN/CS vs ZLP) + indeks wilayah chunk saat berhenti (brutal72 E4): berhenti ber-bit error di wilayah non-gap = E4; berhenti tanpa bit error menunjuk E3/E14 | **Mentok donor untuk kejadian; taksonomi pemicu bisa disempitkan offline** (handler/varian DA lain), reaksi silikon QMU tidak bisa diputuskan dari binary |
| E8 tulis kode SRAM ditolak (formal) | QMU terbukti empiris menulis deskriptor BSS `0x2736B4` di jendela cache-share `0x200000+0x80000` yang sama dengan kode, di bawah DEVAPC-default tahap DA (init DEVAPC pasca-handshake tidak tercapai, DA1 nol sentuh; brutal73–74, brutal76 §5). Penolakan tulis bulk chunk 49964 menuntut firewall subregion warisan reset/BootROM yang tidak diprogram rantai boot terbedah — mungkin formal, nol bukti binary ke arah itu | Chunk kode done tapi isi wilayah kode tidak berubah (discard/ditolak) vs berubah — done+actual saja tidak cukup, karena discard bisa tampak selesai | **Mentok donor.** Nilai default DEVAPC/subregion SRAMROM tidak tertulis di binary yang ada; pencarian varian lain hanya menyempitkan inferensi, bukan menutup |
| E11 cache-clean/SEA | `DCCIMVAC` per chunk mendahului DMA; translasi identitas 0–4 GiB RW+exec menutup fault translasi, blok kode Device-nGnRnE (brutal72 E11; brutal78). Sisa: external abort pada maintenance ke VA gap/ROM/device, yang bila asinkron (SEA) tidak termask — crt0 hanya mask I+F (`0xC0`), bit A terbuka warisan — dan DA1 nol handler/syndrome, jadi sesi mati tanpa pemulihan (brutal73 E6c≡E11). Maintenance atas DRAM adalah operasi normal tiap chunk; yang novel hanya VA hasil wrap | Abort/derail tepat di batas chunk sebelum DMA mulai vs sesudah DMA berjalan, di chunk VA novel pertama; catatan: sifat asinkron SEA mengaburkan batas waktu, jadi diskriminator tahap saja lemah tanpa syndrome/reset-reason | **Sebagian bisa disempitkan offline, penutup mentok donor.** Audit spesifikasi Arm (C=0 rezim B, atribut Device, perilaku maintenance tanpa dirty line) bisa mengecilkan ruang mekanisme; routing SEA silikon MT6833 tetap tak terukur offline |
| E14 induk: kontrol tercapai, stream lanjut | Event induk kegagalan-diversi: di rezim B diversi harus menghentikan rantai setup/start sebelum DMA chunk 49968 menimpa closure recv — bukan 49972 (brutal79). State pada fetch kontrol pertama (setup 49965) koheren menurut konstruksi urutan; E12 (49968 literal/pool), E13 (49971 stack/BSS), E15 (49972 TTBR/flag) adalah nama kerusakan anaknya, bukan massa tambahan (brutal78–79). Stream tidak lanjut sendiri: tiap chunk mensyaratkan loop kembali, program deskriptor, start QMU | Tahap chunk saat derail: sesudah 49965–67 dengan stack/flag utuh = diversi gagal di jendela koheren; derail kepala loop sesudah 49968 = batas rezim B terlewati; derail poll/actual 49972 dengan loop lama utuh = rezim A, bukan B (brutal79 §4) | **Mentok donor dalam ruang lingkup audit ini.** Urutan chunk/state offline sudah habis di brutal72–79; yang tersisa adalah dinamika eksekusi diversi itu sendiri — persis event yang sedang dihargai 0,85 — dan tanpa PoC tidak ada bahan offline baru yang memutuskannya |
| E18 tak terenumerasi | Residu definisi, kini berbutir lebih sempit: aliasing fabric gap (sisa E5), nilai default DEVAPC + peta master/slave + routing IRQ monitor (sisa E8/E6), isi vektor/handler BootROM, konsumen eksternal tak bernama wilayah log SRAM (sisa E7), always-on MCU tanpa jejak binary, L2/prefetch/core-lain nonstandar (sisa E9/E15), tulisan basis-terhitung formal, semantik bit EMI tak bernama. Butir yang sudah jadi event bernama (E8 subregion, E11 SEA) tidak boleh dihargai kedua kali di E18 | Tidak ada diskriminator khusus; termurah adalah klasifikasi residu dari pengamatan donor yang sama — anomali yang tidak cocok tanda tangan E2/E3/E4/E8/E11/E14. Tanpa pengamatan itu E18 tidak teramati sama sekali | **Mentok donor secara definisi.** Butir per butir bisa dikupas offline (datasheet/sumber kernel/varian binary), tapi residu sesudah pengupasan selalu tersisa; exhaustiveness tidak bisa dibuktikan dari dalam daftar |

## 2. Yang berubah dan tidak berubah sejak brutal72

- Daftar menyusut 13 kelas terbuka/kondisional
  (E1–E9, E11–E15, E18) menjadi 7 (E2, E3, E4, E8,
  E11, E14, E18), dan tiga di antaranya kini
  formal/kecil (E8, E11, sebagian E18). E14 naik
  kelas menjadi induk tunggal dengan batas rezim B
  digeser 49972 → sebelum DMA 49968.
- Koreksi antar-laporan sudah terlipat: timing
  DEVAPC brutal73 dikoreksi brutal74 (init
  pasca-handshake, keadaan tahap DA = default);
  pemicu SLVERR EMI MPU brutal74 ditutup brutal75;
  diskriminator berhenti-di-batas-carveout kini
  menunjuk DEVAPC-default/E18, bukan EMI MPU.
- Tidak berubah: partisi konvensi brutal72 §1,
  plateau floor, B, U, dan status 0,85 sebagai
  placeholder berdaftar event bernilai tak
  teridentifikasi — kelas yang sama dengan S_b
  dan Q_DA. Penutupan event menghapus alasan
  menurunkan 0,85; tidak satu pun memberi
  denominator untuk menaikkannya.

## 3. Pengecualian eksplisit

- "Daftar kecil" adalah pernyataan hitungan kelas,
  bukan massa: tanpa harga per event, tujuh kelas
  sisa bisa memuat massa gagal berapa pun di bawah
  15% itu, termasuk hampir semuanya (E14+E18).
- Arah bias hanya ditandatangani untuk komponen
  bernama; bias neto 0,85 tidak teridentifikasi
  karena lubang traversal historis dan E14/E18
  tanpa denominator.
- Semua offset/chunk milik build acuan laporan
  brutal72–79; build unit bisa beda (faktor 0,90).
- Nol uji perangkat; diskriminator donor adalah
  interpretasi keadaan untuk panel/user, bukan
  prosedur, dan jangan unit brick/HP satu-satunya.

**Vonis akhir brutal80: sesudah brutal72–79, 0,85
adalah residu terdefinisi berdaftar kecil — E2
keadaan EMI unit, E3 disconnect/power stream
panjang, E4 queue-stop non-gap, E8 penolakan tulis
kode SRAM formal, E11 cache-clean/SEA, E14 induk
kegagalan-diversi sebelum DMA 49968 (anaknya
E12/E13/E15), E18 tak terenumerasi yang menyempit —
di bawah konvensi lolos-epistemik/K1 brutal72.
Nilainya tetap tak teridentifikasi: massa per
event tidak pernah dihargai, dependensi antar-event
nyata, E18 terbuka secara definisi, dan penutupan
E1/E5/E6a/E7/E9/E12/E13/E15 menghapus nama tanpa
mengukur massa. Komponen bernama berbias membuat
0,85 terlalu rendah (kredit penutupan dobel-bayar
pasca-panel24 + penutupan brutal73–79), bias neto
tidak teridentifikasi. E11/E4/E3 mekanismenya masih
bisa disempitkan offline sebagian; E2/E8/E14/E18
dan massa semua event mentok donor. ΔU eksak
0,00pp, U kontinuitas 0,6176377227799%, B 0,14025;
sensitivitas 0,85=1 hanya 0,6902270221751% dan
plafon S_b=1 adalah 5,2048781706700%, keduanya
jauh dari 60%. Keyakinan tinggi pada daftar/
partisi (teks brutal72–79 dikutip); keyakinan
rendah pada tanda bias neto — memang dinyatakan
tak teridentifikasi.**
