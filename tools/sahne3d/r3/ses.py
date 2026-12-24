import sys,os
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from sesmot import *; from plan import *
s=Ses(SON,9); PAN={'nergis':0,'mert':-.05,'zeynep':-.3,'ela':.2,'burak':.32}
for k,t in CUE: a=k.split('-')[0]; s.soyle(SES+k+'.wav',t,1.,{'mert-hikaye':-.3,'zeynep-biliyoruz':.32}.get(k,PAN[a]),a=='nergis')
# kanca: kosma adimlari + gergin yayli
def yanki(y,n=3,ara=.09,g=.42): o=np.zeros(len(y)+int(n*ara*SR)); [o.__setitem__(slice(int(j*ara*SR),int(j*ara*SR)+len(y)),o[int(j*ara*SR):int(j*ara*SR)+len(y)]+y*g**j) for j in range(n+1) if int(j*ara*SR)+len(y)<=len(o)]; return o
for j in range(9): s.koy('e',yanki(s.adim(1.1 if j%2 else .92)),.02+j*(1/2.9),.17*(1+.05*j),(-.18,.18)[j%2])
B=130
def gergin(i,t):
    s.koy('m',s.pizz(nn(['D3','D3','F3','D3','D#3','D3','C#3','D3'][i%8]),.3,.9),t,.55 if i%4 else .8,-.1)
    if i%8==0: s.koy('m',s.pizz(nn('D2')),t,.9); s.koy('m',s.tek(),t,.8)
    for n,k in (('A4',0),('Bb4',6),('C5',12),('C#5',18),('D5',22)):
        if i%32==k: s.koy('m',s.marimba(nn(n)),t,.62,.15)
    if i%2==1: s.koy('m',s.calkala(),t,.14,.3)
s.ritim(0,3.0,B,gergin)
s.koy('e',s.vus(.55,250,4200),2.68,.17)
# geri sarma
n=int(.42*SR); t=np.arange(n)/SR; g=np.sin(2*np.pi*np.cumsum(900+2600*(t/.42)**2+500*np.sin(2*np.pi*17*t))/SR)*np.linspace(.2,1,n)*np.minimum(1,(.42-t)/.03); s.koy('e',g,3.12,.035)
AK=[('D2',['F4','A4']),('B1',['F4','A4']),('G2',['F4','Bb4']),('A2',['E4','G4'])]
def sakin(i,t):
    b,ak=AK[(i//16)%4]
    if i%8==0: s.koy('m',s.pizz(nn(b)),t,.8,-.1)
    if i%8==4: [s.koy('m',s.pizz(nn(n),.4,.6),t+j*.01,.28,.2) for j,n in enumerate(ak)]; s.koy('m',s.sinek(),t,.24,-.25)
    for n,k in (('A4',0),('D5',4),('F5',10),('E5',16),('C5',20),('A4',26),('Bb4',32),('D5',36),('G4',42),('A4',48),('C#5',54)):
        if i%64==k: s.koy('m',s.marimba(nn(n)),t,.52,.12)
s.ritim(3.6,9.3,100,sakin)
# bekleyis: kalp atisi, tik tak, derin ses
for j in range(4): s.koy('e',s.tek(),9.55+j*.58,.24); s.koy('e',s.tek(),9.55+j*.58+.17,.15)
for j in range(9): s.koy('e',s.tik(1. if j%2 else .86),9.48+j*.25,.075,(-.35,.35)[j%2])
n=int(2.4*SR); t=np.arange(n)/SR; d=(np.sin(2*np.pi*73.4*t)+.5*np.sin(2*np.pi*77.8*t)+.3*np.sin(2*np.pi*146.8*t))*np.linspace(.2,1,n)*np.minimum(1,(2.4-t)/.06); s.koy('e',d,9.38,.045); s.koy('e',s.vus(1.0,200,3600),10.80,.10)
# cikis
s.koy('e',s.puf(),PAT,.34); s.koy('e',s.vus(.3,400,4200),PAT-.12,.14); s.koy('e',s.horn(.62),12.04,.05,.25); s.koy('e',s.simli(26,1.8),12.0,.08); [s.koy('e',s.boing(220+30*j,.35),12.05+j*.66,.04,(-.3,.3)[j%2]) for j in range(4)]
AK2=[('C3',['E4','G4','C5']),('A2',['E4','A4','C5']),('F2',['F4','A4','C5']),('G2',['D4','G4','B4'])]; ME=[('G4',0),('C5',2),('E5',4),('G5',6),('E5',8),('C5',12),('A5',16),('G5',18),('E5',20),('C5',24),('D5',26),('E5',28),('F5',32),('A5',34),('F5',36),('C5',40),('F5',44),('G5',48),('B5',50),('G5',52),('D5',56),('G5',60)]
def mutlu(i,t):
    b,ak=AK2[(i//16)%4]
    if i%8==0: s.koy('m',s.pizz(nn(b)),t,.85,-.1); s.koy('m',s.tek(),t,.40)
    if i%8==6: s.koy('m',s.pizz(nn(b)+7),t,.45,-.1)
    if i%8==4: [s.koy('m',s.pizz(nn(n),.4,.7),t+j*.008,.34,.15) for j,n in enumerate(ak)]; s.koy('m',s.sinek(),t,.34,-.25)
    if i%2==0: s.koy('m',s.calkala(),t,.15 if i%4 else .10,.35)
    for n,k in ME:
        if i%64==k: s.koy('m',s.marimba(nn(n)),t,.62,.12)
s.ritim(11.98,16.6,120,mutlu); s.ritim(28.85,SON,116,mutlu)
# ayni ezgi, her anlatista biraz daha yorgun
def ezgi(t0,bpm,ton,g):
    d=60/bpm/2
    for j,n in enumerate(('G4','C5','E5','G5','E5','C5')): s.koy('m',s.marimba(nn(n)+ton),t0+j*d,.62*g,.12)
    for j,n in enumerate(('C3','G3','C3')): s.koy('m',s.pizz(nn(n)+ton),t0+j*2*d,.75*g,-.1)
ezgi(16.8,150,0,1.); ezgi(18.38,132,-2,.95); ezgi(19.96,112,-4,.9)
def yorgun(i,t):
    if i%8==0: s.koy('m',s.pizz(nn(['A2','G2','F2','E2'][(i//8)%4])),t,.8,-.1)
    if i%8==4: s.koy('m',s.pizz(nn(['C4','B3','A3','G#3'][(i//8)%4]),.4,.5),t,.42,.15)
    if i%16 in(0,6,12): s.koy('m',s.marimba(nn(['E4','D4','C4','B3'][(i//16)%4])),t,.42,.12)
s.ritim(21.5,26.0,84,yorgun)
for t in (18.33,19.91): s.koy('e',s.vus(.22,300,2600),t-.10,.09)
for t,f in ((16.75,480),(18.33,520),(19.91,560)): s.koy('e',s.pop(f),t,.09)
for j in range(5): s.koy('e',s.tik(1.+.05*j),22.72+j*.11,.06)
s.koy('e',s.puf(),23.28,.20); s.koy('e',s.can(88,1.2),23.30,.06); s.koy('e',s.boing(130,.6),25.55,.06)
# sabah
r=s.r; n=int(.16*SR); t=np.arange(n)/SR
for j in range(9): f=r.uniform(3000,4300); c=np.sin(2*np.pi*np.cumsum(f+900*np.sin(2*np.pi*r.uniform(9,16)*t))/SR)*np.sin(np.pi*t/.16)**1.5; s.koy('e',c,26.2+j*.27+r.uniform(0,.1),.016,r.uniform(-.6,.6))
s.koy('m',s.can(76,1.6),26.12,.35); s.koy('m',s.can(79,1.6),26.32,.30); s.koy('m',s.can(84,1.8),26.52,.30); s.koy('e',s.boing(150,.55),28.35,.07); s.koy('e',s.vus(.3),28.72,.07)
for t in (4.70,6.70,7.44,14.70,24.66,26.42): s.koy('e',s.pop(520),t,.06)
s.koy('e',s.pop(620),12.02,.12); s.koy('e',s.pop(500),29.02,.08); s.koy('e',s.boing(230,.4),29.2,.07,.35); s.koy('e',s.simli(10,.8),29.25,.04,.0) if False else s.koy('e',s.can(91,1.2),29.3,.05,.35); s.koy('e',s.pop(620),31.4,.07); s.koy('e',s.can(96,1.4),31.7,.035)
ort=alcak(s.r.standard_normal(s.N),240); ort=ort/np.sqrt(np.mean(ort**2))*10**(-50/20)
s.bitir(BU+'ses.wav',muzik=-24.8,ort=ort)
