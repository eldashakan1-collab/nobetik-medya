import sys,os
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from sesmot import *; from plan import *
s=Ses(SON); PAN={'nergis':0,'mert':-.35,'zeynep':-.12,'ela':.14,'burak':.35}
for k,t in CUE: a=k.split('-')[0]; s.soyle(SES+k+'.wav',t,1.,PAN[a],a=='nergis')
B=116; q=60/B
# --- muzik 1: sinsi pizzicato (la minor)
BAS=['A2','E3','A2','E3','D3','A3','E3','G#3']; MEL=[('E5',0),('D#5',3),('E5',4),('C5',6),('A4',8),('B4',12),('G#4',14),('E5',16),('F5',19),('E5',20),('D5',22),('C5',24),('B4',28),('A4',30)]
def sinsi(i,t):
    if i%2==0: s.koy('m',s.pizz(nn(BAS[(i//2)%8])),t,.80 if i%4==0 else .5,-.15)
    for n,k in MEL:
        if i%32==k: s.koy('m',s.pizz(nn(n),.5,.8),t,.62,.2)
    if i%4==2: s.koy('m',s.calkala(),t,.16,.3)
    if i%8==4: s.koy('m',s.sinek(),t,.30,-.2)
s.ritim(0.0,2.24,B,sinsi); s.ritim(3.05,8.9,B,sinsi)
# --- telasli bolum: iki kat hizli
def telas(i,t):
    n=['A2','A2','C3','A2','D3','A2','E3','D#3'][(i//2)%8]
    if i%2==0: s.koy('m',s.pizz(nn(n)),t,.75,-.15); s.koy('m',s.calkala(),t,.14,.3)
    s.koy('m',s.pizz(nn(['A4','C5','E5','C5','A4','C5','D#5','C5'][i%8]),.3,.9),t,.36,.2)
    if i%8==4: s.koy('m',s.sinek(),t,.36,-.2)
s.ritim(9.35,12.0,B*1.16,telas)
def tikirti(i,t):
    if i%4==0: s.koy('m',s.pizz(nn(['A2','G#2','G2','F#2'][(i//4)%4])),t,.7)
s.ritim(12.05,14.5,B*.92,tikirti)
# --- donus: sicak, do major
AK=[('C3',['E4','G4','C5']),('A2',['E4','A4','C5']),('F2',['F4','A4','C5']),('G2',['D4','G4','B4'])]; ME=[('G4',0),('C5',2),('E5',4),('D5',6),('C5',8),('E5',12),('A5',16),('G5',18),('E5',20),('C5',24),('D5',26),('E5',28),('F5',32),('E5',34),('C5',36),('A4',40),('C5',44),('G5',48),('F5',50),('D5',52),('B4',56),('C5',60)]
def mutlu(i,t,yog=1.):
    b,ak=AK[(i//16)%4]
    if i%8==0: s.koy('m',s.pizz(nn(b)),t,.85,-.1); s.koy('m',s.tek(),t,.40)
    if i%8==6: s.koy('m',s.pizz(nn(b)+7),t,.45,-.1)
    if i%8==4: [s.koy('m',s.pizz(nn(n),.4,.7),t+j*.008,.34,.15) for j,n in enumerate(ak)]; s.koy('m',s.sinek(),t,.34,-.25)
    if i%2==0: s.koy('m',s.calkala(),t,.15 if i%4 else .10,.35)
    if i%4==0: s.koy('m',s.zil(),t,.10,.4)
    for n,k in ME:
        if i%64==k: s.koy('m',s.marimba(nn(n)),t,.66,.12)
s.ritim(17.78,SON,B,mutlu)
# --- efektler
for n,t in KAC.items(): s.koy('e',s.vus(.30),t-.08,.13,PAN[n]*2); s.koy('e',s.puf(),t+.02,.15,PAN[n]*2)
s.koy('e',s.boing(120,.5),2.62,.07)
for t,f in ((.0,430),(.62,520),(1.02,620)): s.koy('e',s.pop(f),t,.10)
s.koy('e',s.vus(.42,200,2200),2.98,.09); s.koy('e',s.pop(440),3.30,.07); s.koy('e',s.vus(.5,220,2600),5.40,.08); s.koy('e',s.can(88,1.2),5.62,.07); s.koy('e',s.pop(620),5.60,.08); s.koy('e',s.can(83,1.0),6.25,.04)
s.koy('e',s.pop(500),7.16,.08)
s.koy('e',s.telefon(.5),9.30,.028,-.4)
for k,t in (('mert',9.33),('zeynep',10.08),('ela',11.06),('burak',12.04)): s.koy('e',s.pop(560),t,.07,PAN[k])
for n,t in KAC2.items(): s.koy('e',s.vus(.32),t-.10,.16,PAN[n]*2); s.koy('e',s.puf(),t+.02,.17,PAN[n]*2)
for i in range(7): s.koy('e',s.adim(1+.1*(i%2)),13.10+i*.19,.05*(1-.07*i),.3+.09*i)
for i in range(6): s.koy('e',s.tik(1. if i%2==0 else .86),14.75+i*.5,.085 if i<2 else .05,-.45)
s.koy('e',s.fircir(1.2),14.7,.010,.5); s.koy('e',s.pop(480),15.98,.08); s.koy('e',s.boing(210,.4),KAV,.08); s.koy('e',s.can(79,.8),KAV+.06,.03)
for n,t in CIK.items(): s.koy('e',s.boing({'ela':240,'burak':180,'zeynep':260,'mert':205}[n],.42),t,.085,PAN[n]); s.koy('e',s.vus(.22,400,2400),t-.05,.05,PAN[n])
s.koy('e',s.vus(.25),PASTA-.22,.08,.4); s.koy('e',s.pop(420),PASTA,.10); s.koy('e',s.can(91,1.),PASTA+.08,.05)
for n,t in SAPKA.items(): s.koy('e',s.pop(640),t,.08,PAN[n])
s.koy('e',s.puf(),KONF,.18); s.koy('e',s.horn(.6),KONF+.08,.045,.2); s.koy('e',s.simli(22,1.6),KONF+.05,.07)
s.koy('e',s.pop(500),23.46,.07); s.koy('e',s.vus(.3),24.78,.09)
for j in range(4): s.koy('e',s.pop(480+90*j),24.90+j*.17,.12,(-.3,.3,-.3,.3)[j]); s.koy('e',s.can((84,88,91,96)[j],.8),24.92+j*.17,.04)
s.koy('e',s.vus(.3),26.27,.07); s.koy('e',s.pop(500),26.48,.08); s.koy('e',s.pop(620),28.7,.07); s.koy('e',s.can(96,1.4),29.0,.035)
s.bitir(BU+'ses.wav',muzik=-24.5)
