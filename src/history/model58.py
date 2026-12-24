from land58 import *
from scipy.spatial import cKDTree
from raildata58 import colors
P=np.array(list(map(int,"362 96 461 80 541 69 497 133 578 76 621 91 554 152 592 154 674 153 338 163 394 180 300 222 335 238 333 274 359 280 431 250 462 192 540 242 726 142 770 152 818 157 670 278 710 291 763 300 745 351 762 418 805 465 872 481 835 537 869 596 53 361 107 364 177 366 279 292 253 341 258 394 395 339 357 367 443 406 492 384 503 456 586 458 656 449 608 507 176 449 206 474 219 535 269 533 316 431 315 560 349 500 419 517 478 538 249 662 299 676 313 730 385 643 446 646 479 611 509 674 571 642 673 600 738 564".split()))).reshape(-1,2)
names="North Airport|Avon Works|Crown Heights|Alloy Park|Fort Ash|Ridley Hall|Ironside|Expo Square|Eastgate|Grand Crescent|Waverley|Old Mill|Market Cross|Alder Park|Willow Bend|Rosehill|Copperfield|Brightwater|Windward International|United Nations Quay|East Point|Ashbourne|Larch End|Hampton|Guildhall|Kingstown|Long Quay|Kingsley|Pearl Harbor|Skyport|West Cargo|Gutamale|Westhaven|Clifftop|Bayside|Arena Quarter|Ferry Quay|Core Island|Scott Park|Exchange|Broadgate|Five Points|Sterling|Barlow|Windsor|Hollis|University|Glenwood|Monument|Orchard Hill|Civic Square|Twin Harbours|Trade Wharf|Seabrook|Sentinel|Southwatch|Port Royal|South Pier|Shipwright|Mariner|Guatea Malai Airport|Atlas|Titan".split('|')
tree=cKDTree(P)
def key(q):return rows[tree.query(q)[1]][0]
Z={r[0]:[n,r[-1],'#'+'8399ae b47b4c 537e92 9e5370 5266a2 b28933 638d86'.split()[i%7]] for i,(r,n) in enumerate(zip(rows,names))}
L=s.union_all([p for p in parts(L) if p.area>33]+[pol(a) for a in [[745,485,802,626,763,643,699,508],[492,684,510,622,521,601,555,682,477,744],[390,561,421,543,453,537,483,564,462,572,438,586,381,586],[540,603,594,565,660,690,588,730],[416,308,467,267,511,252,535,312,518,311,498,276,471,288,428,322],[631,342,690,203,707,218,647,346],[738,351,777,365,816,441,783,458]]])
L=L-pol([477,744,492,684,542,706,557,685,480,748])
R=(s.union_all([l.buffer(1.49,quad_segs=4) for l in paths])&L.buffer(-.55)-air).simplify(.1)
parks=(pol([217,709,254,610,260,613,225,712])|pol([185,528,236,498,230,509,191,539])|pol([794,447,846,457,816,478]))&L-R
safe=L.buffer(-.65)-(R.buffer(.2)|air.buffer(.45)|parks)
spec=[]
def add(g,n,h,k):spec.append((big(g&safe),n,h,k))
for x,y,t in [(414,525,'West'),(441,511,'East')]:add(s.Point(x,y).buffer(9.2),'Horizon Towers '+t,88,'R05')
add(pol([578,445,596,443,602,459,589,470,575,459]),'Five Points Stadium',20,'E09')
add(pol([561,462,571,457,580,471,568,477]),'Summit Spire',114,'E09')
add(pol([419,329,427,317,462,347,478,354,463,367,427,373]),'Central Ferry Terminal',9,'L10')
add(s.Point(358,367).buffer(17),'Core Rotunda',16,'R04')
for j,y in enumerate([326,343,360]):
 if j!=1:add(s.Point(80,y).buffer(4,quad_segs=3),'West Satellite '+str(j+1),10,'T02')
add(s.box(90,319,104,365)|s.Point(86,343).buffer(9,quad_segs=3),'West Concourse',12,'T02')
for j in range(5):add(s.Point(362,601+14*j).buffer(6),"Royal Dock "+str(j+1),1,"H10")
add(s.box(369,593,376,684),"Royal Freight Pier",1,"H10")
add(pol([441,592,454,677,442,677]),"South Jetty",1,"H10")
add(pol([593,44,610,50,587,118,573,114]),"Fort Ash Hall",19,"H01")
add(pol([568,39,589,34,561,119,550,114]),"Crown Centre",62,"L01")
add(pol([619,181,645,195,601,313,588,311]),"Eastgate Centre",37,"H02")
add(pol([446,263,490,249,499,268,456,286]),"Rosehill Pavilion",11,"C03")
add(pol([197,540,228,514,213,560,203,550]),"Westhaven College",12,"H06")
for j in range(9):
 theta=math.radians(60+j*7);x=520+44*math.cos(theta);y=631+44*math.sin(theta);add(s.LineString([(x,y),(x+9*math.cos(theta),y+9*math.sin(theta))]).buffer(1.45,cap_style=2),"Mariner Dock "+str(j+1),1,"R07")
keep=safe-s.union_all([p.buffer(.36) for p,*_ in spec])
m=dark&mask(keep&L.buffer(-2.8))
m=morph(m,6)
for c in contours(m,cv.RETR_LIST):
 if cv.contourArea(c)<1200*F*F:cv.drawContours(m,[c],-1,255,-1)
m=morph(m&mask(keep),10,cv.MORPH_OPEN)
glist=[]
for c in contours(m):
 area=cv.contourArea(c)/F**2
 if area<4 or area>1900:continue
 box=cv.minAreaRect(c);a,b=sorted(np.array(box[1])/F)
 if a<1.95 or b>10*a or area/b<1.9:continue
 if area/(a*b)>.8:g=s.Polygon(cv.boxPoints(box)/F)
 elif 4*math.pi*area/(cv.arcLength(c,True)/F)**2>.82:g=s.Point(np.mean(cv.boxPoints(box),axis=0)/F).buffer(math.sqrt(area/math.pi),quad_segs=6)
 else:g=pol(cv.approxPolyDP(c,3.4,True)/F)
 glist.append(g)
s.prepare(keep)
idx=s.STRtree(glist)
for i,g in enumerate(glist):
 if not keep.contains(g):g=big(g&keep)
 for j in idx.query(g):
  if j<i and g.intersects(glist[j]):g=big(g-glist[j].buffer(.06))
 if g.area<4 or g.area/g.length<.68:continue
 x,y=g.centroid.coords[0];k=key((x,y))
 if 347<x<456 and y>588:k='L11' if x<430 else 'H10'
 if 25<x<112 and 310<y<414:k='T02'
 h={'C01':3+i%2,'C02':3+i%2,'D01':5+i%4,'L11':1,'H10':1,'H11':6,'H05':7,'R04':13,'D02':5}.get(k,10+i%8 if k in ['T01','T02','T03','R03','H03','L02','L03','E04','R01','L06'] else 22+i%32)
 spec.append((g,'',h,k))
pickle.dump((L,R,parks,spec,P,Z),open('geom58','wb'))
print(len(spec),[round(g.area) for g,*_ in spec[:10]])
pic=raw.copy();pic[:]=[153,202,216];pic[mask(L)>0]=[244,240,226];pic[mask(R)>0]=[121,138,154];pic[mask(s.MultiPolygon([g for g,*_ in spec]))>0]=[129,78,51];thumb('build58',pic)
