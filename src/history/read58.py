import zipfile,glob,io,openpyxl,fitz,numpy as np
from PIL import Image,ImageDraw
z=zipfile.ZipFile(glob.glob('*CAP*zip')[0])
def get(n):return Image.open(io.BytesIO(z.read(next(i for i in z.namelist() if i.endswith(n))))).convert('RGB')
im=get('FX_Master.png')
if __name__=='__main__':
 print(z.testzip(),im.size,sorted(im.getcolors(3000000),reverse=True)[:18]);im.resize((984,802)).save('m58.png')
 print(sum(1 for n in z.namelist() if '/02_GRID/' in n and n.endswith('.png')))
