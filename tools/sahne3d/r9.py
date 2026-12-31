# 9 Ocak: yazilari 3D uretip ayni yere yerlestir
# python3 r9.py json -> blender: yazi3d.py r9/yazi.json r9/ham -> python3 r9.py yerles -> r9/yazi/* ile r9/ham/{seri,h1,h2,h3}.png dosyalarini reels/kaynak/kimse-gormeden-1/yazi/ icine kopyala
import json,sys,os,cv2,numpy as np
BU=os.path.dirname(os.path.abspath(__file__))+'/'; R=BU+'r9/'; os.makedirs(R+'yazi',exist_ok=True); W,H=1080,1920
W_,Y_,M_='#FFFFFF','#FFC72E','#8CC2FF'; ys={'#FFFFFF':'#46507A','#FFC72E':'#A83A00','#8CC2FF':'#1D3FA8'}
A={'z1a':['Zeynep’in kahkahasını'],'z2a':['Masada soğuyan','çayını…'],'m1a':['Mert’in şakalarını'],'m2a':['Nöbet bitince','yazdığı notları…'],'b1a':['Burak’a'],'b2a':['O gün ilk kez','oturduğunu…'],'e1a':['Ela’nın gülümsemesini'],'e2a':['Çıkmadan önce','her odaya yeniden','baktığını…']}
B={'z1b':('herkes duyar.',Y_),'z2b':('kimse görmez.',M_),'m1b':('herkes anlatır.',Y_),'m2b':('kimse görmez.',M_),'b1b':('herkes yaslanır.',Y_),'b2b':('kimse görmez.',M_),'e1b':('herkes bilir.',Y_),'e2b':('kimse bilmez.',M_)}
if sys.argv[1]=='json':
    J=[]
    for k,L in A.items(): J.append({'ad':k,'satir':[[t,1.0,W_,ys[W_]] for t in L],'en':{'z1a':800,'m1a':650,'b1a':290,'e1a':820}.get(k,{'z2a':580,'m2a':600,'b2a':520,'e2a':660}.get(k)),'font':'Fraunces-Italic','kal':.09,'sik':.99,'isik':.3,'egim':[-12,-2,0],'aralik':1.05,'hiza':'sol'})
    for k,(t,c) in B.items(): J.append({'ad':k,'satir':[[t,1.0,c,ys[c]]],'en':{'z1b':800,'m1b':830,'b1b':900,'e1b':690}.get(k,860),'kal':.15,'isik':.3,'egim':[-12,-2,0]})
    J+=[{'ad':'seri','balon':['Kimse Görmeden'],'renk':'#FFFFFF','zemin':'#16204D','kuyruk':'yok','en':310,'isik':.25,'egim':[-4,0,0]},
        {'ad':'h1','satir':[['Bu 4 hemşire',1.0,W_,'#33406F']],'en':860,'isik':.32,'kal':.15},{'ad':'h2','satir':[['bir şey saklıyor.',1.0,Y_,'#A83A00']],'en':1000,'isik':.32,'kal':.16},{'ad':'h3','satir':[['Işıklar sönünce görünüyor.',1.0,'#9CC9FF','#1D3FA8']],'en':800,'isik':.3,'kal':.10},
        {'ad':'sor','satir':[['Bugün, nöbet arkadaşına',1.0,W_,'#46507A']],'en':860,'font':'Fraunces-Italic','kal':.09,'sik':.99,'isik':.3},{'ad':'sor2','satir':[['bir söyle:',1.0,Y_,'#A83A00']],'en':600,'kal':.16,'isik':.3},
        {'ad':'son','satir':[['Emeğini görüyorum.',1.0,Y_,'#A83A00']],'en':960,'kal':.16,'isik':.3},{'ad':'son2','satir':[['Bunu söyleyeceğin arkadaşını etiketle.',1.0,W_,'#46507A']],'en':860,'kal':.09,'isik':.3}]
    json.dump(J,open(R+'yazi.json','w'),ensure_ascii=False,indent=0)
if sys.argv[1]=='yerles':
    Y=R+'yazi/'
    def koy(ad,cikti,x=None,ust=None,alt=None,cx=None,cy=None,zemin=None):
        d=cv2.imread(R+f'ham/{ad}.png',-1); h,w=d.shape[:2]; k=np.zeros((H,W,4),np.uint8) if zemin is None else zemin; X=x if x is not None else int(cx-w/2); Yy=ust if ust is not None else alt-h if alt is not None else int(cy-h/2); r=k[Yy:Yy+h,X:X+w]; w2=r.shape[1]; d=d[:,:w2]; a=d[...,3:]/255.; ra=r[...,3:]/255.; o=a+ra*(1-a); r[...,:3]=np.where(o>0,(d[...,:3]*a+r[...,:3]*ra*(1-a))/np.maximum(o,1e-4),0); r[...,3:]=o*255; cv2.imwrite(Y+cikti+'.png',k); return k
    for k in A: koy(k,k,x=56,alt=1456)
    for k in B: koy(k,k,x=58,ust=1466)
    def bant(): k=np.zeros((H,W,4),np.uint8); k[812:1112]=(48,20,11,255); return k
    koy('sor','sor',cx=540,cy=888,zemin=bant()); koy('sor2','sor2',cx=540,cy=1008); koy('son','son',cx=540,cy=916,zemin=bant()); cv2.imwrite(Y+'baslik.png',bant())
    koy('son2','son2',cx=540,cy=1040); print('tamam')
