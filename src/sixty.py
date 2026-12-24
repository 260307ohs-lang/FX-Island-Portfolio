from regions import *
exec(open('src/plan.py').read().split('green=')[0])
# exclude marginal legend and writing
area=mask(pol([16,280,199,280,246,180,303,29,486,17,841,21,848,235,823,327,910,517,900,623,823,623,766,687,610,737,502,750,197,755,150,520,151,420,17,417]))
area[round(416*F):round(461*F),:round(149*F)]=0
area[round(720*F):,round(616*F):]=0
area[round(559*F):round(595*F),round(881*F):]=0
area[:round(47*F),:round(400*F)]=0;area[round(508*F):round(566*F),round(884*F):]=0;area[round(700*F):,round(650*F):]=0
grey=cv.cvtColor(raw,cv.COLOR_RGB2GRAY)
occ=cv.dilate(cv.inRange(cv.subtract(raw.max(2),raw.min(2)),28,255),np.ones((3,3),np.uint8))&area
orig=(grey<128).astype('uint8')*255&area&~occ
# paired opposite edge supports across occlusion, local texture inpainting
interp=cv.inpaint(orig,occ,4,cv.INPAINT_TELEA)
votes=np.zeros_like(orig)
for j in range(12):
 t=j*np.pi/12
 for l in (21,39):
  k=np.zeros((l,l),np.uint8);z=l//2;x,y=round(z*np.cos(t)),round(z*np.sin(t))
  cv.line(k,(z-x,z-y),(z+x,z+y),1)
  v=cv.morphologyEx(orig,cv.MORPH_CLOSE,k)
  votes+=((v&occ)>0).astype('uint8')
pred=((interp>118)|((votes>=3)&(interp>61))|(votes>=7)).astype('uint8')*255
ink=orig|(morph(cv.medianBlur(pred,5),4)&occ)
# exterior and inner contours generalized at subpixel scale
cc,h=cv.findContours(ink,cv.RETR_TREE,cv.CHAIN_APPROX_SIMPLE)
cs=[cv.approxPolyDP(c,.87,True) for c in cc if cv.contourArea(c)>6]
lines=np.zeros_like(ink);cv.drawContours(lines,cs,-1,255,-1)
# cut false land triangles at piers
L=L-pol([331,566,354,580,371,576,372,587,350,595,331,593])-pol([462,579,487,570,521,629,496,669,474,671])-pol([571,560,722,476,739,488,588,566])
L=L|pol([351,595,374,585,426,590,426,677,402,677,402,606,384,606,384,685,413,706,444,706,444,720,351,717])|pol([586,552,722,491,708,467,584,538])
L=L|pol([572,243,603,247,618,260,593,331,565,326,571,288])|pol([501,251,556,245,561,276,545,326,513,314,518,293])
M=mask(L)
# snap edges to outermost enclosing outlines
edge=morph(lines,7)
flood=edge.copy();cv.floodFill(flood,None,(0,0),127)
closed=(flood!=127).astype('uint8')*255
near=mask(L.buffer(3.2))
land=(closed&near)|mask(L.buffer(-1.7))|lines
land=morph(land,6)
# explicit water at centre of basin
for q in [[433,583,454,583,460,686,431,686],[457,568,478,557,499,598,516,627,500,672,460,676],[300,739,325,691,324,750],[344,592,370,584,431,588,432,674,403,688,386,683,449,705,454,728,340,725],[838,590,887,570,896,597,851,621],[324,578,349,562,356,575,392,581,360,588]]:
 m=mask(pol(q));land[m>0]=closed[m>0]
G=mask(pol([215,711,255,610,260,613,222,713])|pol([787,439,848,460,816,478])|pol([282,208,344,204,288,253]))
B=mask(R)&land
pic=np.full(raw.shape,(177,210,222),np.uint8)
def paint(m,c):pic[m>0]=bytes2(c)
def bytes2(c):return tuple(bytes.fromhex(c))
paint(land,'f6f2e6');paint(G&land,'c0dcbf');paint(B,'c6bcac')
# roof cells with preserved inner lines
n,lab,stats,_=cv.connectedComponentsWithStats(255-lines)
holes=((stats[:,4]<F*F*150)&(stats[:,2]<46*F)&(stats[:,3]<46*F)).astype('uint8')*255
paint(holes[lab]&land&~B,'b5cbd3');del lab
manual=open('src/plan.py').read().split('manual=')[1].split('zones[1]')[0]
exec('manual='+manual)
for nm,col,g in manual:
 paint(mask(g)&~B,'f1b87e' if nm not in ['Spire','Twin podium','Five Points'] else 'e7aca5')
paint(lines,'34556b')
for coords,col in [([343,582,450,580,457,684,455,724,344,724],'116266'),([454,560,491,565,560,673,482,683],'116266'),([412,256,505,246,517,283,476,306,485,357,425,375],'984e25'),([73,317,146,318,145,413,72,413],'984e25'),([789,434,850,459,813,485],'2d694f'),([282,206,343,202,286,253],'2d694f'),([397,521,450,492,462,520,410,549],'963f4e'),([551,445,597,433,607,456,567,477],'963f4e')]:
 paint(lines&mask(pol(coords)),col)
paint(lines&mask(air),'233647')
Image.fromarray(pic).save('FX60.png');thumb('preview60',pic)
mark=np.zeros((H,W,4),np.uint8);mark[occ>0]=(222,60,127,75);mark[(occ&lines)>0]=(199,27,109,225)
Image.fromarray(mark).save('guess.png')
target=(cv.cvtColor(pic,cv.COLOR_RGB2GRAY)<128)&(occ==0)
valid=orig>0
diff=np.full_like(pic,249);diff[valid&target]=[42,84,103];diff[valid&~target]=[215,48,68];diff[~valid&target]=[19,163,110];diff[occ>0]=[233,205,225]
Image.fromarray(diff).save('diff.png')
measures=[]
for nm,a,b,c,d in [('전체',0,0,984,803)]+regions:
 sl=np.s_[round(b*F):round(d*F),round(a*F):round(c*F)]
 t=target[sl];v=valid[sl];i=(t&v).sum();u=(t|v).sum();measures.append([nm,int(i),int(u),round(i/u*100,2)])
print(measures);Path('scores.json').write_text(json.dumps(measures))
