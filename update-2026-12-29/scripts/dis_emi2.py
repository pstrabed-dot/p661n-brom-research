import struct, sys
from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB, CS_MODE_MCLASS
data=open(sys.argv[1],'rb').read(); BASE=0x200000
md=Cs(CS_ARCH_ARM, CS_MODE_THUMB|CS_MODE_MCLASS)
def dis(va,length,title):
    print(f'\n=== {title} VA {va:#x} ===')
    off=va-BASE; end=off+length
    while off<end:
        got=False
        for i in md.disasm(data[off:end], BASE+off):
            print(f'{i.address:#010x}  {i.mnemonic:<10} {i.op_str}'); off+=i.size; got=True
        if not got:
            print(f'{BASE+off:#010x}  .byte {data[off]:#04x}'); off+=1
def u32(va): return struct.unpack_from('<I',data,va-BASE)[0]
dis(0x202794,0xb0,'cmd_init_dram tail')
dis(0x20967c,0x140,'allocator core 0x20967c')
dis(0x233ce0,0x90,'apply EMI 0x233ce0 (tail call parser)')
dis(0x233e44,0x140,'vtable[1] 0x233e44 + vtable[2] 0x233e64')
for va in (0x233e1c,0x233e20,0x233e24,0x233e28,0x233e2c,0x233e30,0x233e34,0x233e38,0x233e3c,0x233e40):
    print(f'literal {va:#x} = {u32(va):#010x}')
print('global max ptr literal near parser: check 0x233e1c region above')
