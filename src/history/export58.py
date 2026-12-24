from land58 import *
from raildata58 import colors
from scipy.spatial import cKDTree
import collections,re
L,R,parks,spec,P,Z=pickle.load(open('geom58','rb'));ink,nodes=pickle.load(open('trans58','rb'))
tree=cKDTree(P)
def key(q):return rows[tree.query(q)[1]][0]
G=[p for p in parts(L-R.buffer(.61)) if p.area>2];idx=s.STRtree(G)
d=dict(ground={i:rings(p) for i,p in enumerate(G,1)},parcel={},land=rings(L),roads=rings(R),parks=rings(parks),blocks=[],places=[],landmarks={},buildingNames={},stations={},platforms={},stationNames={},stationAliases={},streets={},zones=Z,sourceCodes={k:k for k in Z},colors={k:'#'+v for k,v in colors.items()},railPaths=ink,runways=[[k,*[v*1.9 for v in a]] for k,*a in run],taxiways=[])
wb=openpyxl.Workbook();wb.remove(wb.active)
def sheet(n,a):
 t=wb.create_sheet(n);t.append(a.split());return t
t=sheet('Zones','코드 이전코드 형태 위치 용도 층수 메모 제안명 기준X 기준Y')
for r,q in zip(rows,P):
 k=r[0];t.append([*r,Z[k][0],*(q*F)]);d['places'].append([Z[k][0],'District',*(q*1.9),k,k])
t=sheet('Structures','ID 코드 제안명 추정층수 X Y 면적px² 구획 판독')
counts=collections.Counter()
for i,(p,n,h,k) in enumerate(spec,1):
 if p.is_empty:print('empty',n);continue
 q=np.array(p.representative_point().coords[0]);j=int(idx.nearest(s.Point(q)))+1
 counts[k]+=1
 if n:d['landmarks'][i]=n
 name=n or Z[k][0]+' '+('Hall' if h<20 else 'Tower')+' '+str(counts[k])
 d['buildingNames'][i]=name;d['parcel'][i]=j
 d['blocks'].append([i,k,h,*(np.array(p.bounds)*1.9),enc(p)])
 d['places'].append([name,'Building',*(q*1.9),i,k])
 t.append([i,k,name,h,*(q*F),p.area*F**2,j,'개별 조정' if n else '자동 추정'])
t=sheet('Transit','ID 제안명 노선 X Y 판정')
for i,(p,l,a,r) in enumerate(nodes,1):
 if not l:continue
 q=p/F;k=key(q);id=('X' if len(l)>1 else 'S')+str(i).zfill(3)
 counts['s'+k]+=1;name=Z[k][0]+' '+str(counts['s'+k])
 d['stations'][id]=[*(q*1.9),sorted(l)];d['stationNames'][id]=name;d['stationAliases'][id]=[[id,name]]
 if len(l)>1:d['platforms'][id]=(np.array(a)*1.9/F).tolist()
 d['places'].append([name,'Station',*(q*1.9),id,k])
 t.append([id,name,' / '.join(sorted(l)),*p,'노란 표식' if r else '근접 추정' if len(l)>1 else '색상 중심'])
t=sheet('Roads','ID 제안명 코드 길이px')
for l in paths:
 for seg in s.get_parts(l.intersection(R)):
  if seg.length<2:continue
  q=seg.interpolate(.5,normalized=True).coords[0];k=key(q);counts['r'+k]+=1
  id='RD'+str(len(d['streets'])+1);name=Z[k][0]+' Road '+str(counts['r'+k])
  d['streets'][id]=(s.get_coordinates(seg)*1.9).tolist();d['places'].append([name,'Street',*(np.array(q)*1.9),id,k]);t.append([id,name,k,seg.length*F])
t=sheet('Guide','항목 설명')
for a in [('좌표','FX_Master.png 좌상단 기준 픽셀'),('구역','엑셀 설명에 맞춘 기준점과 거리로 추정. 법적 경계가 아님'),('교통','색상점과 노란 표식, 65px 이내 다른 노선 후보 통합. ID는 새로 부여'),('층수','추정 모델. 오각 경기장 20층, 남부 부두 1층 기준'),('도로','연두색 획을 육지 범위로 제한. 도로명은 구간별 가칭')]:t.append(a)
for t in wb:
 t.freeze_panes='B2';t.auto_filter.ref=t.dimensions
 for col in t.columns:t.column_dimensions[col[0].column_letter].width=min(90,6+max(len(str(v.value))*1.55 for v in col))
 for v in t[1]:v.fill=openpyxl.styles.PatternFill('solid',fgColor='164665');v.font=openpyxl.styles.Font(bold=True,color='FFFFFF')
wb.save(T/'FX-58.xlsx')
u=Path('atlas.template').read_text()
(T/'atlas.template').write_text(u)
(T/'FX-58.html').write_text(u.replace('__CITY__',json.dumps(d,ensure_ascii=False,separators=(',',':'))))
print(len(d['blocks']),len(d['stations']),len(d['streets']),set(Z)-counts.keys())
