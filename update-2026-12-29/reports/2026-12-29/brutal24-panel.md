# Brutal24 — Panel debat R1+R2+R3 atas 2 sudut brutal24 — 30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload. Bahan: `brutal24-wrap-gerbang.md`,
`brutal24-otg-host.md`. Jangkar panel23: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], B|DA1 7,5% [5–10], K 4,26%
[1,81–7,58 joint], U 0,30% [mekanis 0,109–0,689; envelope
longgar 0,1–1,5]. Transkrip `panel24-raw/` (prompt-r1/r2/r3,
keluaran+meta ter-anonimkan, `run_panel24.py`). Materi ke panel
hanya teknis anonim unit brick, tanpa nama/token. Prompt hemat:
fakta ringkas, batas keluaran 650/550/400 kata, DeepSeek high
langsung (pelajaran panel23), Groq-gptoss 12k, Gemini 12k,
Qwen 6k, OpenRouter 8k.

Peserta: DeepSeek `hms/deepseek-v4.1-flash-free` via 9Router lokal
high (R1 keluar; R2 percobaan pertama kosong
usage `{}` → retry high keluar; R3 keluar), Groq
`openai/gpt-oss-120b` high (R1 keluar, R2 429 TPD), Gemini
`gemini-3-flash-preview` thinkingLevel=high R1 429 kuota
harian (retry ±13j), Groq `qwen/qwen3.8-27b` high 6k R1 keluar
kosong (reasoning 6000/6000), OpenRouter ultra→lightning 429
free-models-per-day. Suara hidup: DeepSeek penuh +
Groq-gptoss R1 (gugur basis, lihat C3).

Token DeepSeek (100M sekali pakai, usage estimated): R1
15.125 + R2 retry 10.232 + R3 4.802 = **30.159 tercatat panel
ini**; kumulatif 6.706.643+30.159 = **6.736.802** + tak
tercatat (R2 percobaan pertama kosong, usage `{}`; tak tercatat
lama panel19-R3/panel20-R2-kosong/panel23-R1-max). Lainnya:
Groq-gptoss R1 11.096; Qwen 7.682 kosong; Gemini/OpenRouter
nol. Hemat tercatat vs panel23 (38.893).

Definisi dikunci sama panel23: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 2023/2024 lolos D7); B=g×B|DA1;
K=1-(1-A)(1-B); E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay EMSG capture seunit;
U=1-(1-E)(1-L)(1-R). SLA berbayar di luar U. Ekor recovery
tak-terkuantifikasi di luar titik/rentang/envelope, jangan
dijumlah ke L. Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**B|DA1 NAIK besar, sisanya diam: B|DA1 7,5% [5–10] → 20%
[10–30]; K 4,26% → 11,26% [3,61–22,13 joint]; U 0,30% →
0,53% [mekanis 0,167–1,160; envelope longgar 0,1–1,9].
ΔB|DA1 +12,5pp, ΔK +7,01pp, ΔU +0,23pp. A, g, L, R, S/Q Δ0;
OTG Δ0 numerik.** Sebabnya satu: gerbang wrap DA1 menyusut
4→1 — decode DRAM tertutup varian RAM ≥4 GiB, I-cache
tertutup dua arah (4-way resident rezim A; ram_test
cache-off permanen rezim B, fetch segar chunk 49965 sebelum
stack/flag), chunk penyeberang menyatu ke gerbang gap — sisa
tunggal perilaku QMU pada tulis BootROM/gap ±32 chunk:
done+actual (penuh/parsial, software pulih) vs hang tanpa
done. Angka bedah kontrol bersih 15–30% adalah keseluruhan,
bukan bersyarat; titik panel 20% didiskon dari tengah 22,5
untuk sesi ram_test/build belum uji + heterogenitas wilayah
ROM/gap/SRAM. OTG enable dugaan kuat bersyarat
(DTBO+chg_fun+atag boot[2]≠0, LK belum xref) hanya menaikkan
bobot kualitatif ekor recovery di luar L — enable ≠ kontrol,
nol rantai host terbukti, Δ numerik nol. B|DA1 baru adalah
judgment terstruktur berdekomposisi, bukan posterior terukur;
titik lama pun judgment panel.

## R1

- DeepSeek: B|DA1 7,09% [1,65–19,44]
  (=0,75×0,60×0,225×0,70), K4,02%, U0,293%, OTG/S/Q Δ0.
  **Hitung dobel** (C1–C2): 0,225 bedah diperlakukan
  p(kontrol|lolos) lalu dikali p(QMU) lagi.
- Groq-gptoss: B|DA1 14,75% [9,5–20], K8,32%, U0,432%,
  OTG/S/Q Δ0. **Basisnya karangan/salah definisi** (C3),
  gugur sebagai suara angka.
- Gemini/OpenRouter 429 kuota harian, Qwen kosong: nol suara.

Koreksi C1–C6 (diverifikasi balik ke 2 laporan):
C1 DeepSeek hitung dobel — 15–30% bedah kontrol bersih
keseluruhan ("bertumpu pada satu perilaku HW"), prior 5–10
juga keseluruhan; dekomposisi sah hasil kalinya ~15–30 bila
bedah diadopsi, bukan 7,09.
C2 faktor DeepSeek tanpa basis — p(sesi)0,60 abaikan nol
gerbang auth/state di kode + size=0 lolos validasi +
cache-on nol caller + fallback rezim A union; p(build)0,70
campur DTBO/CC/role-switch OTG ke DA1, abaikan semua varian
≥4 GiB; rentang produk 1,65–19,44 tak konsisten gerbang
tertutup.
C3 Groq gugur — Δ ditambah ke prior padahal 15–30
menggantikan 5–10; p_clean angka lama 5–10; p(QMU)0,90–1,00
"menjamin" lawan fakta (AXI umum bukan bukti MT6833, halt
senyap konsisten driver); p(ram_test)=p(build)=1 abaikan
sesi belum uji + katalog bukan unit; rentang K bukan joint,
rentang U salinan lama.
C4 dekomposisi koordinator: p(QMU i/ii)0,30 [0,15–0,55]
(naik: DECERR default-slave+posted-write dibuang, actual
parsial pulih, QMU terbukti akses SRAM; turun: MT6833 nol
bukti, halt fatal, wilayah ROM/gap/SRAM 3–4 tipe slave —
bukan n=1 murni, bukan 32 independen) × p(sesi)0,90
[0,75–0,98] × p(kontrol|lolos)0,85 [0,65–0,95] ×
p(build)0,90 [0,75–0,98] = 20,7%. Konsistensi prior:
QMU0,30 × gerbang lain lama gabungan ~0,25 = 7,5% lama;
gerbang lain kini ~0,69.
C5 titik/rentang usul: B|DA1 20% [10–30] judgment diskon,
bukan produk ekstrem faktor; envelope longgar naik ~1,9
karena komponen B di E atas naik ~0,47pp, statusnya tetap
beda dari mekanis.
C6 OTG Δ0 numerik + S_DA/Q_DA Δ0 (fetch bersih sudah di
kontrol bersih, naikkan S/Q = dobel) + A/g/L/R Δ0.

## R2

- DeepSeek terima C1–C6 semua, angka R1 7,09 dibatalkan,
  Groq gugur. Serangan sah: upper p(QMU)0,55 terlalu
  longgar → [0,15–0,45] diterima koordinator. Cacat:
  aritmetika aproksimasi K=B+A / U=E+L+R (joint atas 22,20,
  mekanis atas 1,164) — dikoreksi R3; envelope 1,97 dari
  penjumlahan aritmetika murni — judgment longgar saja;
  urutan penentu sesi-nyata-di-atas-QMU salah sasaran —
  dikoreksi R3.
- Groq-gptoss: 429 TPD (limit 200k), nol suara R2.

## R3

- DeepSeek verifikasi aritmetika sintesis koordinator eksak
  benar (B11,22%, K11,2644% [3,6096–22,1343], E0,367528%,
  U0,5269% [mekanis 0,1674–1,1603]), terima B|DA1
  20% [10–30] + K/U + envelope 0,1–1,9 + urutan penentu
  sebagai judgment terstruktur. Cacat sah yang dicatat:
  produk faktor 20,655% ≠ titik 20% (20 = anchor judgment
  diskon, bukan produk); K/U union definisi terkunci
  panel-panel lama, bukan probabilitas eksak tanpa asumsi
  independensi; rentang B kotak endpoint g×B|DA1, bukan CI
  joint; konstanta E (0,08/0,0324 = S·Q panel lama) basisnya
  definisi terkunci, bukan fakta brutal24; penentu (1)
  hanya termurah bila data lapangan ada, bila tidak (2)
  donor didahulukan dan (2)+(3) satu paket uji.

## Sintesis koordinator

- Titik final: A0,05% [0,01–0,30], g0,561 [0,36–0,73],
  **B|DA1 20% [10–30]**, B11,22% [3,60–21,90],
  **K11,26% [3,61–22,13 joint]**, S_pre0,20 S_DA0,09
  Q_pre0,40 Q_DA0,36 (titik tetap), E0,368% [0,117–0,734],
  L0,13% [0,02–0,40], R0,03%,
  **U0,53% [mekanis 0,167–1,160; envelope longgar 0,1–1,9]**.
  Jangan kutip presisi; rentang K joint, U mekanis, dan
  envelope U beda status, bukan CI bersama. Dekomposisi
  B|DA1: p(QMU)0,30 [0,15–0,45] × p(sesi)0,90 ×
  p(kontrol|lolos)0,85 × p(build)0,90 = 20,7% → titik
  judgment 20%; rentang [10–30] judgment menyempit di dalam
  produk ekstrem faktor, bukan propagasi interval.
- Yang naik: massa B kini dominan mutlak K/U (A 0,05 nyaris
  nol di sampingnya). Gerbang yang tertutup offline: decode
  DRAM (varian), I-cache dua rezim, chunk penyeberang
  (menyatu), WDT (sudah panel17). Yang tersisa dari B:
  perilaku QMU DECERR/gap (dominan, donor-only), lalu ekor
  sesi ram_test/build/kontrol dinamis.
- Yang diam: OTG host recovery dugaan kuat bersyarat —
  peta aktivasi tuntas, gerbang satu nilai atag boot[2]
  dari LK + DTBO bind; tanpa bukti perangkat dan tanpa
  rantai kontrol host, ΔL/envelope-numerik dari OTG = 0,
  hanya ekor kualitatif menguat. g/A/R tak tersentuh dua
  bedah ini.
- Sisa gerbang hidup: bit K2/g + capture R (mengali seluruh
  B yang kini besar); QMU gap done-vs-hang (sisa B|DA1);
  sesi ram_test; hw_init sisa; ekor recovery union bukan
  jumlah; permukaan pasca-SLA nol U.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar gagal — tahap + identitas DA + capture
  EMSG ada/tidak (bit g+R termurah bila datanya sudah ada;
  DA teridentifikasi 0x7024 terverifikasi ⇒ g=0, K≈A≈0,05%,
  U≈0,16%); (2) uji donor segenerasi satu paket: QMU tulis
  gap/ROM done vs hang + urutan sesi ram_test→boot_to
  (p(QMU)+p(sesi), donor bukan unit brick); (3) audit
  dispatcher/devctrl offline sisa (p(sesi) tanpa donor);
  (4) xref atag,boot di LK offline / observasi recovery
  nyata (OTG ekor saja). Bedah brutal24 dua sudut selesai,
  jangan diulang.
- Pelajaran panel: dua suara R1 salah berlawanan arah —
  DeepSeek hitung dobel ke bawah, Groq tambah-ke-prior ke
  atas — koreksi definisi C1/C3 yang memutus, bukan
  rata-rata suara. Suara hidup sah tetap DeepSeek saja;
  Groq-gptoss lagi-lagi karangan basis, Gemini/OpenRouter
  kuota harian habis, Qwen reasoning menelan cap 6k.
  Token DeepSeek tercatat 30.159, kumulatif 6.736.802 +
  tak tercatat.
