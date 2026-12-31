import sys,os
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from sesmot import *; from plan import *
BU=os.path.dirname(os.path.abspath(__file__))+'/'
s=Ses(SON,20); r=s.r
def bip(f=880,d=.085): L=int(d*SR); t=np.arange(L)/SR; y=np.sin(2*np.pi*f*t)+.18*np.sin(4*np.pi*f*t); return y*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.018)
def kalp(): L=int(.30*SR); t=np.arange(L)/SR; y=np.sin(2*np.pi*(46*t+1.3*(1-np.exp(-t/.03))))*np.exp(-t/.07); k=int(.15*SR); z=y.copy(); z[k:]+=.6*y[:L-k]; return z/np.abs(z).max()
def sivi(d=.30): L=int(d*SR); t=np.arange(L)/L; y=bant(r.standard_normal(L),220,1100)*np.sin(np.pi*t)**2*(1+.6*np.sin(2*np.pi*(9+14*t)*t)); return y/np.abs(y).max()
def damla(f=700): L=int(.10*SR); t=np.arange(L)/SR; y=np.sin(2*np.pi*(f*t+f*3.2*t*t))*np.exp(-t/.022); y[:40]*=np.linspace(0,1,40); return y/np.abs(y).max()   # yakalanan ışık: ıslak "blup"
def salter(): L=int(.05*SR); t=np.arange(L)/SR; y=bant(r.standard_normal(L),1600,7000)*np.exp(-t/.004)+.7*np.sin(2*np.pi*320*t)*np.exp(-t/.010); return y/np.abs(y).max()
def ugultu(f,d): L=int(d*SR); t=np.arange(L)/SR; y=(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.503*t)+.25*np.sin(2*np.pi*f*3.01*t))*(1+.25*np.sin(2*np.pi*6*t)); return y*np.minimum(1,t/.06)*np.minimum(1,(d-t)/.12)/1.75
for a in ATIMLAR:
    if a<C[1]-.2 or a>=C[5]: s.koy('e',bip(932 if a>=C[5] else 784),a,.17)
    if C[1]-.2<=a<C[5]: s.koy('e',kalp(),a,.62 if a>=C[4] else .40); s.koy('e',sivi(),a+.03,.13 if a>=C[4] else .09,-.2)
s.koy('e',salter(),.02,.22); s.koy('e',s.vus(.5,180,3600),2.02,.30); s.koy('e',s.puf(),2.47,.34); s.koy('e',sivi(.55),2.5,.22)
for t,f in ((C[2]+.30,196),(C[3]+.30,392)): s.koy('e',salter(),t,.30); s.koy('e',ugultu(f,2.9),t,.055)
for j in range(8): s.koy('e',salter(),C[4]+.30*j,.13,(-.35,.35)[j%2]); s.koy('e',ugultu((196,392)[j%2],.28),C[4]+.30*j,.05)
son=-1
for ts,T,x,c in FOTON:
    if c and c[1]-son>.075: s.koy('e',damla((520 if T=='kir' else 820)*(1+.10*r.uniform(-1,1))),c[1],.20,(x-620)/90); son=c[1]
for t in (C[1]+.25,C[2]+.05,C[2]+.75,C[3]+.05,C[3]+.75,C[4]+.10): s.koy('e',s.pop(520),t,.07)
s.koy('e',s.vus(.30,3200,400),C[5]-.22,.20); s.koy('e',s.can(88,1.6),C[5]+.37,.10); s.koy('e',s.can(95,1.6),C[5]+.47,.08); s.koy('e',salter(),SON-.30,.20)
AK=[('A2',['C4','E4','A4']),('F2',['C4','F4','A4']),('C3',['C4','E4','G4']),('G2',['B3','D4','G4'])]
def alt(i,t):                       # hafif, meraklı döngü; başı ve sonu bağlanır
    b,ak=AK[(i//16)%4]
    if i%8==0: s.koy('m',s.pizz(nn(b)),t,.8,-.1); s.koy('m',s.tek(),t,.45)
    if i%4==2: s.koy('m',s.marimba(nn(ak[(i//4)%3])+12),t,.42,.2)
    if i%2==0: s.koy('m',s.calkala(),t,.12,.35)
s.ritim(0,SON,150,alt)
ort=alcak(r.standard_normal(s.N),180); ort=ort/np.sqrt(np.mean(ort**2))*10**(-46/20)
s.bitir(BU+'ses.wav',muzik=-27.5,ort=ort,sus=.05)
