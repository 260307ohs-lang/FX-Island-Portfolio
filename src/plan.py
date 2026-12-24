from core58 import *
exec(open('src/land58.py').read().split('L=s.union_all')[0])
D=json.JSONDecoder().raw_decode(Path('58/FX-58.html').read_text().split('const D=')[1])[0]
notes=list(openpyxl.load_workbook('58/FX-58.xlsx')['Zones'].values)[1:]
assert all(a[0]==b[0] for a,b in zip(notes,rows))
shores[5]=[211,420,213,289,256,300,286,256,280,207,350,202,304,161,323,135,368,163,373,151,319,124,357,59,370,64,378,48,385,50,384,66,414,78,592,32,672,83,619,147,687,87,701,77,688,199,625,342,588,330,614,268,600,243,553,239,560,278,544,325,510,314,518,294,501,249,444,269,456,288,433,301,421,326,468,363,504,334,524,364,526,426,683,420,722,491,585,552,548,497,515,517,526,583,510,594,489,567,465,552,480,533,447,545,405,576,372,574,371,603,351,594,335,570,291,607,224,582,256,487,306,466]
shores[6]=[717,97,794,102,785,227,724,211,709,193]
shores[8]=[690,208,704,228,807,258,773,386,800,440,854,461,777,503,706,366,640,350]
shores[14]=[351,595,372,586,426,591,426,677,402,677,402,605,384,605,384,686,413,706,444,706,444,720,351,717]
shores[17]=[498,671,517,608,593,566,661,690,589,731,554,671,532,681]
shores[18]=[618,552,662,527,734,652,691,679]
shores[19]=[685,513,724,491,800,626,763,642]
shores+=[[309,599,326,610,323,627,303,618],[438,266,499,246,509,272,457,293],[418,328,431,308,480,355,463,369,422,374],[686,206,705,228,686,224]]
L=s.union_all([fit(q) for a in shores for q in parts(pol(a))]+[s.Point(836,540).buffer(43),s.Point(547,546).buffer(13)])
L=s.union_all([p for p in parts(L) if p.area>15])
run=[['N',321,124,358,62,5],['N',347,84,397,110,6],['N',324,124,364,151,4],['N',381,51,379,68,3],['W',29,319,29,410,6],['W',68,291,68,411,8],['G',118,319,117,410,7],['E',720,98,712,193,6],['D',853,611,887,591,4],['S',543,599,608,718,6],['S',589,570,650,670,8],['S',585,706,650,670,6]]
def strip(x,y,u,v,w):return s.LineString([(x,y),(u,v)]).buffer(w/2,cap_style=3)
air=s.union_all([strip(*a) for k,*a in run])
L=L|air.buffer(.35)
roads=s.union_all([s.LineString(np.array(a)*F/1.9).buffer(6,quad_segs=3) for a in D['streets'].values()])
from shapely.affinity import scale
R=(scale(roads,xfact=1/F,yfact=1/F,origin=(0,0))&L)-air
green=pol([216,710,255,610,260,613,223,712])|pol([800,442,849,460,817,475])|pol([283,211,341,206,287,250])
zones=[('Sea','#adcedc',None),('Land','#f8f4e8',L),('Gardens','#89b992',green&L),('Roads','#b7b3a7',R),('Runway','#344757',air)]
M=mask(L);A=mask(air);B=mask(R);G=mask(green)
base=mask(L.buffer(-1.48))&~A&~G
black=dark&base
# fill bounded roof cells independently so a large compound does not swallow its internal docks
rail=((raw.max(2).astype(int)-raw.min(2)>52)&(M>0)).astype('uint8')*255
near=cv.dilate(black,np.ones((17,17),np.uint8))
trace=black|(morph(black,19)&rail&near&base)
solid=morph(trace,4)
n,lab,stats,_=cv.connectedComponentsWithStats(255-solid)
inside=((stats[:,4]<F*F*165)&(stats[:,2]<F*42)&(stats[:,3]<F*42)).astype('uint8')*255
solid=(solid|inside[lab])&base&~B
del lab
fills=morph(solid,7,cv.MORPH_OPEN)
special=[
('Terminals','#df9452',[[75,317,110,317,109,406,74,406],[123,317,142,317,140,409,122,409],[720,101,759,105,750,210,717,195],[545,604,581,586,630,657,594,678],[425,324,475,355,466,365,424,374],[440,269,504,249,519,289,463,310]]),
('Port','#278e91',[[348,580,457,580,457,723,348,723],[457,558,491,561,510,658,480,676],[487,607,532,597,559,682,490,686],[408,254,535,250,524,379,410,380]]),
('Industry','#788baa',[[30,317,63,317,63,411,30,411],[458,118,602,125,580,194,478,180],[615,521,725,488,809,642,690,690]])]
manual=[
('Twin podium','#bf625c',pol([398,521,445,492,461,518,412,546])),
('Five Points','#bf625c',pol([581,437,596,437,601,452,588,461,575,452])),
('Spire','#a04854',pol([555,453,565,448,580,460,576,470,562,469])),
('Central terminal','#df9452',pol([421,329,430,313,449,334,469,351,479,355,465,366,424,374])),
('North pier','#df9452',pol([441,268,498,248,504,267,455,287])),
('West concourse','#df9452',pol([89,319,104,319,104,366,89,366])),
('West satellite','#df9452',s.Point(86,343).buffer(8.4)),
('Core','#659498',s.Point(359,367).buffer(17.4))]
for x,y,u,v in [(461,284,467,295),(473,279,478,291),(487,273,492,284),(499,268,504,279),(436,336,448,324),(445,343,458,330),(453,352,466,339)]:
 g=strip(x,y,u,v,3.2);L=L|g;manual.append(('Gate','#df9452',g))
for x,y in [(414.3,524.8),(441.2,510.5)]:manual.append(('Circular tower','#f4ba83',s.Point(x,y).buffer(10,quad_segs=28)))
zones[1]=('Land','#f8f4e8',L)
layers=[]
def put(n,col,m):
 layers.append((n,col,m))
for n,c,g in zones:put(n,c,mask(g) if g!=None else None)
put('Buildings','#637e90',fills)
for n,c,aa in special[::-1]:put(n,c,mask(s.union_all([pol(a) for a in aa]))&fills)
for n,c,g in manual:put(n,c,mask((g&L)-air)) 
put("Roof lines","#355367",dark&mask(L.buffer(-1.25))&~A&~B&~G);put("Road finish","#aeaba4",B)
for nm,cl,aa in special[::-1]:put(nm+" ink",{"Port":"#126367","Industry":"#536483","Terminals":"#99502b"}[nm],mask(s.union_all([pol(a) for a in aa]))&black&~B)
for nm,cl,g in manual:
 if nm=="Gate":put("Boarding bridge","#c87936",mask(g))
put('Shore','#477988',mask(L-L.buffer(-.68))&~A)
dash=np.zeros_like(M)
for k,x,y,u,v,w in run:
 a=np.array([x,y]);d=np.array([u-x,v-y]);l=np.linalg.norm(d);d=d/l
 for i in np.arange(2,l-1,5):cv.line(dash,tuple(((a+d*i)*F).astype(int)),tuple(((a+d*(i+2))*F).astype(int)),255,3)
put('Markings','#ffffff',dash&A)
pic=np.zeros_like(raw)
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 5740 4680" width="5740" height="4680">']
for n,c,m in layers:
 color=tuple(bytes.fromhex(c[1:]))
 if m is None:pic[:]=color;svg.append(f'<rect width="100%" height="100%" fill="{c}"/>');continue
 curves=[]
 for a in contours(m,cv.RETR_LIST):
  if cv.contourArea(a)<5:continue
  a=cv.approxPolyDP(a,1.05,True).reshape(-1,2)
  if len(a)>2:curves.append('M'+' '.join('%d,%d'%tuple(v) for v in a)+'Z')
 svg.append(f'<path fill="{c}" fill-rule="evenodd" d="{"".join(curves)}"><title>{n}</title></path>')
 pic[m>0]=color
Path('FX59.svg').write_text(''.join(svg)+'</svg>')
Image.fromarray(pic).save('FX59.png');thumb('check',pic)
rgba=np.zeros((H,W,4),np.uint8)
rgba[:,:,:3]=raw
rgba[:,:,3]=((raw.max(2).astype(int)-raw.min(2)>50)*255).astype(np.uint8)
rgba[:1400,:1540]=0;rgba[3520:,4990:]=0
rgba[rgba[:,:,3]==0]=0
Image.fromarray(rgba).save('rail.png')
im.save('source.png')
