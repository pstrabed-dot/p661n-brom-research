import struct, sys
from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB
data=open('/home/hatch/workspace/rea-cases/da2-sla-re/work/da2_region.bin','rb').read()
BASE=0x40000000
md=Cs(CS_ARCH_ARM,CS_MODE_THUMB); md.detail=False
def dis(start,end,label):
    print(f"\n=== {label} off {start:#x}-{end:#x} VA {BASE+start:#x} ===")
    for i in md.disasm(data[start:end],BASE+start):
        print(f"{i.address-BASE:06x}  {i.mnemonic:10} {i.op_str}")
# scan BL targets in code region 0..0x52000
from collections import defaultdict
callers=defaultdict(list)
for i in md.disasm(data[:0x52000],BASE):
    if i.mnemonic=='bl' and i.op_str.startswith('#0x'):
        t=int(i.op_str[1:],16)
        callers[t].append(i.address-BASE)
for name,t in [('registry_besar',0x40011888),('registry_pra',0x40011B68),('sla_verify',0x40010A4C),
               ('register_major?',0x40007000),('recv_inti',0x4000729C),('rsa_chunk',0x40048660)]:
    print(name,hex(t),'callers',[hex(x) for x in callers.get(t,[])])
# literal u32 scan for pointers to registry functions
for name,t in [('registry_besar',0x40011888),('registry_pra',0x40011B68),('sla_verify',0x40010A4C)]:
    pat=struct.pack('<I',t); pat2=struct.pack('<I',t|1)
    idx=[];s=0
    while True:
        j=data.find(pat,s)
        if j<0: break
        idx.append(hex(j));s=j+1
    idx2=[];s=0
    while True:
        j=data.find(pat2,s)
        if j<0: break
        idx2.append(hex(j));s=j+1
    print(name,'u32 literal',idx,'thumb literal',idx2)
for a,b,l in [(0x11B68,0x11C10,'registry_pra'),(0x11888,0x11B68,'registry_besar'),
              (0x70B8,0x7160,'dispatcher_devctrl'),(0x7160,0x729C,'dispatcher_major'),
              (0x729C,0x7380,'recv_inti'),(0x6890,0x6950,'h_40013'),(0x6950,0x6A40,'h_2000B'),
              (0x67F0,0x6890,'h_2000C'),(0x6F54,0x6FA0,'h_40016')]:
    dis(a,b,l)
