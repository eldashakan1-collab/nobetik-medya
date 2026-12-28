import sys,os
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from sesmot import *; from plan import *
s=Ses(SON,13)
for k,t in CUE: s.soyle(SES+k+'.wav',t,1.,0,True)
AK=[('C3',['E4','G4']),('A2',['E4','A4']),('F2',['F4','A4']),('G2',['D4','G4'])]; ME=[('E5',0),('G5',4),('C5',8),('D5',12),('E5',16),('A4',24),('C5',28),('G4',32),('A4',40),('C5',44),('D5',48),('E5',56)]
def sicak(i,t):
    b,ak=AK[(i//16)%4]
    if i%8==0: s.koy('m',s.pizz(nn(b)),t,.75,-.1)
    if i%8==4: [s.koy('m',s.pizz(nn(n),.4,.6),t+j*.01,.28,.2) for j,n in enumerate(ak)]
    for n,k in ME:
        if i%64==k: s.koy('m',s.marimba(nn(n)),t,.5,.12)
def yavas(i,t):
    b,ak=AK[(i//16)%4]
    if i%16==0: s.koy('m',s.pizz(nn(b),.5,.5),t,.5,-.1)
    for n,k in ME:
        if i%64==k: s.koy('m',s.marimba(nn(n)),t,.32,.12)
s.ritim(0,8.6,112,sicak); s.ritim(8.6,14.6,84,yavas); s.ritim(14.6,SON,112,sicak)
for a,n,r in YIG: s.koy('e',s.puf(),a+.3,.18); s.koy('e',s.boing(200,.35),a+.32,.04)
s.koy('e',s.vus(.40,300,3000),11.45,.10,.3)
for t in (3.1,4.2,5.0,6.1,6.9,8.0,9.6,12.05,14.7): s.koy('e',s.pop(520),t,.06)
s.koy('e',s.vus(.5,200,1200),8.65,.10); s.koy('e',s.simli(26,1.4),11.9,.06); s.koy('e',s.pop(600),16.0,.07); s.koy('e',s.can(96,1.4),16.3,.035)
ort=alcak(s.r.standard_normal(s.N),240); ort=ort/np.sqrt(np.mean(ort**2))*10**(-50/20)
s.bitir(BU+'ses.wav',muzik=-24.8,ort=ort)
