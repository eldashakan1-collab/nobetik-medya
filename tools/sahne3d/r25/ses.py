import re,os
BU=os.path.dirname(os.path.abspath(__file__))+'/'
K=open(BU+'../r21/ses.py').read(); exec(K[:K.index("s.ritim(0,9.4")].replace("os.path.abspath(__file__)","'%s'"%(BU+'ses.py')))
s.ritim(0,5.95,120,mutlu); s.ritim(7.75,17.95,126,mutlu); s.ritim(21.75,SON,126,mutlu)          # 5,95-7,75 ve 17,95-21,75: muzik tam kesik
for j in range(15): s.koy('e',s.tik(1. if j%2 else .86),S0+j*(S1-S0)/15,.08,(-.3,.3)[j%2])
s.koy('e',s.can(84,.9),S1,.06)
GEL=(4.15,7.5,9.95,11.35)
s.koy('e',s.boing(150,.5),REV,.12); s.koy('e',s.can(96,1.2),REV,.06)
for a in GEL: [s.koy('e',s.adim(1. if j%2 else .9),a+j*.2,.06,.2) for j in range(3)]
for t in (4.95,7.75,10.25,11.65,14.1,18.8): s.koy('e',s.pop(520),t,.06)
for t in (SW1-.18,SW2-.18): s.koy('e',s.puf(),t,.30); s.koy('e',s.boing(240,.4),t+.2,.06)
[s.koy('e',s.can(n,1.0),BIT+j*.07,.05) for j,n in enumerate((84,88,91))]
for t in CZ: s.koy('e',s.vus(.16,1800,6200),t,.14)
s.koy('e',s.horn(.62),22.3,.05,.25); s.koy('e',s.pop(420),22.3,.10)
for t in GIT: s.koy('e',s.vus(.30,400,3600),t,.10)
s.koy('e',s.vus(.2,1800,6200),1.72,.2); s.koy('e',s.boing(120,.5),1.78,.10); s.koy('e',s.vus(.35,300,4200),2.55,.10)
s.koy('e',s.pop(600),KAP,.08)
ort=alcak(s.r.standard_normal(s.N),240); ort=ort/np.sqrt(np.mean(ort**2))*10**(-50/20)
s.bitir(BU+'ses.wav',muzik=-24.8,ort=ort,sus=.15)
