import struct
from collections import defaultdict
data=open('/home/hatch/workspace/rea-cases/da2-sla-re/work/da2_region.bin','rb').read()
BASE=0x40000000
callers=defaultdict(list)
for off in range(0,0x6705c-4,2):
    hw1,hw2=struct.unpack_from('<HH',data,off)
    if (hw1>>11)==0b11110 and (hw2>>14)==0b11 and ((hw2>>12)&1)==1:
        S=(hw1>>10)&1; imm10=hw1&0x3ff; J1=(hw2>>13)&1; J2=(hw2>>11)&1; imm11=hw2&0x7ff
        I1=1-(J1^S); I2=1-(J2^S)
        imm=(S<<24)|(I1<<23)|(I2<<22)|(imm10<<12)|(imm11<<1)
        if S: imm-=1<<25
        target=BASE+off+4+imm
        if BASE<=target<BASE+0x6705c:
            callers[target].append(off)
for name,t in [('registry_besar',0x40011888),('registry_pra',0x40011B68),('sla_verify',0x40010A4C),
               ('reg_major',0x4000700C),('reg_devctrl',0x40007064),('recv_inti',0x4000729C),
               ('rsa_chunk',0x40048660),('predikat_sla',0x4004A974),('disp_major',0x40007160),('disp_devctrl',0x400070B8)]:
    print(name,hex(t),'BL callers',[hex(x) for x in callers.get(t,[])])
# literal pools of both registries: dump u32s
for label,a,b in [('registry_besar pool?',0x11A18,0x11B68),('registry_pra pool',0x11BB8,0x11C00)]:
    print('\n',label)
    for off in range(a,b,4):
        v=struct.unpack_from('<I',data,off)[0]
        print(hex(off),hex(v))
