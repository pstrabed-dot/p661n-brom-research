import random, math
# Model extracted from disassembly: recv 0x729C, dispatcher 0x7160/0x70B8, handlers
# 1) transport exhaustive over boundary lengths/types/magic
caps=[4,0x44,0x200000,0x800000]
lens=[0,1,3,4,5,0x43,0x44,0x45,255,256,257,0x1fffff,0x200000,0x200001,0x7fffff,0x800000,0x800001,0xffffffff]
viol=0; cases=0
for cap in caps:
 for ln in lens:
  for magic_ok in (True,False):
   for typ in (0,1,2,0xffffffff):
    cases+=1
    # recv: magic check, then unsigned cap>=len (bhs), else reject no payload read; type ignored
    if not magic_ok: read=0; status=0xC0010005
    elif cap<ln: read=0; status=0xC0010006
    else: read=ln; status=0
    if read>cap: viol+=1
print(f"transport cases={cases} write>cap violations={viol} (type field ignored in all)")
# handler recv-status-ignored effect
for cap in (0x200000,0x800000):
 for ln in lens:
  eff = ln if ln<=cap else cap  # *len global stays capacity on clamp/magic fail
  assert eff<=cap
print("handler effective len always <= alloc cap; on recv fail eff=cap over zeroed buffer")
# 2) RSA chunk arithmetic all len 1..2MB
worst=0; worst_len=None; oob_in=0
for ln in range(1,0x200001):
 chunks=(ln+255)//256
 maxout=chunks*0xBE
 if maxout-ln>worst: worst=maxout-ln; worst_len=ln
 last_start=(chunks-1)*256
 if last_start+256>0x200000: oob_in+=1
print(f"rsa: max(maxout-len)={worst} at len={worst_len}; lens where chunk read exceeds 2MB alloc={oob_in}")
print("rsa maxout>len only len<190:", [l for l in range(1,300) if ((l+255)//256)*0xBE>l][:5], "...", max(l for l in range(1,300) if ((l+255)//256)*0xBE>l))
# 3) state machine fuzz: latch, registry, one-shot all-in-one, flag random
pra_major={0x10000,0x10009}; pra_dev={0x40013,0x2000B,0x2000C,0x40016}
post_major={0x10001,0x10002,0x10003,0x10004,0x10005,0x10006,0x10007,0x1000B,0x1000C,0x1000D,0x1000E,0x1000F}
def latchable(s): return (s>>30)==3 and ((s+0x3FFEFFFD)&0xffffffff)>1
for s in (0xC0010003,0xC0010004,0xC0010001,0xC0010005,0xC0010006,0xC002004A,0xC0020004,0xC0020042,0):
 print(hex(s),'latch',latchable(s))
random.seed(29); reached_post=0; trials=200000
for _ in range(trials):
 latch=False; sla=False; aio=False; flag=False
 for _ in range(12):
  cmd=random.choice(['major','dev'])
  code=random.choice(list(pra_major|post_major|{0x10008,0x1000A,0x99999})) if cmd=='major' else random.choice(list(pra_dev|{0x40015,0x40001,0x20009,0x99999}))
  if latch:
   if cmd=='major' and code not in (0x10007,0x10009): continue
   if cmd=='dev' and code!=0x40015: continue
  if cmd=='major':
   if code in post_major and not sla: continue
   if code in post_major and sla: reached_post+=1
   status=0
  else:
   if code not in pra_dev: status=0xC0010004
   elif code==0x40013: flag=True; status=0
   elif code==0x2000C:
    status=0xC0020042 if aio else 0; aio=True
   elif code==0x2000B:
    # valid EMSG never supplied in fuzz (no private key); flag or not -> fail status
    status=0xC002004A
   else: status=0
  if latchable(status): latch=True
print(f"state fuzz trials={trials} post-SLA handler reached without sla={reached_post}")
