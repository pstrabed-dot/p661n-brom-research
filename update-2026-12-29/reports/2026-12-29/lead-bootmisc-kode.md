# Lead BOOT_MISC — verifikasi kode dump preloader (29 Des 2026)

Offline dari dump_preloader_ufs.bin (VA = file + 0x1FFF10).

- Fungsi 0x2358d4 = mtk_set_boot_mode(mode, timeout_ms): menyusun nilai
  0x444C0000 | timeout[15:2] | enable-bit0, urutan lock
  0x1001a100=0xAD98, 0x1001a108|=1, 0x1001a100=0, lalu tulis hasil ke
  0x1001a080 BOOT_MISC0/USBDL_FLAG. Literal pool membuktikan tiga alamat;
  satu-satunya referensi u32 ketiganya di dump selain tabel whitelist.
- Caller BL hanya tiga: 0x22ae48 dan 0x22aeaa (mode=0, timeout=0, nilai
  0x444CFFFC, konteks serah DA), 0x23c99a (argumen diteruskan, print
  "Trigger HW reset after blow", tulis PMIC 0xa0a). Tidak ada caller yang
  menyalakan enable di preloader ini.
- Force-brom 0x23cd80: nol store register, hanya part_write.
- Whitelist validator: rw 0x10007000 len 0x1000, rw 0x1001a080 len 4,
  ro SRAM 0x11f10000. Kontainmen+alignment+overflow menutup trik;
  0x1001a100/108 tidak terjangkau host. BOOT_MISC0 terjangkau len 4 persis.
- Cmd 0x80 tidak reset sendiri (loop kick WDT + cek power).
- is_BR_cmd_disabled 0x23c6c4 murni gerbang sec-config, nol referensi
  register BOOT_MISC, nol string BOOT_MISC/USBDL di dump.

Sisa penentu hanya uji perangkat: retensi tanpa RST_CON dari host, dan
BootROM menghormati USBDL_FLAG walau BR-cmd permanent-disable.
Sesudah parkir pun config 0x5 + SLA DA2 tetap gerbang berikutnya.
