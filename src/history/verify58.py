from land58 import *
from playwright.sync_api import sync_playwright
import base64
L,R,parks,spec,P,Z=pickle.load(open('geom58','rb'))
a=[p for p,*_ in spec];idx=s.STRtree(a)
for g in (R,air,L):
 s.prepare(g);print(sum(p.intersection(g).area for p in a if g.intersects(p)))
print('outside',sum(p.area for p in a if not L.covers(p) and (p-L).area>.001))
print('overlaps',[(i,j,round((p&a[j]).area,3)) for i,p in enumerate(a) for j in idx.query(p) if j<i and (p&a[j]).area>.001][:20])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=str(Path('testchrome').resolve()),args=['--no-sandbox','--disable-dev-shm-usage'])
 page=b.new_page(viewport={'width':900,'height':740});page.on('pageerror',lambda e:print(e));page.goto((T/'FX-58.html').resolve().as_uri())
 page.evaluate("()=>{for(let id of ['low','flat','surface','surface','train','train','airview','home','full'])$(id).click();$('find').value='Horizon';findNames();results.firstChild.click();reset()}")
 pdf=fitz.open()
 for i,(title,x,y,w) in enumerate([('Island overview',473,388,960),('North Airport',363,103,166),('West Cargo and Gutamale',87,361,155),('Central Ferry Terminal',450,328,167),('Twin Harbours',427,515,109),('Five Points',581,456,108),('Port Royal',390,646,174),('Guatea Malai Airport',584,647,234),('Eastern waterfront',813,494,214),('Rail and transfers',410,413,267)]):
  img=base64.b64decode(page.evaluate(f"()=>{{named=false;focusItem=null;selected=0;rail={str(i==9).lower()};A={.18 if i!=9 else 0};view({x*1.9},{y*1.9},{900/w/1.9});draw();return cv.toDataURL().split(',')[1]}}"))
  if not i:Image.open(io.BytesIO(img)).resize((540,444)).save('overview58.png')
  p=pdf.new_page(width=1200,height=615);p.insert_text((28,40),f'FX  /  58     {i+1:02d}    {title}',fontsize=22,color=(.07,.23,.28))
  h=w*740/900;src=im.crop(tuple(round(v*F) for v in [x-w/2,y-h/2,x+w/2,y+h/2]));buf=io.BytesIO();src.thumbnail((1750,1500));src.save(buf,format='PNG')
  for j,(caption,data) in enumerate([('CAPTURE    /    FX_Master.png',buf.getvalue()),('MODEL    /    Estimated geometry and heights',img)]):
   u=28+j*582;p.insert_text((u,79),caption,fontsize=12);p.insert_image(fitz.Rect(u,93,u+562,555),stream=data)
  p.insert_text((28,590),'Source and model share the same ground scale. Raised roofs shift toward the upper right. Unmarked transfers are proximity estimates.',fontsize=11)
 pdf.save('FX-58.pdf',deflate=True);b.close()
