# 7 Ocak · "Bu ışık parmağında ne arıyor?" : zamanlar, hücre akışı, ışık tanecikleri (film ve ses aynı yerden okur)
import math,random
SON=17.2; C=[0,2.5,5.0,8.4,11.8,14.2,SON]; ATIM=.80
ATIMLAR=[.12+ATIM*i for i in range(int(SON/ATIM)+1) if .12+ATIM*i<SON-.15]
def nabiz(t):                       # 0..1: hızlı genişler, yavaş iner
    u=(t-.12)%ATIM; return (min(1,u/.09))**1*math.exp(-max(0,u-.09)/.20) if t>=.12 else 0.
_v=[0.]
for i in range(int(SON*120)+240): _v.append(_v[-1]+(95+260*nabiz(i/120))/120)
def yol_s(t): return _v[max(0,min(len(_v)-1,int(t*120)))]
ARA=128; DES='OKOOKOKO'
def hucreler(t):                    # (kimlik, tür, damar boyunca yer)
    s=yol_s(t); k0=int(s//ARA)
    for j in range(-1,12): i=k0-j+12; x=s-(i-12)*ARA-150; yield i,DES[i%8],x
ISIN=620; UST=770; DAM=1158; ALT=1318; HIZ=900
def yayin(): 
    r=random.Random(5); L=[]
    for tur,a,b,n in (('kir',C[2]+.35,C[3]-.45,.085),('kiz',C[3]+.35,C[4]-.45,.085),('iki',C[4]+.1,C[5]-.5,.075)):
        t=a; k=0
        while t<b:
            T=tur if tur!='iki' else ('kir','kiz')[int((t-a)/.30)%2]; x=ISIN+r.uniform(-40,40); v=t+(DAM-UST)/HIZ; tut=None
            for i,h,hx in hucreler(v):
                if abs(hx-x)<58 and r.random()<(.95 if (T=='kir')==(h=='K') else .06): tut=(i,v)
            L.append((t,T,x,tut)); t+=n; k+=1
    return L
FOTON=yayin()
