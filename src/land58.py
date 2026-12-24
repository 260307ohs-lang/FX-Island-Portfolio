from core58 import *
def pol(a):return s.Polygon(np.reshape(a,(-1,2))).buffer(0)
def parts(g):
 if g.is_empty:return []
 if g.geom_type=='Polygon':return [g]
 return [p for h in getattr(g,'geoms',[]) for p in parts(h)]
def big(g):return max(parts(g),key=lambda g:g.area,default=s.Polygon())
def enc(g):return [(np.array(r.coords)[:-1]*3.8).round(3).flatten().tolist() for r in [g.exterior,*g.interiors]]
def rings(g):return [r for p in parts(g) if p.area>.08 for r in enc(p)]
def mask(g):
 z=np.zeros((H,W),np.uint8)
 for p in parts(g):
  for j,r in enumerate([p.exterior,*p.interiors]):cv.fillPoly(z,[(np.array(r.coords)*F).round().astype('int32')],0 if j else 255)
 return z
shores=[
[26,316,64,316,64,290,72,290,72,316,148,317,145,413,26,412],
[154,317,201,317,201,414,154,414],[154,422,200,422,154,508],[168,519,210,435,261,460],[181,528,242,486,210,584],
[213,410,211,289,256,298,285,255,279,206,345,203,302,161,322,133,356,166,388,136,382,129,352,155,317,123,357,58,370,61,379,47,386,49,384,65,416,76,592,31,675,81,629,164,689,84,702,76,688,193,628,344,571,327,534,316,545,277,508,254,468,263,420,302,430,326,452,355,506,331,526,363,529,425,681,417,704,454,592,541,536,496,487,504,522,553,550,611,567,598,606,582,662,675,587,732,566,689,525,696,512,671,492,665,476,586,446,537,391,552,338,600,292,612,222,580,251,498,314,460,211,421],
[716,95,795,100,785,231,707,212],[801,102,837,104,826,225,794,222],
[693,218,809,256,777,362,814,436,858,458,777,505,707,371,637,345],
[853,457,873,464,897,503,884,511,866,486,843,482],
[845,595,883,575,893,593,853,615],
[213,711,251,607,294,621,252,727],[266,730,303,627,327,636,286,739],[300,744,321,695,321,744],
[350,590,391,577,394,588,426,588,428,677,400,677,400,616,384,616,384,687,449,706,449,721,350,717],
[438,585,446,585,456,679,441,679],
[460,572,478,563,521,642,487,660],
[476,744,500,659,519,599,540,564,555,567,602,605,629,682,587,728,527,694],
[617,551,664,524,737,645,691,669],[680,510,738,480,804,626,759,646]]
# independent island outlines and circular installations
shores[5]=shores[5][:shores[5].index(522)]+[521,550,487,573,447,536,391,552,338,600,292,612,222,580,251,498,314,460,211,421]
shores[17]=[477,744,500,658,519,600,541,572,609,579,662,675,588,731,559,683,541,706,491,685]
# align coastal boundary against black ink in the capture
from scipy.ndimage import gaussian_filter1d
dark=cv.inRange(raw,(0,0,0),(90,90,90))
def fit(g):
 l=g.exterior;n=max(30,int(l.length*1.5));v=s.get_coordinates(s.line_interpolate_point(l,np.arange(n)*l.length/n));t=np.roll(v,-1,0)-np.roll(v,1,0);t=t[:,::-1]*[-1,1]/np.maximum(.001,np.linalg.norm(t,axis=1)[:,None])
 o=np.arange(-3,3.05,.2);p=np.round((v[:,None]+t[:,None]*o[None,:,None])*F).astype(int)
 w=(dark[p[:,:,1],p[:,:,0]]>0)*np.exp(-abs(o)*.4)
 delta=(w*o).sum(1)/np.maximum(.01,w.sum(1))
 return s.Polygon(v+t*gaussian_filter1d(delta,1.2,mode='wrap')[:,None]).buffer(0).simplify(.26)
L=s.union_all([fit(q) for a in shores for q in parts(pol(a))]+[s.Point(836,538).buffer(45),s.Point(547,546).buffer(15)])
paths=[s.LineString(r/F).simplify(.13) for r in pickle.load(open('r58','rb')) if len(r)>1]
run=[['T01',321,123,360,62,5],['T01',344,85,398,112,5],['T01',321,123,361,153,4],['T01',381,51,379,68,3],['T02',29,319,29,411,6],['T02',68,291,68,409,7],['R03',118,319,117,410,6],['H03',720,98,712,208,6],['H05',853,611,887,591,4],['T03',543,607,608,718,6],['T03',600,582,656,677,7],['T03',588,725,658,687,5]]
air=s.union_all([s.LineString([(x,y),(u,v)]).buffer(w/2+.5,cap_style=3) for k,x,y,u,v,w in run])
L=(L|air.buffer(.6)).simplify(.1)
R=(s.union_all([l.buffer(1.49,quad_segs=4) for l in paths])&L.buffer(-.55)-air).simplify(.08)
if __name__=='__main__':
 print(len(parts(L)),L.area,len(paths),R.area)
 pic=cv.resize(raw,(1968,1604));pic[cv.resize(mask(L),(1968,1604))<128]=[148,206,222];pic[cv.resize(mask(R),(1968,1604))>128]=[30,195,79];thumb('land58',pic)
