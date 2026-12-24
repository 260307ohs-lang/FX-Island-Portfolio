import base64,fitz,io,json,openpyxl,zipfile
from pathlib import Path
from PIL import Image
areas=[['전체',460,389,920,743],['중앙 터미널',464,314,140,145],['남부 항만',405,640,152,185],['서부 공항',87,358,141,143],['쌍둥이 타워',427,517,92,70],['오각 경기장',585,453,80,65],['북부 공항',366,98,135,130],['동부 국제공항',752,163,118,148],['남부 공항 · 마리나',576,650,195,185],['동부 원형 단지',837,540,107,107],['중앙 원형 시설',358,368,89,89],['동부 해안',817,455,180,150],['남서부 정원',267,669,134,150]]
zones=[(r[0]+' · '+r[7],round(r[8]*6/35),round(r[9]*6/35),148,148,r[6]) for r in list(openpyxl.load_workbook('58/FX-58.xlsx')['Zones'].values)[1:]]
html="""<!doctype html><html lang=ko><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>FX 59 • Plan</title>
<style>*{box-sizing:border-box}body{margin:0;background:#153544;color:white;font:14px system-ui;display:flex;flex-direction:column;height:100dvh}header,footer{display:flex;align-items:center;gap:7px;flex-wrap:wrap;padding:12px 16px}b{letter-spacing:2px;margin-right:14px}select,button{background:#f6f4e9;color:#183f50;padding:8px;border:none;border-radius:5px;font-weight:600;max-width:185px;cursor:pointer}button:hover{background:#ffca98}input{accent-color:#eda261;max-width:112px}canvas{width:100%;flex:1;min-height:0;touch-action:none;cursor:grab}footer{font-size:12px;color:#c6e0e8}#note{color:#ffca98;max-width:600px}</style>
<header><b>FX ISLAND　/　59</b><select id="area"></select><button id="home">전체</button><button id="less">−</button><button id="more">＋</button><button id="map">평면</button><input type=range id="mix" value=0 aria-label="원본 비율"><button id="src">원본</button><label><input id="train" type=checkbox>노선</label><button id="split">좌우 비교</button></header>
<canvas></canvas><footer>🔹 건물　🟧 터미널　🟩 정원　🟦 항만(청록)　🟥 주요 시설　회색 도로　·　드래그 이동 / 휠 확대　<span id="note"></span></footer>
<script>
const areas=AREAS,cv=document.querySelector('canvas'),c=cv.getContext('2d'),$=id=>document.getElementById(id),im=['PLAN','SOURCE','RAIL'].map(s=>{let i=new Image;i.src='data:image/png;base64,'+s;return i})
let x,y,k,w,h,dual=false,start
areas.forEach(([a],i)=>$('area').add(new Option(a,i)))
function focusArea(i){$('area').value=i;let [a,u,v,b,d,n]=areas[i];x=u*35/6;y=v*35/6;k=Math.min(w/(dual?2:1)/b,h/d)*6/35*.97;$('note').textContent=n||'';draw()}
function draw(){let width=dual?w/2:w;c.fillStyle='#adcedc';c.fillRect(0,0,w,h)
for(let j=0;j<(dual?2:1);j++){c.save();c.beginPath();c.rect(j*width,0,width,h);c.clip();c.translate(width*(j+.5),h/2);c.scale(k,k);c.translate(-x,-y)
c.drawImage(im[0],0,0);if($('train').checked)c.drawImage(im[2],0,0);c.globalAlpha=dual?1-j:$('mix').value/100;c.drawImage(im[1],0,0);c.restore();if(dual){c.fillStyle='#12394a';c.fillRect(width*j+14,14,83,28);c.fillStyle='white';c.font='bold 13px sans-serif';c.fillText(j?'2D 평면':'원본',width*j+29,33)}}}
function resize(){let r=Math.min(2,devicePixelRatio);w=cv.clientWidth;h=cv.clientHeight;cv.width=w*r;cv.height=h*r;c.setTransform(r,0,0,r,0,0);focusArea(+$('area').value)}
function zoom(f,u=0,v=0){let t=Math.max(.025,Math.min(12,k*f));x+=u*(1/k-1/t);y+=v*(1/k-1/t);k=t;draw()}
cv.onwheel=e=>{e.preventDefault();let b=dual?w/2:w;zoom(Math.exp(-e.deltaY*.0015),e.offsetX%b-b/2,e.offsetY-h/2)}
cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);start=[e.clientX,e.clientY,x,y]}
cv.onpointermove=e=>{if(start){x=start[2]+(start[0]-e.clientX)/k;y=start[3]+(start[1]-e.clientY)/k;draw()}}
cv.onpointerup=cv.onpointercancel=()=>start=null
$('home').onclick=()=>focusArea(0);$('area').onchange=e=>focusArea(+e.target.value);$('less').onclick=()=>zoom(.7);$('more').onclick=()=>zoom(1.43)
function mode(d){if(dual!==d)k*=d?.65:1/.65;dual=d;$('split').textContent=d?'비교 종료':'좌우 비교';draw()}
$('split').onclick=()=>mode(!dual);$('train').onchange=draw;$('mix').oninput=()=>mode(false);$('map').onclick=()=>{$('mix').value=0;mode(false)};$('src').onclick=()=>{$('mix').value=100;mode(false)}
Promise.all(im.map(i=>new Promise(ok=>{if(i.complete)ok();else i.onload=ok}))).then(()=>{onresize=resize;resize();window.ready=true})
</script></html>""".replace('AREAS',json.dumps(areas+zones,ensure_ascii=False))
for code,f in zip(['PLAN','SOURCE','RAIL'],['FX59','source','rail']):html=html.replace("'"+code+"'","'"+base64.b64encode(Path(f+'.png').read_bytes()).decode()+"'")
Path('FX59.html').write_text(html)
pdf=fitz.open();ims=[Image.open(f+'.png') for f in ('source','FX59')]
for i,(title,x,y,w,h) in enumerate(areas):
 p=pdf.new_page(width=1200,height=728)
 p.insert_text((30,45),f'FX ISLAND    /    59     +     {i+1:02}',fontsize=19,color=(.1,.25,.32));p.insert_text((319,45),title,fontname='korea',fontsize=19)
 for j,pic in enumerate(ims):
  b=32+578*j;p.insert_text((b,85),['01   /   ORIGINAL CAPTURE','02   /   INTERPRETED PLAN'][j],fontsize=12)
  a=pic.crop(tuple(round(v*35/6) for v in (x-w/2,y-h/2,x+w/2,y+h/2)));a.thumbnail((1800,1800));buf=io.BytesIO();a.save(buf,format='PNG');p.insert_image(fitz.Rect(b,105,b+554,666),stream=buf.getvalue())
 p.insert_text((32,700),'FX59     /     Same scale     +     Orange: terminal     /     Teal: port     /     Blue-grey: structures     /     Green: garden     /     Grey: road     /     Transit hidden',fontsize=11)
pdf.save('FX59.pdf',deflate=True)
