# Brutal93 sudut F — Mekanisme tanpa BROM/SLA/storage: hasil akhir selain flash — 31 Des 2026

Offline, tanpa PoC/prosedur host/flash/sentuh perangkat.
Dibaca run ini: brutal89 (sintesis mentok), brutal90
(platform+panel), brutal91 (gabungan TXWIN/EP0 +
storage-boot §2.7), brutal92 (gabungan + lateral), dan
ledger asal yang dirujuknya: brutal70/71 (definisi L),
brutal10 (recovery/snapshot/wipe), brutal28 (state
recovery/sideload), brutal5/6/25 (mode LK/BCB/RTC),
brutal7/9/12 (mode string, gadget), brutal16/24
(OTG host), brutal18 (BCB/bootctrl), brutal92-lateral
(adbd/avtab/LK parser). Pertanyaan sudut ini bukan
"primitif tulis baru" melainkan: **hasil akhir apa
selain flash yang bisa membuat unit boot lagi, dan
kelas keadaan unit apa yang disyaratkannya?**

## Vonis

**ΔU eksak 0,00pp. U kontinuitas tetap
0,6176377227799%, plafon S_b=1 5,2048781706700%,
jarak ke 60% 59,382pp/54,795pp. Target ≥60% belum
tercapai.** Tidak ada mekanisme tanpa-storage baru
yang terjangkau dari preloader 0x2000 saja. Yang
ditemukan sudut ini adalah **cacat partisi ledger**,
bukan massa: L (0,13%) hanya menghargai
slot-set_active + ota-publik + unlock (brutal70/71),
sedangkan sekurang-kurangnya lima kelas hasil-akhir
sah lain **sudah terpetakan mekanismenya di ledger
lama tapi tidak pernah diberi massa** karena definisi
L panel32+ mengecualikan "ekor recovery" dan tidak
pernah mempartisi menurut lokasi kerusakan:

1. **Fallback slot otomatis preloader** (retry habis,
   tanpa LK) — beda mekanisme dari set_active LK.
2. **State-nyangkut saja** (BCB/RTC boot-mode) —
   reboot-system/continue menyembuhkan tanpa tulis
   image.
3. **Wipe userdata / rescue-wipe** — brick kelas
   userdata/metadata saja.
4. **Snapshot-cancel/merge fastbootd** — OTA VAB
   menggantung.
5. **OTA yang sudah ter-stage di unit** (BCB
   `--update_package` / slot nonaktif sudah ter-apply
   menunggu merge) — L_ota=0 hanya menghargai
   ketersediaan paket full OTA publik (0/10), bukan
   peristiwa paket sudah ada di unit sebelum brick.
6. **Mode diagnostik factory/FACTORYM/ADVEMETA** —
   userspace-nya belum diaudit sama sekali
   (brutal12 baris 7), tidak dihargai.

Keenamnya **bertahan bersyarat**: mekanismenya nyata
menurut kode acuan, syaratnya keadaan unit yang nol
data, dan gerbang hulunya (LK/kernel/recovery
tercapai, atau successful=0 untuk no.1) adalah gerbang
yang sama yang sudah membuat L kecil. Memberi massa
tanpa denominator keadaan = mengarang; menghargainya
di atas L tanpa partisi = dobel-hitung gerbang yang
sama. Untuk unit kasus acuan ledger (kerusakan
scatter ke rantai boot + full-flash sesudahnya),
syarat keenamnya justru bertabrakan dengan riwayat:
successful kedua slot hampir pasti 1, kerusakan di
rantai pra-LK, bukan userdata/snapshot/staged-OTA.
Jadi sudut ini tidak menolong unit itu; ia menutup
peta kelas hasil-akhir untuk unit brick anonim
berikutnya dan memperbaiki definisi L.

## 1. Kerangka: siapa yang harus jalan duluan

Setiap hasil akhir selain flash mensyaratkan salah
satu eksekutor hidup. Preloader 0x2000 yang
terenumerasi hanya membuktikan preloader hidup;
ia tidak membuktikan LK mati (jendela handshake
2,5 dtk/8 dtk memang fase normal tiap boot,
brutal4/91) dan tidak membuktikan LK hidup
(OBTSAF ≠ LK, brutal6/9).

| Gerbang eksekutor | Hasil akhir yang terbuka | Di L? |
|---|---|---|
| G0 preloader saja | retry-decrement/fallback slot otomatis, GPT sekunder, tahan sesi | **tidak** |
| G1 LK tercapai | set_active, unlock, continue, reboot-recovery/bootloader, dump (diagnosis) | set_active+unlock saja |
| G2 kernel+recovery/fastbootd | sideload/SD full OTA, wipe, snapshot-cancel, rescue, menu reboot | ota saja (=0 publik) |
| G3 kernel mode khusus | KPOC/LPOC cas, factory/meta userspace | tidak |
| G4 Android hidup | adb sah, safe mode, RescueParty, jaringan | di luar definisi brick |
| G5 state ter-stage | BCB update_package, merge tertunda, alarm/RTC boot | tidak |

Kunci partisi yang benar adalah **lokasi kerusakan**,
bukan nama fitur: (a) rantai pra-LK slot aktif,
(b) slot sebelah sehat tapi tidak terpilih,
(c) state boot nyangkut, (d) userdata/metadata,
(e) snapshot/merge, (f) framework/app, (g) daya.
Kelas (a) membunuh semua G1–G5; kelas lain membuka
tepat satu-dua hasil akhir. L sekarang mencampur
(b) lewat set_active dan mengabaikan (c)–(g).

## 2. Per ide: syarat, cakupan ledger, bukti, vonis

Bukti full-software = tanda teramati yang membedakan
kelasnya tanpa tulis storage: transisi enumerasi
USB, getvar, layar menu/log, status snapshot.
Menyebut tanda bukan izin menjalankannya; tahap
lapangan tetap keputusan terpisah (brutal89 §3).

### 2.1 Boot dari media lain (SD/USB/jaringan) — GUGUR

- Syarat yang dibutuhkan: loader pra-LK yang membaca
  SD/USB-host/jaringan. Tidak ada: preloader memuat
  sspm/lk/mcupm dari UFS slot terpilih saja; LK
  `disable mmc0 when ufs boot`, kode eMMC/MSDC adalah
  varian board lain (brutal4-permukaan §2). Nol string
  boot-SD/TFTP/PXE di PL/LK/DA. Boot-LU UFS
  (bBootLunEn) hanya bisa diganti DA pasca-auth —
  itu storage/SLA, di luar sudut ini dan sudah mati.
- SD hanya muncul di G2 sebagai picker paket full
  OTA recovery (§2.5), bukan media boot. USB-host
  hanya di kernel recovery (§2.8). Jaringan hanya
  di G4 (§2.10).
- Bukti: tidak ada tanda yang bisa dicari; ketiadaan
  loader adalah vonis kode acuan. Keyakinan tinggi.

### 2.2 Slot sebelah — dua mekanisme, satu sudah di L, satu belum

**(a) set_active lewat LK fastboot — SUDAH DI L.**
L_slot 0,10% = 0,02×0,10×0,50 (brutal70 §3).
Mekanisme kondisional LK terbukti kode; yang rendah
prior rantai slot aktif utuh. Menghargai lagi =
dobel. Bukti sah: enumerasi fastboot LK +
`getvar product=p661n_h334`, `current-slot`,
`slot-successful/slot-retry-count` (brutal6/9).
Catatan batas: partisi bersama (userdata/metadata/
super logis, vbmeta) tidak ikut berganti slot;
slot sebelah "sehat" tidak bisa dibuktikan utuh dari
dump (misc/GPT/suffix nonaktif di luar allowlist,
brutal70 gerbang 3).

**(b) Fallback otomatis retry preloader —
BERTAHAN BERSYARAT, belum dihargai.**
- Syarat keadaan: slot aktif `successful=0`,
  `retry>0`, slot sebelah sehat dan prioritasnya
  hidup sesudah slot aktif ditandai unbootable.
  Decrement terjadi di platform_init preloader
  sebelum handshake, jadi power-cycle preloader
  saja menghabiskan retry tanpa LK pernah jalan
  (brutal5-preloader-reset, brutal7 §5, brutal18
  §4, brutal91 §2.7). Gagal muat LK tidak fallback
  di boot yang sama; hanya antar power-cycle.
- Kenapa belum tercakup: dekomposisi L_slot
  mensyaratkan P(LK tercapai)=0,02 sebagai faktor
  pertama; jalur ini justru bekerja bila LK slot
  aktif mati. Ini satu-satunya hasil akhir di sudut
  ini yang tidak butuh eksekutor di atas preloader.
- Syaratnya sempit dan bisa gugur oleh riwayat:
  successful=0 berarti slot aktif belum pernah
  boot sukses sejak di-set aktif (baru sesudah OTA/
  flash slot, atau misc hasil sintesis default).
  Unit sehat acuan misc `0x9e/0x9f` successful=1
  kedua slot — untuk keadaan itu jalur ini mati
  (brutal91 §2.7). Unit yang lama dipakai lalu
  brick oleh flash hampir pasti successful=1.
- Bukti full-software: perubahan perilaku antar
  power-cycle tanpa intervensi host (logo/boot
  slot sebelah, atau enumerasi berubah kelas),
  dibatasi maks retry 7; sesudahnya diam = syarat
  gugur atau slot sebelah ikut rusak — dua-duanya
  tidak bisa dibedakan dari luar. Boot berulang
  tanpa mencatat pola dilarang rancangan ledger
  karena menghabiskan retry tanpa data
  (brutal12 baris 26); ini diskriminator lapangan
  berbiaya retry, bukan prosedur bebas ulang.

### 2.3 State nyangkut saja (BCB/RTC) — BERTAHAN BERSYARAT, belum dihargai

- Syarat: rantai boot + sistem utuh, yang rusak
  hanya state pemilihan mode: BCB misc
  `boot-recovery`/`boot-fastboot`, RTC bit13
  (fastboot) / bit4 (recovery), stage/argumen
  recovery tertinggal. LK membaca ketiganya di
  keputusan boot `0x37a0` (brutal25 §4); host locked
  bisa menulis RTC/BCB lewat reboot-bootloader/
  reboot-recovery/reboot-fastboot, dan `continue`
  boot linux in-place tanpa reset (brutal5
  Temuan 2). Menu recovery "Reboot system now"
  adalah padanan G2-nya (brutal28 §1.2).
- Kenapa belum tercakup: L menghargai ganti slot
  dan unlock, bukan "sistem sebenarnya sehat,
  mode-nya saja yang nyangkut". Kelas ini disjoint
  dari L_slot menurut lokasi kerusakan (c vs b),
  tapi berbagi gerbang G1/G2 — massa tidak bisa
  ditambah tanpa partisi.
- Bukti: LK/recovery tercapai berulang dengan
  getvar/menu normal + boot normal sesudah satu
  reboot biasa. Anti-crack reason
  `trigger_anti_crack_exception` mengunci menu ke
  reboot/power-off saja dan tidak ada jalan keluar
  menu/socket/USB (brutal28 §1.3) — subkelas itu
  gugur, jangan dicampur.

### 2.4 Recovery sideload / SD / rescue — SUDAH DI L (=0), ekornya belum

- Full OTA resmi bertanda tangan releasekey,
  pre-device cocok, timestamp/SPL tidak turun:
  satu-satunya paket yang diterima sideload/SD/
  rescue; incremental ditolak karena snapshot tidak
  bisa dibuat di recovery (brutal10 §2, brutal28
  §3). L_ota=0 berdenominator publik terindeks
  10/10 incremental, nol full (brutal70/71, brutal90
  §6: OTA P661N tetap V660 incremental). Itu nol
  ketersediaan publik, bukan nol mekanisme.
- Syarat keadaan: G2 tercapai (AVB slot aktif lolos
  sampai recovery userspace), tidak loan/PayJoy/
  securitycom (memblokir SD/ADB update + wipe,
  brutal14/28), paket full memuat partisi yang
  rusak. Menu tidak punya "Apply update from ADB";
  sideload lewat rescue/minadbd, transport tanpa
  auth tapi dispatcher allowlist 5 service, FUSE
  read-only, signature tetap gerbang (brutal28).
- Ekor yang belum dihargai bukan sideload-nya
  melainkan §2.5–2.7 di bawah, yang berbagi G2.

### 2.5 OTA sudah terunduh/ter-stage di unit — BERTAHAN BERSYARAT, belum dihargai

Tiga subkeadaan berbeda, jangan disatukan:

- **(a) BCB `--update_package=@…` tertinggal:**
  recovery memparse argumen BCB/`/cache/recovery/
  command` termasuk update_package sebelum menu
  (brutal14, brutal18 §2, brutal15 reachability
  `@`). Syarat: paket full OTA sah masih utuh di
  lokasi yang dirujuk map-file, G2 tercapai, loan
  mati. Ini peristiwa "paket sudah ada di unit",
  bukan "paket tersedia publik" — L_ota=0 tidak
  menghargainya. Bukti: recovery langsung masuk
  instalasi/log update tanpa picker, atau log
  recovery menyebut update_package.
- **(b) OTA VAB sudah ter-apply ke slot nonaktif,
  merge tertunda:** state di `/metadata/ota` +
  misc virtual-AB `+0x8000` merge_status/source_slot
  (brutal18 §5). Recovery menyelesaikan merge saat
  boot; fastbootd `snapshot-update cancel|merge`
  adalah satu-satunya tulis sah fastbootd locked,
  tanpa cek locked (brutal10 §6). Syarat cancel:
  snapshot initiated/snapshotted menggantung +
  slot sumber sehat + G2 fastbootd tercapai.
  Syarat merge: booting dari slot baru terverifikasi.
  Bukti sebelum menyentuh apa pun:
  `getvar snapshot-update-status` bukan none;
  balasan `No snapshot merge is in progress`
  menggugurkan subkelas ini seketika.
- **(c) OTA terunduh tapi belum ter-apply di
  Android:** gugur sebagai jalur recovery — paket
  di /data terenkripsi FBE tidak bisa diambil
  picker SD/sideload; yang bisa hanya (a) bila
  uncrypt/BCB sudah men-stage-nya sebelum brick.
  Unduhan saja bukan state yang bisa dieksekusi
  recovery.

### 2.6 Wipe userdata / rescue-wipe — BERTAHAN BERSYARAT, belum dihargai

- Syarat: kerusakan hanya userdata/metadata
  (korupsi FBE, checkpoint gagal, data app sistem),
  rantai boot+recovery utuh, tidak loan, merge
  snapshot bisa diselesaikan (wipe ditolak bila
  status update tidak bisa dicek, brutal10 §6).
  Menu action 5 dan rescue command 8
  (`WipeData(device,false)`, hanya mode rescue
  sejati, brutal28 §3) adalah mekanisme yang sama.
  Harga: seluruh data hilang; FRP sesudahnya adalah
  gerbang akun, bukan boot.
- Kenapa belum tercakup: definisi L panel32+
  mengecualikan ekor recovery secara eksplisit
  (brutal70 §1: "L bukan semua jalur sah, hanya
  slot+ota+unlock"). Mekanisme terpetakan brutal10
  §7–8, massa tidak pernah diberikan.
- Bukti: recovery tercapai + log mount userdata
  gagal/verity userdata, sementara fingerprint/SPL
  fastbootd terbaca normal. Wipe cache gugur
  (tidak ada partisi cache di fstab acuan).
  `oem postwipedata` dan DSU `gsi wipe/disable`
  hanya membersihkan state pasca-wipe/DSU;
  subkelas DSU-menyebabkan-gagal-boot bertahan
  sangat sempit, DSU sebagai media boot mandiri
  gugur (tetap butuh boot/vendor_boot slot aktif).

### 2.7 Mode charging/diagnostik — sebagian bertahan sebagai penolong, bukan unbrick

- **KPOC/LPOC (mode 8/9):** kernel boot mode cas
  bila charger + off-mode-charge/age-flag; baterai
  ≤CLV menurunkan recovery/KPOC ke LPOC 9
  (brutal25 §4). Hasil akhirnya bukan boot sistem
  melainkan **mengisi daya sampai boot normal
  mungkin**: kelas kerusakan (g) daya — baterai
  terlalu rendah/brownout yang menyamar sebagai
  brick, termasuk enumerasi preloader putus-nyambung.
  `ro.vendor.usb.kpoc_adb=0` di acuan: tidak ada
  gadget diagnostik dari KPOC. `oem off-mode-charge`
  locked LK mati bila sec_usbdl aktif (brutal5).
  Bukti: layar/ikon cas KPOC + tegangan naik antar
  sesi; tanpa itu, cas di preloader session-hold
  belum terbukti mengalir (brutal7 §5) — jangan
  klaim mode cas aman.
- **Alarm boot (mode 7) / RTC:** hanya memicu boot
  normal terjadwal; tidak mengubah kelas kerusakan.
  Gugur sebagai mekanisme, bertahan sebagai
  penjelasan boot sendiri yang tampak ajaib.
- **FACTORYM (6) / ADVEMETA (5) / factory key (4):**
  string mode preloader tanpa tran_meta_auth dan
  tanpa gerbang forbidden-efuse untuk FACTORYM
  (brutal7 §5, brutal9-lateral2 §2, brutal12
  baris 7); LK meneruskan mode 1/4/5/6 sebagai
  kelas factory/meta (brutal25 §4). Syarat: LK +
  kernel + factory/meta userspace utuh; kerusakan
  di atas kernel (userdata/framework) yang membuat
  boot normal gagal. **Userspace factory/meta
  belum diaudit** — gadget, AT command, dan
  kemampuan tulisnya tidak diketahui; enumerasi
  META 0x2007 dibuat userspace kernel, bukan PL/LK
  (brutal9-lateral2 §4). Ini lubang audit nyata
  terakhir di peta mode, tapi hasilnya diagnostik,
  bukan bukti unbrick. Bukti: enumerasi kelas
  meta/factory atau layar factory test sesudah
  mode dipilih; diam = rantai LK/kernel ikut rusak.
- **METAMETA (1):** digerbang tran_meta_auth
  12+16 B + forbidden efuse (brutal7 §5). Gugur
  pra-auth; jangan hidupkan. Logo-verify hanya
  dilewati mode 1, jadi pembeda logo-korup gratis
  lewat mode lain juga gugur (brutal7 §9).
- **3keys VolUp+VolDown:** hanya sakelar log
  USB↔UART2, tidak menulis boot_mode, tidak
  membuka permukaan host (brutal13-usb-uart).
  Gugur; nilai lapangan satu: hindari combo itu
  saat cek LK karena mengalihkan mode.
- **usb2jtag:** env locked LK + mux saat boot
  normal/recovery, fuse JTAG belum terbukti terbuka
  (brutal5, brutal7 §9). Bukan full-software murni
  dan bukan hasil akhir boot. Gugur di sudut ini.

### 2.8 USB gadget lain / OTG / SD-OTG — GUGUR sebagai hasil akhir

- Pra-LK hanya CDC ACM preloader 0e8d:2000; LK
  gadget tunggal fastboot; RNDIS/MTP/mass-storage/
  ADB nol string PL/LK/DA (brutal4-permukaan §2,
  brutal9-lateral2 §4). Kernel recovery punya
  function gadget lain `=y` (ACM/NCM/ECM/RNDIS/
  mass-storage/UAC2/UVC/MIDI/HID) tapi tidak ada
  jalur instansiasi dari host; yang terdaftar hanya
  FunctionFS adb/sideload/fastboot (brutal22,
  brutal28 §2). `=y` ≠ terjangkau.
- OTG host recovery: rantai `tran_otg_enable`
  tertutup sampai instruksi — recovery partisi
  memberi atag,boot[2]=2, probe menulis enable=1
  bila DTBO bind + tran,chg_fun ada (brutal24,
  brutal25); konflik gadget-terikat vs role host
  dan probe runtime belum uji perangkat. Parser
  host (HID/UVC/exFAT) adalah primer bersyarat
  tanpa rantai ke tulis partisi/unbrick dan sudah
  dihargai nol (brutal16, brutal70 ekor recovery).
  Sebagai hasil akhir boot: gugur. SD lewat OTG
  sama kelasnya dengan picker SD §2.4, bukan media
  boot baru.
- adbd recovery mati berlapis + avtab penutup
  (brutal92-lateral §2.2–2.3). Tidak dibuka ulang.

### 2.9 Jaringan — GUGUR untuk brick preloader, bertahan hanya sebagai kelas salah-diagnosis

- Tidak ada stack jaringan di preloader/LK/recovery
  yang bisa menerima perintah/paket: nol gadget
  RNDIS/NCM terinstansiasi (§2.8), recovery tanpa
  WiFi. OTA push, Find My Device, MDM, carrier
  semuanya mensyaratkan Android + framework hidup.
- Subkelas yang bertahan adalah **unit sebenarnya
  tidak brick**: layar mati tapi Android hidup
  (adb yang sudah pernah diotorisasi, WiFi-ADB yang
  sudah aktif sebelum kejadian, MTP/RNDIS yang
  sudah dikonfigurasi, safe mode untuk app pihak
  ketiga, RescueParty untuk crash framework,
  remote wipe untuk kelas userdata). Syaratnya
  tanda G4 teramati (enumerasi adb/mtp, bunyi/
  getar notifikasi, jaringan melihat perangkat).
  Selama tanda yang ada hanya 0x2000, kelas ini
  gugur untuk unit itu; RescueParty mati untuk
  brick pra-Android (brutal10 §7).
- SIM/SD dicabut: bukan mekanisme, hanya
  menyingkirkan periferal yang menggantung boot;
  tidak ada parser SIM/SD pra-LK yang bisa
  menyembuhkan rantai boot. Diagnosis, bukan massa.

### 2.10 State yang membuat unit boot sendiri — inventaris tertutup

Yang benar-benar otomatis tanpa host, dari kode
acuan: (i) retry-decrement → fallback slot §2.2b;
(ii) GPT sekunder bila primer korup (LK string
Parsing Primary/Secondary GPT, brutal9-oracle);
(iii) merge snapshot diselesaikan recovery saat
boot §2.5b; (iv) BCB update_package dieksekusi
recovery §2.5a; (v) KPOC cas → ambang tegangan →
boot normal §2.7; (vi) alarm RTC mode 7;
(vii) WDT/reset loop membuka lagi jendela preloader
tiap siklus — bukan kemajuan, hanya pengulangan
(brutal5/17); (viii) checkpoint userdata rollback
adalah perilaku filesystem saat mount, bukan jalur
host dan tidak terpetakan di acuan — disebut
sebagai sisa tidak-tahu, bukan lead. Di luar daftar
ini tidak ada penulis state otomatis lain yang
ditemukan enumerasi mode/BCB/bootctrl brutal18/25:
tidak ada self-heal image, tidak ada unduhan
perbaikan mandiri, tidak ada boot cadangan dari
media lain.

## 3. Dampak ledger

- **ΔU 0,00pp.** Enam kelas bertahan (§2.2b, 2.3,
  2.5a, 2.5b, 2.6, 2.7-factory) tidak punya
  denominator keadaan unit; memberi titik = judgment
  baru tanpa basis, pola yang brutal70/71 sudah
  tandai sebagai cacat L yang ada.
- Perbaikan definisi yang sah tanpa massa baru:
  L ditulis ulang sebagai union bersyarat gerbang
  eksekutor × partisi lokasi kerusakan §1, dengan
  enam kelas di atas berlabel "mekanisme terbukti/
  terpetakan, massa tidak dihargai, syarat keadaan
  nol data" — bukan nol mutlak dan bukan tambahan
  aditif di atas L_slot/L_unlock (gerbang G1/G2 yang
  sama, dobel-hitung brutal70 §2).
- Satu-satunya kelas yang tidak berbagi gerbang LK
  adalah fallback retry §2.2b; diskriminatornya
  riwayat unit (apakah slot aktif pernah boot
  sukses sejak terakhir di-set aktif), fakta
  lapangan biaya nol yang sekelas tiga fakta sesi
  brutal89 §3 — bukan bedah offline berikutnya.
- Untuk unit kasus acuan, syarat kelas bertahan
  bertabrakan riwayat kerusakan rantai boot +
  full-flash; sudut ini tidak mengubah vonis unit
  itu dan tidak boleh dijual sebagai harapan baru.

## 4. Pengecualian eksplisit (99%)

(a) Semua mekanisme dari binary acuan V571/V612;
build unit bisa beda (faktor 0,90 ledger).
(b) Userspace factory/meta, probe OTG runtime,
dinamika retry antar-boot, dan perilaku KPOC cas
belum uji perangkat; vonisnya kelas mekanisme,
bukan vonis unit. (c) Isi misc/BCB/metadata/
snapshot/loan unit nol data — seluruh syarat §2
adalah syarat, bukan fakta. (d) Nol PoC, nol
prosedur; tanda bukti §2 adalah diskriminator
keadaan untuk keputusan lapangan terpisah.

**Vonis akhir brutal93-F: hasil akhir selain flash
terinventaris tertutup menurut gerbang eksekutor.
Bertahan bersyarat tapi belum dihargai ledger:
fallback slot otomatis retry preloader (satu-satunya
tanpa LK, syarat successful=0), state-nyangkut
BCB/RTC, OTA ter-stage di unit (BCB update_package
dan snapshot-merge tertunda), wipe userdata/
rescue-wipe, dan mode factory/FACTORYM/ADVEMETA
yang userspace-nya belum diaudit — semuanya
mekanisme terpetakan, syarat keadaan nol data,
gerbang hulu sama dengan yang membuat L kecil.
Sudah di L dan tidak boleh dihitung dua kali:
set_active, unlock, full-OTA sideload/SD/rescue
(L_ota=0 publik terindeks). Gugur: boot SD/USB/
jaringan, gadget lain pra-Android, OTG sebagai
hasil akhir, adbd recovery, METAMETA pra-auth,
3keys/UART, usb2jtag, wipe cache, DSU sebagai
media boot, jaringan/remote untuk brick preloader.
KPOC bertahan hanya sebagai penolong daya.
ΔU eksak 0,00pp, U tetap 0,6176377227799%, plafon
S_b=1 5,2048781706700%, target ≥60% belum tercapai.
Keyakinan tinggi pada peta kelas dan cacat partisi
L; keyakinan mekanisme = laporan asal dengan
pengecualiannya; nol uji perangkat.**
