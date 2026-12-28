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
dis(0x200550,0x80,'memset 0x200550')
# parser literal pool
for va in range(0x233e1c,0x233e44,4): print(f'literal {va:#x} = {u32(va):#010x}')
# global max: ldr r5,[pc,#0xac] at 0x233d6c -> pc=0x233d70+0xac=0x233e1c
ptr=u32(0x233e1c); print(f'parser max ptr {ptr:#x} value-in-image {u32(ptr) if BASE<=ptr<BASE+len(data) else "outside"}')
# allocator literals
for va in range(0x20972e,0x2097b4,4): pass
dis(0x230870,0x60,'dram init entry 0x230870')
# heap init caller search literal values: print strings emi
import re
for m in re.finditer(rb'[ -~]{6,}', data):
    s=m.group().decode()
    if 'emi' in s.lower() or 'init_dram' in s.lower():
        print(f'string off {m.start():#x} VA {BASE+m.start():#x}: {s}')
