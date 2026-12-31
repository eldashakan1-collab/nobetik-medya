# "Bu ışık parmağında ne arıyor?" (konuşmasız, döngülü) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
E=BU+'e/'; D={k:oku(E+'dis-'+k+'.png')[...,:3] for k in('kapali','acik','98')}; KES=oku(E+'kesit.png')[...,:3]; DM=premul(oku(E+'damar.png'))
S={k:Sprite(BU+'yazi/'+k+'.png') for k in 'k1 ic kir kir2 kiz kiz2 nab son'.split()}
HC={'O':Sprite(E+'oksi.png'),'K':Sprite(E+'koyu.png')}
Y=[(-200+860*i/300,1158.) for i in range(300)]
for i in range(121):
    t=i/120; P=((660,1158),(850,1158),(905,1050),(850,905)); Y.append(tuple((1-t)**3*P[0][k]+3*(1-t)**2*t*P[1][k]+3*(1-t)*t*t*P[2][k]+t**3*P[3][k] for k in(0,1)))
Y=np.array(Y); YS=np.r_[0,np.cumsum(np.hypot(*np.diff(Y,axis=0).T))]-200; YSON=YS[-1]
RK={'kir':(40,45,255),'kiz':(255,90,175)}
def ekle(im,x,y,rx,ry,renk,g):        # yumuşak ışık (toplamalı)
    if g<=.01: return
    x0,x1,y0,y1=int(max(0,x-3*rx)),int(min(W,x+3*rx)),int(max(0,y-3*ry)),int(min(H,y+3*ry))
    if x1<=x0 or y1<=y0: return
    gx=np.exp(-((np.arange(x0,x1)-x)/rx)**2); gy=np.exp(-((np.arange(y0,y1)-y)/ry)**2); m=(gy[:,None]*gx[None,:]*g)[...,None]*np.float32(renk); im[y0:y1,x0:x1]=np.clip(im[y0:y1,x0:x1]+m,0,255).astype(np.uint8)
def sutun(im,km,y0,y1,renk,g,gen=44):
    a,b,q=km.nok(ISIN,y0); _,c,_=km.nok(ISIN,y1); rx=gen*q; x0,x1=int(max(0,a-2.6*rx)),int(min(W,a+2.6*rx)); b,c=int(max(0,b)),int(min(H,c))
    if g<=.01 or c<=b: return
    gx=np.exp(-((np.arange(x0,x1)-a)/rx)**4); m=np.repeat((gx*g)[None,:,None],c-b,0)*np.float32(renk); im[b:c,x0:x1]=np.clip(im[b:c,x0:x1]+m,0,255).astype(np.uint8)
def dis(t,km,sonda):
    p=nabiz(t); g=.30+.70*p
    if sonda and t<SON-.30: im=cv2.addWeighted(D['98'],.55+.45*p,D['kapali'],.45-.45*p,0); 
    else: im=cv2.addWeighted(D['acik'],g,D['kapali'],1-g,0)
    if sonda and t<SON-.30:            # ekran hep parlak kalsın
        im[600:900,:]=np.maximum(im[600:900,:],0); im[690:870,250:1160]=D['98'][690:870,250:1160]
    return zemin(im,km,1.)
def ic(t,km):
    im=zemin(KES,km,1.); p=nabiz(t); sy=1+.10*p; q=km.z
    M=np.float32([[q,0,540-q*648-km.X],[0,q*sy,960-km.Y+q*(DAM-960)-q*sy*(DAM+192)]]); d=cv2.warpAffine(DM,M,(W,H),flags=cv2.INTER_LINEAR); bas(im,(0,0,d))
    tut={}
    for ts,T,x,c in FOTON:
        if c and 0<=t-c[1]<.45: tut[c[0]]=(T,max(tut.get(c[0],(T,0))[1],1-(t-c[1])/.45))
    kap={'kir':0.,'kiz':0.}
    for i,h,s in hucreler(t):
        if s<-190 or s>YSON-8: continue
        k=int(np.searchsorted(YS,s)); k=min(k,len(Y)-1); f=min(1,(YSON-s)/330); o=.62*(.30+.70*f); x,y=Y[k]; y+=17*math.sin(i*2.4)*f*sy
        T=tut.get(i); X_,Y_,_=km.nok(x,y); 
        yakin=math.exp(-((x-ISIN)/62)**4); kap['kir' if h=='K' else 'kiz']=max(kap['kir' if h=='K' else 'kiz'],yakin)
        k=HC[h].katman(X_,Y_,o*q*(1+(.12*T[1] if T else 0)),rot=22*math.sin(i*1.7+t*1.6)); golge(im,k,3,8,8,.5); bas(im,k,min(1,f*2.2))
        if T: ekle(im,X_,Y_,62*q,62*q,RK[T[0]],.75*T[1])
    # ışık
    for T,a,b in (('kir',C[2]+.30,C[3]-.10),('kiz',C[3]+.30,C[4]-.10),('kir',C[4],C[5]),('kiz',C[4],C[5])):
        if not a<=t<b: continue
        g=min(1,(t-a)/.12)*min(1,(b-t)/.15)
        if a==C[4]: g*=1 if ('kir','kiz')[int((t-a)/.30)%2]==T else 0
        gec=1-.86*kap[T]; sutun(im,km,UST-14,DAM,RK[T],.42*g); sutun(im,km,DAM,ALT,RK[T],.42*g*gec); x,y,q_=km.nok(ISIN,UST-22); ekle(im,x,y,75*q_,34*q_,RK[T],1.0*g); x,y,_=km.nok(ISIN,ALT+16); ekle(im,x,y,95*q_,30*q_,RK[T],1.0*g*gec)
    for ts,T,x,c in FOTON:
        u=t-ts; y=UST+HIZ*u
        if u<0 or y>(DAM-20 if c else ALT): continue
        X_,Y_,q_=km.nok(x,y); ekle(im,X_,Y_,11*q_,24*q_,(255,255,255),.85); ekle(im,X_,Y_,22*q_,40*q_,RK[T],.6)
    return im
def yz(im,t,ad,a,b,x,y,o=1.): return pop(S[ad],im,t-a,x,y,o,cik=b-a-.14 if b else None) if a<=t<(b or 99) else im
def kare(i):
    t=i/FPS; TX,TY=634,1075
    def yak(z,q=1.): return Kam(z,(z-1)*(TX-540)*q,(z-1)*(TY-960)*q-185)
    if t<C[1]:
        z=1+.05*t/C[1]+1.5*ei((t-2.05)/.45); im=dis(t,yak(z),False); 
        im=yz(im,t+.30,'k1',0,2.42,540,455)
        if t>2.25: im=cv2.addWeighted(im,1-(t-2.25)/.25*.75,np.full_like(im,(30,30,235)),(t-2.25)/.25*.75,0)
    elif t<C[5]:
        u=t-C[1]; z=1.02+.55*(1-eo(u/.55)); X,Y0=(z-1)*80,(z-1)*200
        if t>=C[4]: v=eio((t-C[4])/.5); z=1.02+.34*v+.03*nabiz(t); X=(z-1)*(ISIN-540); Y0=(z-1)*(DAM-960)-40*v
        elif t>=C[2]: z=1.02+.04*((t-C[2])/(C[4]-C[2])); X,Y0=(z-1)*80,(z-1)*200
        im=ic(t,Kam(z,X,Y0-(130 if t<C[4] else 130+20*v)))
        if u<.22: im=cv2.addWeighted(im,1-(1-u/.22)*.75,np.full_like(im,(30,30,235)),(1-u/.22)*.75,0)
        im=yz(im,t,'ic',C[1]+.25,C[2],540,420)
        im=yz(im,t,'kir',C[2]+.05,C[3],540,310); im=yz(im,t,'kir2',C[2]+.75,C[3],540,480,.94)
        im=yz(im,t,'kiz',C[3]+.05,C[4],540,310); im=yz(im,t,'kiz2',C[3]+.75,C[4],540,480,.94)
        im=yz(im,t,'nab',C[4]+.10,C[5],540,400)
        if t>C[5]-.16: im=cv2.addWeighted(im,1-(t-C[5]+.16)/.16*.7,np.full_like(im,(255,240,225)),(t-C[5]+.16)/.16*.7,0)
    else:
        u=t-C[5]; im=dis(t,yak(1+.32*(1-eo(u/.6))),True)
        if u<.18: im=cv2.addWeighted(im,1-(1-u/.18)*.7,np.full_like(im,(255,240,225)),(1-u/.18)*.7,0)
        im=yz(im,t,'son',C[5]+.35,SON-.02,540,430); im=logo(im,min(1,(u-.6)/.3)*min(1,(SON-.1-t)/.2),1590)
    return gren(vinyet(im,.20),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
