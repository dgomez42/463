"""fricfix.py DUMP463 DUMP4621 TEMPLATE460 OUT
Copies the fricative and affricate tables (obstruents that are not plosives: F V TH DH S Z SH ZH CH JH and the
language's equivalents) from DECtalk 4.62.1 into the 4.63 dump: male and female formant/bandwidth targets
(maltar/femtar) and parallel-amplitude blocks (malamp/femamp). Everything else stays 4.63's own.
4.63 retuned these for its own (HLsyn-era) synthesizer; on the classic Klatt synthesizer they come out thin and
off-frequency (for example the US /s/ second-formant target moved from 1420 to 1520 Hz and its frication moved
to lower bands), so 4.62.1's values are used to keep the fricatives consistent with the other builds."""
import sys
def load(f):
  R={}
  for l in open(f):
    p=l.split(); R[p[0]]=[int(x) for x in p[2:]]
  return R
FOBST,FPLOSV=0o40,0o100
B=load(sys.argv[1]); A=load(sys.argv[2]); T=load(sys.argv[3]); out=sys.argv[4]
N=len(T['inhdr']); WA=len(A['inhdr']); WB=len(B['inhdr']); done=[]
for p in range(N):
  fa,fb=A['featb'][p],B['featb'][p]
  if not(fb&FOBST) or (fb&FPLOSV) or not(fa&FOBST) or (fa&FPLOSV): continue
  ta,tb=A['ptram'][p],B['ptram'][p]
  if ta<=0 or tb<=0: continue
  for t in ['maltar','femtar']:
    for r in range(7): B[t][r*WB+p]=A[t][r*WA+p]
  for a in ['malamp','femamp']: B[a][tb+1:tb+25]=A[a][ta+1:ta+25]
  done.append(p)
with open(out,'w') as o:
  for k,v in B.items(): o.write('%s %d %s\n'%(k,len(v),' '.join(map(str,v))))
print('fricatives from 4.62.1, phonemes',done)
