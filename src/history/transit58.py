from raildata58 import *
ink={};nodes=[]
for c in contours(cv.inRange(raw,(209,210,0),(255,255,28))):
 x,y,w,h=cv.boundingRect(c)
 if cv.contourArea(c)>1000 and x<5000:nodes.append([np.array([x+w/2,y+h/2]),set(),[],max(w,h)/2+15])
for k in colors:
 m=mask(k)
 ink[k]=[(cv.approxPolyDP(c,1.8,True)*3.8/F).round(2).flatten().tolist() for c in contours(m,cv.RETR_LIST) if cv.contourArea(c)>25]
 for p,l,a,r in nodes:
  x,y=p.astype(int);i=int(r)
  if i and m[y-i:y+i,x-i:x+i].sum()>255*60:l.add(k)
 for c in contours((cv.distanceTransform(m,cv.DIST_L2,5)>8.4).astype(np.uint8)):
  if cv.contourArea(c)<2:continue
  q=np.array(cv.minEnclosingCircle(c)[0])
  j=min(range(len(nodes)),key=lambda i:np.linalg.norm(nodes[i][0]-q)-nodes[i][3],default=None)
  if j!=None:
   p,l,a,r=nodes[j]
   if np.linalg.norm(p-q)<(r or (25 if k in l else 65)):
    l.add(k);a.append(q)
    if not r:nodes[j][0]=np.mean(a,0)
    continue
  nodes.append([q,{k},[q],0])
pickle.dump((ink,nodes),open('trans58','wb'));print(len(nodes),sum(len(l)>1 for p,l,a,r in nodes),[(p/F,l) for p,l,a,r in nodes if r])
