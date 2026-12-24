import sys,os
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from sesmot import *; from plan import *
s=Ses(SON,7); PAN={'nergis':0,'mert':-.3,'zeynep':.32,'ela':.04,'burak':-.32}
for k,t in CUE: a=k.split('-')[0]; s.soyle(SES+k+'.wav',t,1.,.3 if k=='mert-sonbir' else PAN[a],a=='nergis')
B=100
# kanca: hizlanan saat
for i in range(26): s.koy('e',s.tik(1. if i%2 else .86),.05+2.55*(1-(1-i/26)**.62),.10,(-.4,.4)[i%2])
def kanca(i,t):
    if i%4==0: s.koy('m',s.pizz(nn(['D2','D2','F2','E2'][(i//4)%4])),t,.8)
    for n,k in (('A4',0),('D5',3),('F5',6),('E5',8),('C#5',11),('A4',14)):
        if i%16==k: s.koy('m',s.marimba(nn(n)),t,.5,.15)
    if i%2==0: s.koy('m',s.calkala(),t,.12,.3)
s.ritim(0,2.8,B*1.15,kanca)
# gece: uykulu, sinsi marimba (re minor)
AK=[('D2',['F4','A4']),('B1',['F4','A4']),('G2',['F4','Bb4']),('A2',['E4','G4'])]; ME=[('A4',0),('D5',3),('C5',6),('A4',8),('G4',11),('F4',14),('F4',16),('A4',19),('G4',22),('E4',24),('F4',27),('E4',30),('G4',32),('Bb4',35),('A4',38),('G4',40),('F4',43),('D4',46),('E4',48),('G4',51),('F4',54),('E4',56),('C#4',59)]
def gece(i,t):
    b,ak=AK[(i//16)%4]
    if i%8==0: s.koy('m',s.pizz(nn(b)),t,.85,-.1)
    if i%8==5: s.koy('m',s.pizz(nn(b)+7),t,.40,-.1)
    if i%8==4: [s.koy('m',s.pizz(nn(n),.4,.6),t+j*.01,.30,.2) for j,n in enumerate(ak)]; s.koy('m',s.sinek(),t,.26,-.25)
    if i%4==2: s.koy('m',s.calkala(),t,.12,.35)
    for n,k in ME:
        if i%64==k: s.koy('m',s.marimba(nn(n)),t,.60,.12)
s.ritim(2.95,13.2,B,gece); s.ritim(17.75,24.1,B,gece)
def bitis(i,t):
    b,ak=[('F2',['A4','C5']),('C2',['G4','C5']),('D2',['F4','A4']),('Bb1',['F4','D5'])][(i//16)%4]
    if i%8==0: s.koy('m',s.pizz(nn(b)),t,.8,-.1)
    if i%8==4: [s.koy('m',s.pizz(nn(n),.4,.6),t+j*.01,.32,.2) for j,n in enumerate(ak)]; s.koy('m',s.sinek(),t,.28,-.25)
    if i%4==0: s.koy('m',s.marimba(nn(['C5','A4','F4','G4','E5','C5','G4','E4','F5','D5','A4','C5','D5','Bb4','F4','G4'][(i//4)%16])),t,.55,.1)
    if i%4==2: s.koy('m',s.calkala(),t,.12,.35)
s.ritim(24.2,SON,B,bitis)
# efektler
for t,f in ((.0,430),(.55,520),(.98,600)): s.koy('e',s.pop(f),t,.10)
for j in range(10): s.koy('e',s.pop(520+42*j),j*.045+.02,.045,(j-4.5)/6)
s.koy('e',s.boing(150,.5),1.95,.06); s.koy('e',s.vus(.35),2.80,.08)
for n,a,b,d,x,y,o in (('mert',3.02,6.35,-1,0,0,0),('zeynep',6.68,8.80,1,0,0,0),('burak',8.72,11.45,-1,0,0,0),('mert',11.45,13.10,1,0,0,0),('mert',15.42,99,-1,0,0,0)):
    s.koy('e',s.vus(.26,300,2600),a-.02,.07,d*.5); s.koy('e',s.boing(210,.35),a+.10,.045,d*.4)
    if b<20: s.koy('e',s.vus(.24,300,2400,-1),b-.22,.055,d*.5)
for n,a in DUS: s.koy('e',s.puf(),a+.14,.26 if n=='koli' else .17,.1); s.koy('e',s.adim(.8),a+.15,.12,.1); s.koy('e',s.vus(.16,500,2600),a,.05,.1)
for a,n in SAAT[1:]: [s.koy('e',s.tik(1.05),a+j*.05,.07,.0) for j in range(3)]; s.koy('e',s.can(81,.5),a+.02,.028)
for t in (3.28,5.26,6.93,8.98,11.73,13.40,15.68): s.koy('e',s.pop(520),t,.06)
for i in range(3): s.koy('e',s.tik(.9 if i%2 else 1.),14.98+i*.2,.03,-.3)
s.koy('e',s.boing(135,.6),16.95,.08); s.koy('e',s.can(93,.8),15.60,.025,-.3)
s.koy('e',s.vus(.55,200,1800),17.62,.08); s.koy('e',s.puf(),18.05,.10); s.koy('e',s.pop(560),18.02,.07); s.koy('e',s.pop(600),19.05,.06); s.koy('e',s.puf(),21.05,.16); s.koy('e',s.can(76,1.),21.07,.05); s.koy('e',s.vus(.3),24.05,.07)
s.koy('e',s.pop(500),24.32,.08); s.koy('e',s.pop(620),27.1,.07); s.koy('e',s.can(89,1.4),27.4,.035)
n=int(1.1*SR); t=np.arange(n)/SR
for a in (24.9,26.9): h=bant(s.r.standard_normal(n),160,620)*np.sin(np.pi*np.clip(t/1.1,0,1))**2*(.6+.4*np.sin(2*np.pi*24*t)); s.koy('e',h/np.abs(h).max(),a,.035,.1)   # hafif horlama
N=s.N; ort=alcak(s.r.standard_normal(N),220); ort=ort/np.sqrt(np.mean(ort**2))*10**(-50/20)
s.bitir(BU+'ses.wav',muzik=-25.,ort=ort)
