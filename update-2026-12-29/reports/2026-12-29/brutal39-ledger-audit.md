# Brutal39 — Audit ulang ledger jalur mati terhadap bahan brutal33–38

30 Des 2026. Offline, anonim tanpa token. Tidak sentuh HP, tidak
flash/kirim/beli/login privat, tanpa PoC/payload/prosedur eksekusi.
Bahan dibaca: `brutal33-bahan-baru.md`, `brutal34-ipc-x6711.md`,
`brutal35-qmu-publik.md`, `brutal36-qmu-handler.md`,
`brutal37-expdb.md`, `brutal37-panel.md`, `brutal38-seccfg.md`
(+ kepala `brutal36-panel.md`/`brutal38-platform.md` untuk Δ),
dan STATUS staging `update-2026-12-29/STATUS.md`
(2.354 baris, ringkas: daftar MATI/MATI BERSYARAT di kepala +
putaran 20–35; staging itu berhenti di brutal35).

**VONIS: nol vonis jalur-mati yang hidup lagi sebagai jalur
unbrick. Tetapi lima premis/label lama gugur dan harus dicoret
dari ledger, satu di antaranya sudah mengubah angka (QMU,
sudah dihargai panel35), sisanya mengubah cara membaca bukti
diagnostik — dan dua di antaranya (seccfg self-heal, expdb)
membalik arah inferensi yang selama ini dipakai diam-diam:
negatif/korup pada oracle LK bukan bukti keadaan awal, karena
parsernya sendiri menghapusnya. STATUS staging konsisten untuk
33–35 (bagian lama tersupersede bagian baru), tetapi belum
memuat 36–38: label bit25-disconnect, kekayaan expdb, dan
state-4/seccfg-pasif di teks pra-36 belum terkoreksi di sana.**

## 1. Tabel audit per premis yang berubah

| # | Vonis/label lama (premisnya) | Bahan 33–38 | Status sesudah audit |
|---|---|---|---|
| 1 | Blob RS4 `fce5968b…` = "kandidat modulus signer-DA, belum uji PSS" (brutal22/23/28; STATUS putaran 23) | 33 §1.1: DA MT6789 X6880 build 20250613, DA1+DA2 lolos PSS persis blob itu, gagal K1/K2 | **Label gugur, arah sama.** `fce5968b…` = signer DA MT6789 Transsion stabil 2024→2025, bukan K2. Oracle tertutup, bukan jalur baru: DA-nya v6/XML, tidak transferable ke MT6833 |
| 2 | "Rotasi signer/SLA bisa menjelaskan kegagalan / DA generasi lain kandidat kedua" (sisa sesudah brutal21/22) | 33 §1.2: modulus SLA DA2 MT6789 Jun-2025 byte-identik DA2 MT6833 2023/2024; OEM root = K1; signer tetangga stabil ±15 bln | **Mati lebih keras.** Rotasi SLA bukan variabel; g tidak digeser (bukti tidak langsung, bit K2 MT6833 pasca-Nov-2024 tetap hanya diputus bahan MT6833/uji perangkat). Panel33 Δ0 |
| 3 | X6711 V833 = "kandidat, chip belum terkonfirmasi, mungkin memuat DA pasca-2025" (33 §2) | 34 §3: chip MT6833 fakta isi paket (scatter/efuse CRC), 46 entri nol DA/auth — DA eksternal disebut efuse, tidak disertakan | **Premis hunt gugur.** Paket scatter publik model ini secara struktural tidak memberi DA; sisa nilai X6711 = preloader uji K2 saja. Hunt DA MT6833 pasca-2025 dari paket scatter = jalur mati baru, catat |
| 4 | QMU: "nol bit bus-error ⇒ tulis error diabaikan sampai done; discard+done 55–75% condong" (brutal25; STATUS putaran 25) | 35 §1–2: datasheet MT7623N (base/offset persis DA1) QMU USB2 nol bit bus-error + error non-ZLP menghentikan HW; PSPG Mentor: DMA di bawahnya terminate seketika + interrupt pada bus error AHB | **Premis terbalik sebagian, angka sudah turun.** Nol bit QMU bisa berarti stop senyap, bukan discard. Discard ±40–60%, stop senyap ±35–55% = imbang. Panel35: p(QMU) 0,40→0,35, K 15,75→14,07%, U 0,67→0,62%. Cabang hang-bus <5% tetap mati; framing BRESP/AXI brutal25 diganti HRESP/AHB |
| 5 | Handler QMU: "bit25 → flag disconnect; bit27–31 → bersihkan mask" (brutal24 §3.3) | 36 §2–3: bit25 = RxQ_ERR, flag `0x277238` hanya dari field ZLP RQEIR bit24–27; cabang 25/27/26/28/17/16 hanya writeback indication; W1C QISAR penuh sebelum decode; keluar hanya done {0,1,2,3,8,9,10,11}; BUSERR DMA_CNTL tidak pernah dibaca DA1 di jalur mana pun | **Label gugur, mati lebih keras.** Pemulihan software sesudah error non-ZLP = nol, tuntas instruksi. Interrupt BUSERR Mentor bukan jalur pemulihan (INTEN=0, nol pembaca). Panel36 Δ0 — sisi HW tetap donor-only, diskriminator kini BUSERR+RQEIR-field+RQCSR-ACTIVE |
| 6 | Residual IPC: "shell mungkin connect recovery socket (DAC 422) / binder node terbuka = bisa bicara service" (sisa panel32) | 34 §2: shell nol `recovery_socket write` + nol `connectto` (SELinux penentu, DAC lolos); binder/service_manager find tanpa servicemanager/hwservicemanager/vold hidup; socket nyata hanya 4 | **Tertutup, bukan terbuka.** Satu-satunya allow nyata adbd→recovery-socket protokol 2-char `r`/`f` = aksi menu, di belakang gerbang gadget+auth brutal30 yang mati untuk locked hijau. Bukan tulis/wipe/sideload. Label brutal28 "socket recovery bukan permukaan host" perlu nuansa: bisa dipicu host *bila* sesi adbd terauth ada — cabang itu sendiri mati |
| 7 | expdb/pllk = "bocoran log untung-untungan" (brutal27 §5); negatif dibaca sebagai tidak terjadi | 37: ring 16 record tanpa integritas/timestamp di 2 MiB ekor; GPT map 18/18 boot sampel sehat; slot/retry/lock/cert/tool/fastboot-cmd rutin tercatat; tapi assert preloader kemungkinan tak berrecord, record terakhir ≠ boot terakhir, kepala stale/ekor terpotong, `dump_pllk_log` buang ekor <20 B + potong di NUL | **Premis nilai terbalik, probabilitas Δ0.** Positif menentukan, negatif lemah. Tidak membuka ulang: dump misc/GPT-mentah tetap mati (yang bocor peta nama/start/ukuran, bukan header/CRC/GUID), sesi DA/Phoenix bernama tetap tak terbukti (tool enum+sync saja), BCB/bootctrl mentah + state recovery tetap di luar oracle. Panel37 Δ0 semua |
| 8 | seccfg: "state 4 = korup/tak terbaca" (brutal11 §3.4, brutal27 §3); dump = bacaan pasif keadaan awal; state 1 = tidak pernah unlock | 38 §2–3: state 4 = wrapper belum init atau `flashing lock` dari state ≠1; baca gagal di getter LK → state 1; LK self-heal menulis (restore dari bak / default state 1) pada getter pertama, yang jalan di jalur boot/AVB sebelum fastboot; preloader baca major saja tanpa menulis | **Premis gugur, arah inferensi terbalik.** Dump = state pasca-heal + jejak bak; korup asli sudah terhapus parsernya. State 1 tidak membedakan asli/heal/default. Hanya selisih log preloader/expdb (pra-heal) vs dump yang membuktikan restore. `flashing lock/unlock` sebagai probe = mati (transaksi + hapus bak + erase bersyarat) |
| 9 | Dump seccfg bisa membuktikan sboot/img_auth unit longgar | 38 §4: sboot/img_auth bukan field seccfg; compiled-in basic-config preloader `0x11/0x11`, auth hidup di semua state 1/2/3/4/korup | **Mati eksplisit.** Klaim sboot mati hanya dari binary preloader/efuse, bukan partisi ini. Lock hanya menggerbangi dispatcher/AVB di LK |

## 2. Yang TIDAK berubah premisnya (dicek, tetap mati)

- **Daftar MATI kepala STATUS** (download key/combo, test point,
  DA1 22/22 + EMI DoS, DA2 pra-auth/OAEP, protokol host preloader,
  parser storage-input, CVE publik tanpa PoC, kunci SLA bocor,
  free-auth tool): bahan 33–38 tidak menyentuh premis satu pun.
  Modulus SLA yang sama lintas chip (33) bukan kunci bocor dan
  tidak memperluas replay EMSG: replay tetap terikat HRID unit +
  capture seunit (brutal26), dan DA2 MT6789 tidak bisa dimuat
  lewat DA1 MT6833 (hash pasangan + signer beda + format v6).
- **Force-BROM MATI BERSYARAT, BOOT_MISC0 praktis mati, Kamakiri2
  syarat BROM, MCUPM editan belum terbukti**: nol bahan baru
  33–38; platform38 nol material penggerak vonis.
- **TXWIN**: 33–38 tidak menyentuh akumulasi antar-paket (gugur
  di kode, brutal23) maupun gerbang HW-nya. Peringatan campur
  objek: struct seccfg on-disk 0x3C brutal38 ≠ pointer struct
  seccfg RAM `0x2769D0` target endgame TXWIN brutal20/21 —
  brutal38 tidak membunuh dan tidak menghidupkan rantai TXWIN;
  yang mati hanya inferensi "korupkan seccfg disk ⇒ auth
  preloader longgar" (§1 no. 9).
- **adbd/recovery/SELinux** (brutal30/32): 34 menutup residualnya,
  tidak membuka cabang orange/debuggable; CVE-2026-0073 tetap
  mati dua gerbang.
- **Angka panel**: satu-satunya gerakan 33–38 adalah panel35
  (QMU). Panel33/34/36/37 Δ0 persis; g 0,561, A 0,05%,
  p(sesi) 0,94, R 0,03%, U 0,62% [mekanis 0,202–1,278;
  envelope 0,1–2,0] berdiri. Oracle diagnostik (37/38) menaikkan
  nilai informasi bersyarat LK tercapai, bukan massa unbrick —
  jangan dihargai dua kali (brutal27 sudah menghargai oracle LK).

## 3. Koreksi urutan baca yang wajib masuk ledger

Urutan lama di STATUS (putaran 6: expdb → pllk → seccfg) dan
kesan "dump dulu, tafsir belakangan" tidak lagi sah:

1. Log pra-heal dulu: `oem dump_pllk_log` (boot ini), lalu
   getvar/`oem lks` sadar keduanya memicu init-heal LK.
2. `oem dump expdb` utuh sebelum command tulis apa pun —
   terutama sebelum `oem printk-ratelimit` (menulis config
   expdb) dan `set_active`/reboot (menulis misc).
3. Dump seccfg sesudahnya dibaca sebagai pasca-heal; vonis
   korup/restore hanya dari selisih terhadap log (37 §5, 38 §5).
4. Jangan probe `flashing lock/unlock`.

## 4. Sisa penentu (tidak berubah urutan, dua diskriminator menajam)

1. Bukti lapangan sesi berbayar yang sudah terjadi: tahap gagal +
   identitas DA + capture (bit g+R) — tetap nomor satu.
2. LK fastboot menjawab atau tidak; bila ya, urutan §3 di atas
   (diagnostik, bukan penentu probabilitas ex-ante).
3. Donor segenerasi untuk QMU, diskriminator kini spesifik:
   done+actual penuh vs bit25/RQEIR-field non-ZLP vs BUSERR
   DMA_CNTL menyala tanpa bit QISAR vs RQCSR ACTIVE menggantung.
4. Preloader X6711 V833 (range kecil, kuota Drive) untuk bit K2
   keluarga Feb-2025; LI9/V660 hanya bila akses sah berubah.
   Hunt DA di paket scatter berhenti (§1 no. 3).

## 5. Pengecualian eksplisit

- Audit ini atas teks ledger + bahan 33–38, bukan bedah ulang
  binary; vonis "tetap mati" mewarisi pengecualian laporan
  asalnya (build/slot acuan, sampel sehat+unlocked untuk
  expdb/seccfg, lineage MT7623N≠MT6833 untuk QMU, PSPG Mentor
  2007≠integrasi MediaTek).
- STATUS staging berhenti di brutal35; bila STATUS repo live
  sudah memuat 36–38 di tempat lain, bagian "belum memuat" di
  vonis gugur untuk salinan itu — audit ini menilai staging
  yang ditunjuk tugas.
- Nol uji perangkat. Free unbrick BELUM tercapai.

**Vonis akhir brutal39: ledger jalur mati bertahan — nol jalur
hidup lagi dari bahan 33–38. Yang berubah adalah premisnya:
signer MT6789 dan SLA terbukti tidak berotasi (oracle tertutup),
hunt DA di paket scatter mati struktural, discard QMU turun
jadi imbang karena DMA di bawahnya terminate-on-bus-error dan
handler DA1 menelan error tanpa pemulihan, residual IPC shell
tertutup (adbd hanya 2-char menu di belakang gerbang mati),
dan oracle expdb/seccfg terbukti asimetris + self-healing —
positif menentukan, negatif/korup sudah terhapus parsernya,
state 4 bukan korup, sboot/img_auth tidak tinggal di seccfg.
Satu-satunya gerakan angka tetap panel35; sisanya koreksi
label dan urutan baca yang harus masuk STATUS sebelum sesi
diagnostik LK mana pun.**
