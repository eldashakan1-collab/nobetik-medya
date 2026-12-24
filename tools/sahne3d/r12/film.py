# Sorumlunun Masasi · Kimse itiraz etmedi (23 Ocak 2027) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P2=BU+'../p2/'; E=BU+'../e2/'; E1=BU+'../e1/'; E12=BU+'e/'; Yz=BU+'yazi/'
SD=plaka(P2+'sabah-duvar.png'); SB=plaka(P2+'sabah-duvar.png',bul=11); ST=Plaka(P2+'sabah-tezgah.png')
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 n1 n2 n3 b1 b2 b3 b4 s0 k1 k2'.split()}
N={k:Sprite(E+k+'.png') for k in 'pano cay'.split()}; SA={z:Sprite(E12+'saat-'+z+'.png') for _,z in SAAT}; DU=[Sprite(E1+f'duman{i}.png') for i in (1,2)]
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1)
    if a!='nergis': AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
def agz(n,i): return AGZ.get(n,{}).get(i,0)
SK=dict(kaz=(.95,1.,1.03)); FZ={'zeynep':.3,'mert':1.6,'ela':.9,'burak':2.4}
K={n:Kukla(n+'-ana',.40,isle=yorgun(n,0),agiz=yorgun_agiz(n,0),faz=FZ[n],**SK) for n in FZ}
def koy(im,Kk,t,x,y,o,c=1,g=(50,30,34,.32),**kw):
    es=kw.pop('es',(1,1)); kw['yaw']=kw.get('yaw',0)*c; k=Kk.katman(t,x,y,o,es=(es[0]*c,es[1]),**kw); golge(im,k,*g); return bas(im,k)
def spr(im,sp,x,y,o,**kw): k=sp.katman(x,y,o,**kw); golge(im,k,10,16,18,.40); return bas(im,k)
YER=[150,420,690,935]; SIRA=['mert','zeynep','ela','burak']
def kisiler(im,km,t,i,nese=0.,one=0.):
    for j in [1,0,3,2]:
        n=SIRA[j]; g=eo((t-GIR[n])/.30)
        if g<=0: continue
        dy=-40*one if n=='mert' else 0; ol=.40*(1+.10*one) if n=='mert' else .40
        x,y,q=km.nok(YER[j]+(-420 if j<2 else 420)*(1-g)+(60*one if n=='mert' else 0),1560+dy+18*abs(math.sin(t*9+j))*nese)
        c=1 if j<2 else -1
        ya,pi=bakis(t+j*.3,((0,.5,0),(3.0,.8,0),(7.6,.3,-.05),(9.2,.6,.05),(12.0,.7,0)))
        if n=='mert' and t>11.9: ya,pi=.9,.05
        koy(im,K[n],t,x,y,ol*q,c,yaw=ya,pit=pi,goz=2 if (nese>.5 and n!='mert') else kirpma(t,(1.3+j*.9,4.4+j*.7,8.8+j*.5,14.2+j*.4)),agz=agz(n,i),egim=1.5*math.sin(t*9)*(agz(n,i)>0)+2*nese*math.sin(t*6+j))
def masa(im,km,t,saat=True):
    ST.ciz(im,km,1.05); x,y,q=km.nok(540,1610,1.05); spr(im,N['pano'],x,y,.62*q,rot=-4+2*math.sin(t*1.1)); x,y,q=km.nok(880,1585,1.05); k=N['cay'].katman(x,y,.55*q,kok=(.5,.93)); golge(im,k,10,10,10,.36); bas(im,k)
    if saat:
        z='0900'
        for a,s_ in SAAT:
            if t>=a: z=s_
        sk=1+.08*math.exp(-max(0,t-[a for a,s_ in SAAT if s_==z][0])*8)
        x,y,q=km.nok(540,300,1.0); k=SA[z].katman(x,y,.62*q*sk); golge(im,k,10,14,12,.36); bas(im,k)
def kanca(t,i):
    km=Kam(1.14-.08*eio(t/2.4),0,-30*(1-eio(t/2.4))); im=zemin(SD,km,.8)
    ST.ciz(im,km,1.05); v=yay(min(1,t/.45),1.6,1.4) if t<.45 else 1; x,y,q=km.nok(540,1560-500*(1-eo(min(1,t/.35))),1.05); spr(im,N['pano'],x,y,.95*q*v,rot=-6+3*math.sin(t*2))
    im=cizgiler(im,t-.05,540,1300,1,ser=2)
    im=pop(S['seri'],im,t+1,540,226,.94); im=pop(S['h1'],im,t+.30,540,400,1.0,faz=0); return pop(S['h2'],im,t+.12,540,600,1.0,faz=1)
def gelir(t,i):
    km=Kam(1.06-.03*eio((t-2.4)/4),0,0); im=zemin(SD,km,.8); kisiler(im,km,t,i); masa(im,km,t)
    for n,x in (('mert',150),('zeynep',420),('ela',690),('burak',935)): im=dumanla(im,DU,t-GIR[n],x,1450,.38,int(x))
    for (b,c,n,x) in ((3.4,5.2,'b1',420),(4.5,6.0,'b2',660),(5.8,7.5,'b3',820)): im=pop(S[n],im,t-b,x,620,1.05,cik=c-b)
    return im
def bekle(t,i):
    km=Kam(1.04+.04*eio((t-7.6)/4),0,0); im=zemin(SD,km,.8); kisiler(im,km,t,i); masa(im,km,t)
    im=pop(S['n1'],im,t-7.7,540,520,1.0,cik=1.45); im=pop(S['n2'],im,t-9.25,540,520,1.0,cik=1.0); im=pop(S['s0'],im,t-9.3,540,720,1.0,cik=.95)
    return pop(S['n3'],im,t-10.3,540,520,1.05)
def punch(t,i):
    a=t-11.9; km=Kam(1.06+.04*eio(a/.5),-40*eio(a/.5),0); im=zemin(SD,km,.8); one=eo(a/.35); n_=eo((t-14.9)/.3)
    kisiler(im,km,t,i,nese=n_,one=one); masa(im,km,t,False)
    return pop(S['b4'],im,t-12.0,520,600,1.1)
def bitis(t,i):
    a=t-15.6; km=Kam(1.03+.03*a/3,0,-60); im=zemin(SB,km,.8); ST.ciz(im,km,1.05); x,y,q=km.nok(540,1560,1.05); spr(im,N['pano'],x,y,.95*q,rot=-6+3*math.sin(t*2))
    im=pop(S['k1'],im,t-15.7,540,470,.96); im=pop(S['k2'],im,t-16.9,540,1628,.92); return logo(im,eo((t-17.2)/.35),1712)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6); im=(kanca,gelir,bekle,punch,bitis)[s](t,i); return gren(vinyet(im,.28),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
