// Paylaşım takvimi planlayıcısı. Panel (onay-takvimi/index.html) ve saatlik görev AYNI işlevi kullanır; değişirse ikisi birlikte güncellenir.
// Komut: node plan.js seri.json icerik.json YYYY-MM-DD [gün=30]   (json: [{_id,...}] dizileri)  → {tasima:[{id,eski,tarih,saat}],bos:[{tarih,saat,seri,akis,baslik}]}
/*PLAN-BAS*/
function planHesapla(seriler,icerik,bugun,gun){
  gun=gun||30;const G=86400000,ms=s=>Date.parse(s+"T00:00:00Z"),gs=t=>new Date(t).toISOString().slice(0,10),b0=ms(bugun),pzt=b0-((Math.floor(b0/G)+3)%7)*G,ufuk=gs(b0+gun*G);
  const GUN={reels:[5,2,6,0,1,3,4],gonderi:[1,4,0,3,2,6,5],story:[3,0,2,6,1,4,5]},SAAT={reels:["10:00"],gonderi:["10:00"],story:["19:00"]};   // gün: Pazartesi=0
  const hf=s=>s.aktif===false?0:(parseFloat(s.haftalik)||0),sirala=l=>l.slice().sort((x,y)=>String(x.olusturma||"").localeCompare(String(y.olusturma||""))||String(x._id).localeCompare(String(y._id)));
  const akt=a=>sirala(seriler.filter(s=>s.akis===a&&hf(s)>0));
  const grup=it=>it.tur==="REEL"?"reels":it.tur==="STORY"?"story":"gonderi";
  const seriOf=it=>{if(it.seri)return it.seri;if(it.tur==="REEL"){const y=seriler.find(z=>z.akis==="reels"&&z.baslik&&String(it.baslik||"").startsWith(z.baslik));return y?y._id:""}return it.tur==="STORY"?"story":(it.medya||[]).length>1?"karusel":"gonderi"};
  // 1) haftalık yerler
  const yer=[];
  for(let w=0;w<20;w++){const h0=pzt+w*7*G,wi=Math.floor((h0/G+3)/7),dolu=new Set();
    ["reels","gonderi","story"].forEach(a=>{const L=akt(a),kes={},birim=[];
      const adet=L.map(s=>{const f=hf(s);if(f>=1)return Math.round(f);const k=f<=.25?4:2,z=kes[k]=(kes[k]==null?0:kes[k]+1);return (wi+z)%k===0?1:0});
      for(let t=0;adet.some(n=>n>t);t++)L.forEach((s,i)=>{if(adet[i]>t)birim.push(s)});
      birim.forEach((s,i)=>{const d=gs(h0+GUN[a][i%7]*G);let sa=SAAT[a][0];for(let k=Math.floor(i/7);;k++){sa=a==="story"?["19:00","21:00","12:00"][k%3]:["10:00","13:00","16:00","20:00"][k%4];if(!dolu.has(d+sa)||k>8)break}dolu.add(d+sa);yer.push({tarih:d,saat:sa,seri:s._id,akis:a,baslik:s.baslik||"",hafta:wi})})})}
  const bos=yer.filter(y=>y.tarih>bugun).sort((x,y)=>(x.tarih+x.saat).localeCompare(y.tarih+y.saat));
  const hafta=t=>Math.floor((Math.floor(ms(t)/G)+3)/7),al=f=>{const i=bos.findIndex(f);if(i>=0)return bos.splice(i,1)[0];return null};
  // 2) yerinden oynamayanlar: yayınlanmışlar, tarihe bağlı olanlar (sabit), pasif ya da silinmiş serilerin hazır içerikleri
  const bek=icerik.filter(it=>it.durum!=="yayinlandi"&&it.tarih>bugun).sort((x,y)=>(x.tarih+x.saat).localeCompare(y.tarih+y.saat)),oynar=[];
  icerik.filter(it=>it.durum==="yayinlandi"||it.tarih<=bugun).forEach(it=>{if(hafta(it.tarih)===hafta(bugun)){const s=seriOf(it);al(y=>y.hafta===hafta(bugun)&&y.seri===s)}});
  bek.forEach(it=>{const s=seriOf(it),z=seriler.find(x=>x._id===s);if(it.sabit||!z||!hf(z)){al(y=>y.akis===grup(it)&&y.tarih===it.tarih)||al(y=>y.seri===s&&y.hafta===hafta(it.tarih))}else oynar.push([it,s])});
  // 3) kalan içerikler kendi serisinin yerlerine sırayla dizilir
  const tasima=[];oynar.forEach(([it,s])=>{const y=al(y=>y.seri===s);if(y&&(y.tarih!==it.tarih||y.saat!==it.saat))tasima.push({id:it._id,eski:it.tarih+" "+it.saat,tarih:y.tarih,saat:y.saat})});
  bos.forEach(y=>{const z=seriler.find(x=>x._id===y.seri),t=z&&+z.taze;if(t&&y.tarih>gs(b0+t*G))y.erken=t});   // taze seri: yayından en fazla "taze" gün önce üretilir
  return{tasima,bos:bos.filter(y=>y.tarih<=ufuk)}}
/*PLAN-SON*/
if(typeof require!=="undefined"&&require.main===module){const f=require("fs"),o=p=>JSON.parse(f.readFileSync(p,"utf8")),a=process.argv;r=planHesapla(o(a[2]),o(a[3]),a[4],+a[5]||30);r.bos=r.bos.filter(y=>!y.erken);console.log(JSON.stringify(r,null,1))}
