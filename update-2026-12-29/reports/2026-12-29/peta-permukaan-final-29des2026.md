# Peta permukaan final unbrick gratis P661N — 29 Des 2026
7 jalur gali (DA1 22/22 handler, DA2 pra-auth, protokol preloader,
parser preloader, web CVE/kunci, kelengkapan cakupan, REA CLI) +
4 jalur alternatif + GPT asli. Semua offline, HP tidak disentuh.

TERTUTUP (bukti kode/log): force-BROM tombol (GPT tanpa entri
preloader, tulis gagal lookup), download key BootROM, combo/baterai,
DA1 semua handler (clamp transport, EMI bug=DoS <2%), DA2 pra-auth
(registry tulis hanya sesudah sla_verify, fuzz state 200rb sesi 0
tembus), protokol preloader (whitelist memori sempit, DA verify
aktif, alamat jump tetap), parser preloader (input storage, bukan
host), CVE publik (68669 tanpa PoC/mekanisme), kunci privat bocor
(nol), free auth tool (nol log P661N), REA (konfirmasi independen,
nol temuan terlewat).

HIDUP BERSYARAT: retry pindah slot (successful slot aktif=0 + slot
sebelah sehat; power-cycle gratis), EMSG replay (pernah tertangkap
EMSG sah unit itu), cek garansi Carlcare.
TIDAK TERJANGKAU: BootROM tertutup, grup privat/log teknisi,
file unit Dani (nol: expdb/GPT/misc/preloader/log Phoenix/timing).
KURANG BAHAN: scatter/firmware stok utuh, seccfg/proinfo/boot_para
dump, LK slot A, vbmeta penuh.

VONIS: jalur gratis terbukti tidak ada. Phoenix yang sudah dibeli
Dani lewat preloader = jalur utama. Urutan: power-cycle retry →
cek garansi → Phoenix log lengkap.
