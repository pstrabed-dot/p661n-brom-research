import struct, sys
from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB, CS_MODE_MCLASS
data = open(sys.argv[1],'rb').read()
BASE=0x200000
md=Cs(CS_ARCH_ARM, CS_MODE_THUMB|CS_MODE_MCLASS); md.detail=False
def dis(va, length, title):
    print(f'\n=== {title} VA {va:#x} off {va-BASE:#x} len {length:#x} ===')
    off=va-BASE
    for i in md.disasm(data[off:off+length], va):
        print(f'{i.address:#010x}  {i.mnemonic:<10} {i.op_str}')
def u32(va):
    return struct.unpack_from('<I', data, va-BASE)[0]
# literals around handler
for va in range(0x202840,0x202878,4):
    print(f'literal {va:#x} = {u32(va):#010x}')
dis(0x202744, 0x100, 'cmd_init_dram')
dis(0x2097b4, 0x120, 'malloc FUN_002097b4')
# vtable pointer from literal 0x20285c
vt=u32(0x20285c); print(f'\nvtable ptr literal 0x20285c -> {vt:#x}')
for k in range(6):
    print(f'vtable[{k}] @ {vt+4*k:#x} = {u32(vt+4*k):#010x}')
dis(0x233d68, 0x220, 'EMI parser FUN_00233d68')
