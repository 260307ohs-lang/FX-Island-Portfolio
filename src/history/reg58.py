from core58 import *
f=fitz.open(glob.glob('*rode*')[0]);p=f[0]
pix=p.get_pixmap(matrix=fitz.Matrix(3,3),annots=False,colorspace=fitz.csGRAY)
u=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width)
v=cv.resize(cv.cvtColor(raw,cv.COLOR_RGB2GRAY),(1913,1560))
d=cv.SIFT_create(8000);a,A=d.detectAndCompute(u,None);b,B=d.detectAndCompute(v,None)
pairs=[x for x,y in cv.BFMatcher().knnMatch(A,B,k=2) if x.distance<.71*y.distance]
M,m=cv.estimateAffinePartial2D(np.float32([a[x.queryIdx].pt for x in pairs]),np.float32([b[x.trainIdx].pt for x in pairs]),ransacReprojThreshold=2)
print(M,len(pairs),m.sum())
paths=[]
for o in p.annots():
 if o.colors['stroke'][1]>.8:paths.append((np.vstack(o.vertices)*3@M[:,:2].T+M[:,2])*3)
print(len(paths))
pickle.dump(paths,open('r58','wb'))
pic=raw.copy()
for r in paths:cv.polylines(pic,[r.astype('int32')],False,(45,233,0),14)
thumb('reg58',pic)
