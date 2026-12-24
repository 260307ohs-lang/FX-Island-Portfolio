from regions import *
from pathlib import Path
s=Path('src/view.py').read_text().replace('FX59','FX60').replace('FX 59','FX 60').replace('/    59','/    60')
s=s.replace('zones=[','''from regions import *
scores=json.loads(Path("scores.json").read_text())
areas=areas[:1]+[[str(i)+" · "+n,(a+c)/2,(b+d)/2,c-a,d-b] for i,(n,a,b,c,d) in enumerate(regions,1)]+areas[1:]
for j,r in enumerate(scores):areas[j].append("보이는 선 IoU "+str(r[3])+"% · 노선 가림 제외")
zones=[''')
s=s.replace("'RAIL']","'RAIL','GUESS']").replace("'rail']","'rail','guess']").replace('id="train"','id="guess" type=checkbox>가림 추정</label><label><input id="train"').replace("if($('train').checked)","if($('guess').checked)c.drawImage(im[3],0,0);if($('train').checked)").replace("$('train').onchange=draw","$('guess').onchange=draw;$('train').onchange=draw").replace('🟦 항만(청록)','🟦 항만(청록)　분홍색 가림 추정').replace('🟧 터미널','🟧 주요 시설').replace('🟥 주요 시설','🟥 타워·경기장')
s=s.replace("for j,(title","for j,(title").replace("for i,(title,x,y,w,h) in enumerate(areas):","for i,(title,x,y,w,h,*_) in enumerate(areas[:8]):").replace("['SOURCE'","['SOURCE'").replace("['source','FX60']","['source','FX60','diff']").replace("b=32+578*j","b=28+386*j").replace("'02   /   INTERPRETED PLAN'","'02   /   PLAN','03   /   INK OVERLAP'").replace('b+554','b+372').replace('p.insert_text((32,700),','''p.insert_text((30,625),f"Visible ink IoU    {scores[i][3]}%     /     {scores[i][1]:,} intersection pixels   /   {scores[i][2]:,} union pixels",fontsize=15)
 p.insert_text((30,650),"남색 일치    빨강 원본에만 있음    초록 평면에만 있음    분홍 노선 가림 및 추정 영역",fontname="korea",fontsize=12)
 p.insert_text((30,670),"같은 좌표에서 명도 128 미만인 선의 교집합을 합집합으로 나눴습니다. 가림과 배경은 제외하며 시설 용도와 추정 형태는 평가하지 않습니다.",fontname="korea",fontsize=11)
 p.insert_text((32,700),''').replace('b,105,b+372,666','b,105,b+372,590').replace('Orange: terminal','Orange: landmarks')
s=s.replace("　59</b>","　60</b>").replace("('source','FX60')","('source','FX60','diff')")
exec(s)
