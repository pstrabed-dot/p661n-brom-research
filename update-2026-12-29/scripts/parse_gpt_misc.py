import struct, sys, binascii

gpt_path, misc_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
data = open(gpt_path, 'rb').read()
misc = open(misc_path, 'rb').read()
lines = []
def p(s=''): lines.append(str(s))

# Find GPT header: signature EFI PART, try LBA sizes 512 and 4096
hdr = None
for lbs in (512, 4096):
    off = lbs  # LBA1
    if data[off:off+8] == b'EFI PART':
        hdr = (lbs, off)
        break
if not hdr:
    # scan
    idx = data.find(b'EFI PART')
    p(f'GPT signature scan index: {idx}')
    raise SystemExit('no GPT header at LBA1 for 512/4096')
lbs, off = hdr
rev, hsize, hcrc, _, mylba, altlba, first_use, last_use = struct.unpack_from('<IIIIQQQQ', data, off+8)
disk_guid = data[off+56:off+72].hex()
part_lba, num_entries, entry_size, part_crc = struct.unpack_from('<QIII', data, off+72)
p(f'logical block size (inferred): {lbs}')
p(f'GPT header offset: {off:#x} rev={rev:#x} header_size={hsize} my_lba={mylba} alt_lba={altlba}')
p(f'first_usable={first_use} last_usable={last_use}')
p(f'partition entries: lba={part_lba} count={num_entries} entry_size={entry_size}')
calc_hcrc = binascii.crc32(data[off:off+hsize][:16] + b'\0\0\0\0' + data[off+20:off+hsize]) & 0xffffffff
p(f'header crc stored={hcrc:#010x} calc={calc_hcrc:#010x} match={hcrc==calc_hcrc}')
entries_off = part_lba * lbs
entries_bytes = data[entries_off:entries_off + num_entries*entry_size]
calc_pcrc = binascii.crc32(entries_bytes) & 0xffffffff
p(f'entries crc stored={part_crc:#010x} calc={calc_pcrc:#010x} match={part_crc==calc_pcrc}')
p('')
p(f'{"#":>3} {"name":<28} {"first_lba":>12} {"last_lba":>12} {"size_MiB":>10} attrs')
names = []
for i in range(num_entries):
    e = entries_off + i*entry_size
    type_guid = data[e:e+16]
    if type_guid == b'\0'*16:
        continue
    first, last, attrs = struct.unpack_from('<QQQ', data, e+32)
    name = data[e+56:e+56+72].decode('utf-16-le', 'replace').rstrip('\0')
    names.append(name)
    size_mib = (last-first+1)*lbs/1048576
    p(f'{i:>3} {name:<28} {first:>12} {last:>12} {size_mib:>10.2f} {attrs:#x}')
p('')
p(f'total named entries: {len(names)}')
for probe in ('preloader', 'preloader_a', 'preloader_b', 'preloader_raw_a', 'misc', 'expdb'):
    p(f'entry {probe!r}: {"ADA" if probe in names else "TIDAK ADA"}')
p('')
p('=== misc metadata AB (offset 0x800, 0x20 byte) ===')
m = misc[0x800:0x800+0x20]
p('hex: ' + m.hex(' '))
magic = struct.unpack_from('<I', m, 4)[0]
p(f'magic +4: {magic:#010x} (expect 0x42414342) match={magic==0x42414342}')
p(f'byte +0xc (slot0?): {m[0xc]:#04x}  byte +0xe (slot1?): {m[0xe]:#04x}')
p(f'crc +0x1c: {struct.unpack_from("<I", m, 0x1c)[0]:#010x}')
p(f'misc first 64 byte hex: {misc[:64].hex(" ")}')
open(out_path, 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
