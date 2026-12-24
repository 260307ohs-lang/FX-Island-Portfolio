from core58 import *
from scipy import ndimage as nd
colors={'1':'ff3636','2':'3396ff','3':'ffcb30','4':'2febd2','V':'50479a','J':'3f8881','RT1':'1447ff','RT2':'37d366','RT3':'c27f65','ST1':'00bcd4'}
def mask(k):
 b=np.array(list(bytes.fromhex(colors[k])))
 m=cv.inRange(raw,tuple(map(int,b-21)),tuple(map(int,b+21)))
 m[:int(238*F),:int(245*F)]=0;m[int(605*F):,int(862*F):]=0
 return m
if __name__=='__main__':
 for k in colors:
  m=mask(k);d=cv.distanceTransform(m,cv.DIST_L2,5)
  print(k,int(d.max()),[len(contours((d>i).astype('uint8'))) for i in [5,6,7,8,9,10,12]],len(contours(m)))
 im.crop((2040,1170,2460,1540)).save('det58.png')
