import sys,os
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from sesmot import *; from plan import *
s=Ses(SON,14); PAN={'mert':-.15,'zeynep':.25}
for k,t in CUE: a=k.split('-')[0]; s.soyle(SES+k+'.wav',t,1.,PAN[a],False)
AK=[('C3',['E4','G4']),('A2',['E4','A4']),('F2',['F4','A4']),('G2',['D4','G4'])]; ME=[('E5',0),('G5',4),('C5',8),('D5',12),('E5',16),('A4',24),('C5',28),('G4',32),('A4',40),('C5',44),('D5',48),('E5',56)]
def sicak(i,t):
    b,ak=AK[(i//16)%4]
    if i%8==0: s.koy('m',s.pizz(nn(b)),t,.75,-.1)
    if i%8==4: [s.koy('m',s.pizz(nn(n),.4,.6),t+j*.01,.28,.2) for j,n in enumerate(ak)]; s.koy('m',s.sinek(),t,.22,-.25)
    for n,k in ME:
        if i%64==k: s.koy('m',s.marimba(nn(n)),t,.5,.12)
s.ritim(0,7.3,104,sicak)
for j in range(8): s.koy('e',s.tik(1. if j%2 else .86),7.5+j*.5,.05,(-.3,.3)[j%2])
# film muzigi: genis can akorlari ve yukselen simli (Zeynep'in tepkisi)
for j,(n,g) in enumerate(((60,.07),(64,.06),(67,.06),(72,.05))): s.koy('e',s.can(n,2.6),11.6+j*.06,g,(-.3,-.1,.1,.3)[j])
s.koy('e',s.simli(30,2.0),11.7,.08); s.koy('e',s.vus(.6,200,3000),11.55,.10)
s.ritim(14.8,SON,112,sicak)
s.koy('e',s.vus(.4,300,3800),.05,.12); s.koy('e',s.vus(.5,250,4200),5.9,.13); s.koy('e',s.boing(200,.45),6.9,.08)
for t in (3.6,11.85,15.2): s.koy('e',s.pop(520),t,.06)
s.koy('e',s.can(84,1.6),7.55,.05); s.koy('e',s.pop(620),14.95,.08); s.koy('e',s.pop(600),16.7,.07); s.koy('e',s.can(96,1.4),17.1,.035)
ort=alcak(s.r.standard_normal(s.N),240); ort=ort/np.sqrt(np.mean(ort**2))*10**(-50/20)
s.bitir(BU+'ses.wav',muzik=-24.5,ort=ort)
