import sys,os
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from sesmot import *; from plan import *
s=Ses(SON,12); PAN={'nergis':0,'mert':-.3,'zeynep':-.1,'ela':.15,'burak':.32}
for k,t in CUE: a=k.split('-')[0]; s.soyle(SES+k+'.wav',t,1.,PAN[a],a=='nergis')
AK=[('C3',['E4','G4','C5']),('A2',['E4','A4','C5']),('F2',['F4','A4','C5']),('G2',['D4','G4','B4'])]; ME=[('G4',0),('C5',2),('E5',4),('G5',6),('E5',8),('C5',12),('A5',16),('G5',18),('E5',20),('C5',24),('D5',26),('E5',28),('F5',32),('A5',34),('F5',36),('C5',40),('F5',44),('G5',48),('B5',50),('G5',52),('D5',56),('G5',60)]
def mutlu(i,t):
    b,ak=AK[(i//16)%4]
    if i%8==0: s.koy('m',s.pizz(nn(b)),t,.85,-.1); s.koy('m',s.tek(),t,.40)
    if i%8==4: [s.koy('m',s.pizz(nn(n),.4,.7),t+j*.008,.34,.15) for j,n in enumerate(ak)]; s.koy('m',s.sinek(),t,.34,-.25)
    if i%2==0: s.koy('m',s.calkala(),t,.15 if i%4 else .10,.35)
    for n,k in ME:
        if i%64==k: s.koy('m',s.marimba(nn(n)),t,.55,.12)
s.ritim(0,9.4,120,mutlu)
for j in range(8): s.koy('e',s.tik(1. if j%2 else .86),9.45+j*.5,.06,(-.3,.3)[j%2])
s.ritim(13.4,SON,124,mutlu)
s.koy('e',s.vus(.35,300,4200),.85,.14); s.koy('e',s.vus(.35,300,4200),18.7,.12)
for t in (5.05,6.6,7.5): s.koy('e',s.puf(),t,.20)
for t in (SW1-.18,SW2-.18): s.koy('e',s.puf(),t,.30); s.koy('e',s.boing(240,.4),t+.2,.06)
for t in (1.95,5.25,6.78,7.7,8.1,9.6,11.9,16.7): s.koy('e',s.pop(520),t,.06)
s.koy('e',s.pop(620),14.95,.12); s.koy('e',s.simli(26,1.8),15.0,.08); s.koy('e',s.horn(.62),15.05,.05,.25); s.koy('e',s.pop(600),17.9,.07); s.koy('e',s.can(96,1.4),18.2,.035)
ort=alcak(s.r.standard_normal(s.N),240); ort=ort/np.sqrt(np.mean(ort**2))*10**(-50/20)
s.bitir(BU+'ses.wav',muzik=-24.8,ort=ort)
