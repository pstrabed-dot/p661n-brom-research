# Instruksi capture sesi Phoenix — P661N (siap kirim ke pemilik unit)

Tujuan: merekam seluruh lalu lintas USB saat Phoenix menjalankan auth
berbayar ke HP, **sebelum kredit terpakai**, supaya sesi itu tidak
hilang begitu saja. Rekaman ini yang nanti dipakai untuk memeriksa
blob auth (EMSG) yang dikirim Phoenix ke HP. Sekali kredit terpotong
tanpa rekaman, kesempatan itu tidak bisa diulang gratis.

Aturan utama, jangan dilanggar:

- Rekaman dimulai **sebelum** HP dicolok, bukan sesudah Phoenix jalan.
- Jangan uji tulis apa pun sebelum capture selesai: jangan force-BROM,
  jangan tulis BOOT_MISC0, jangan coba-coba tool lain ke HP ini dulu.
- File rekaman (`.pcapng`) dan log Phoenix sesudah sesi berisi
  kredensial auth HP ini. **Jangan disebar, jangan diunggah ke
  grup/forum/file-hosting.** Simpan di PC sendiri, kirim hanya ke
  orang yang memang menangani kasus ini lewat jalur privat.

## A. Siapkan dulu (sebelum hari-H / sebelum kredit dipakai)

1. Di PC Windows yang akan menjalankan Phoenix, pasang **Wireshark**
   dari wireshark.org. Saat instalasi, centang komponen **USBPcap**
   bila ditawarkan. Kalau USBPcap tidak ikut, pasang terpisah dari
   usbpcap.github.io, lalu restart PC.
2. Siapkan ruang kosong minimal 2 GB di drive PC untuk file rekaman.
   Rekaman USB satu sesi bisa besar; jangan sampai disk penuh di
   tengah sesi.
3. Buat satu folder khusus, contoh `D:\capture-phoenix-p661n\`.
   Semua hasil sesi ini masuk folder itu, tidak dicampur file lain.
4. Uji rekaman sekali dengan HP lain / flashdisk: buka Wireshark,
   pilih interface USBPcap (lihat langkah B), mulai capture, colok
   flashdisk, pastikan paket USB muncul, stop, simpan. Kalau tidak
   ada paket sama sekali, USBPcap belum beres — bereskan dulu,
   **jangan** jalankan Phoenix sebelum uji ini lolos.
5. Catat versi Phoenix yang terpasang (menu About / judul jendela)
   dan nama file DA / firmware yang akan dipakai, bila terlihat.
   Tulis di `FORM-CATATAN-SESI.txt`.
6. Login Phoenix, lihat saldo kredit, **catat angka persisnya**
   (screenshot juga). Jangan mulai operasi apa pun dulu.

## B. Mulai capture (urutan ini penting)

7. HP **belum** dicolok. Kabel data siap di tangan.
8. Buka Wireshark. Di daftar interface akan ada satu atau lebih
   `USBPcap1`, `USBPcap2`, dst. Itu host controller USB PC.
   **Pilih yang menampung port USB tempat HP akan dicolok.** Cara
   memastikan: colok flashdisk ke port itu saat capture uji di
   langkah 4 dan lihat interface mana yang memunculkan paketnya.
   Kalau ragu, capture **semua** interface USBPcap sekaligus
   (Ctrl+klik semuanya) — file lebih besar, tapi tidak ada yang
   terlewat. Itu pilihan aman.
9. Mulai capture (tombol sirip hiu / Ctrl+E). Pastikan angka paket
   berjalan. **Jangan pasang filter apa pun.** Rekam semuanya mentah.
10. Baru sekarang buka Phoenix dan siapkan operasinya (pilih model /
    firmware / DA seperti biasa), tapi **belum** tekan tombol mulai
    operasi, dan HP **belum** dicolok.
11. Catat jam mulai di form (jam PC persis), lalu tekan mulai operasi
    di Phoenix sesuai urutan normalnya, dan colok HP saat Phoenix
    memintanya / saat biasanya dicolok. Ikuti urutan Phoenix seperti
    biasa; jangan mengubah urutan gara-gara capture.
12. Selama operasi berjalan: jangan cabut kabel, jangan tutup
    Wireshark, jangan buka program lain yang memegang port COM
    (SP Flash Tool dll), jangan sentuh HP kecuali Phoenix meminta.
13. Tunggu sampai Phoenix selesai total: sukses, gagal, atau error —
    apa pun hasilnya, tunggu sampai Phoenix berhenti sendiri dan
    menampilkan hasil akhir. Screenshot hasil akhir + pesan error
    persisnya bila ada.
14. Catat saldo kredit sesudah sesi (angka persis + screenshot).
    Selisihnya = kredit yang terpotong sesi ini. Tulis di form.
15. Baru stop capture di Wireshark (tombol kotak merah). Simpan
    sebagai file `.pcapng` mentah di folder khusus, nama contoh:
    `phoenix-p661n-YYYYMMDD-HHMM.pcapng`. **Jangan** diedit, jangan
    diekspor sebagian, jangan dikompres ulang dengan mengubah isi —
    simpan file aslinya apa adanya. Catat ukuran file di form.

## C. Sesudah capture, sebelum apa pun yang lain

16. Salin folder log Phoenix utuh ke folder khusus (biasanya di dalam
    folder instalasi Phoenix, subfolder `log`/`logs`, atau
    `Documents`). Salin **seluruh foldernya**, bukan satu file pilihan.
    Kalau tidak ketemu, catat di form "folder log tidak ditemukan"
    dan screenshot isi folder instalasi Phoenix.
17. Isi `FORM-CATATAN-SESI.txt` lengkap selagi ingat: versi Phoenix,
    DA/firmware yang dipakai, saldo sebelum/sesudah, jam mulai/selesai,
    hasil akhir persis seperti ditampilkan Phoenix, nama+ukuran file
    pcapng.
18. Buat satu salinan cadangan folder khusus itu di tempat lain
    (drive lain / flashdisk) sebelum mengutak-atik apa pun. File
    pcapng ini tidak bisa dibuat ulang tanpa membayar lagi.
19. Laporkan: kirim form catatan + screenshot hasil/saldo lebih dulu.
    File pcapng + folder log kirim hanya lewat jalur privat ke
    penangan kasus, karena isinya kredensial auth HP ini (blob EMSG
    terikat HRID unit ini; menurut bedah kode DA2, blob itu bisa
    dipakai ulang untuk unit yang sama tanpa kedaluwarsa — persis
    karena itu jangan disebar).

## D. Urutan sesudah capture (jangan dibalik)

20. **Readback read-only hanya bila tanpa kredit tambahan.** Bila
    Phoenix menawarkan baca info / readback yang tidak memotong
    kredit lagi, boleh dijalankan — dan tetap sambil capture
    (capture baru, file terpisah, urutan B diulang). Bila ada
    kemungkinan memotong kredit, **jangan**; tanya dulu.
21. Sesudah capture aman tersimpan, barulah urutan berikutnya dinilai
    dari hasil Phoenix: power-cycle dan amati HP masuk mode apa
    (PID apa yang muncul), lalu retry slot bila memang itu langkah
    yang disepakati. Jangan lompat ke uji tulis BOOT_MISC0 /
    force-BROM sebelum hasil capture dibaca — dua uji itu ditahan
    khusus sampai capture ini selesai dan diperiksa.
22. Kalau Phoenix gagal di tengah (error auth, putus, kredit
    terpotong tapi HP tetap mati): jangan langsung ulangi operasi
    berbayar kedua. Simpan capture + log + form apa adanya, laporkan
    dulu. Pengulangan tanpa membaca capture pertama berisiko membakar
    kredit kedua untuk hasil yang sama.

## Yang dicari dari rekaman ini (untuk penangan, bukan pemilik)

- Challenge devctrl `0x40013`: struct `0x44` byte, versi `0x10005`,
  random16 di `+0x04`, HRID16 di `+0x14`.
- Blob host→device devctrl `0x2000B`: ciphertext RSA-OAEP,
  diperkirakan ±256 byte, di dalam framing transport DA header
  12 byte magic `0xFEEEEEEF`.
- Status balasan sesudah `0x2000B` (SLA PASS / kode error), DA yang
  dipakai Phoenix, dan apakah Phoenix memang melewati jalur SLA DA2
  stok atau jalur auth sendiri. Capture mentah menangkap semuanya
  apa pun jalurnya; identifikasi blob dilakukan sesudahnya dari pcap.
