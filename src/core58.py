import sys
sys.path[:0]=['con58','deps48']
import cv2 as cv,shapely as s,json,math,shutil,pickle
from pathlib import Path
from read58 import *
cv.setNumThreads(3)
T=Path('58');T.mkdir(exist_ok=True)
raw=np.array(im);H,W=raw.shape[:2];F=W/984
def morph(a,k,mode=cv.MORPH_CLOSE):return cv.morphologyEx(a,mode,cv.getStructuringElement(cv.MORPH_ELLIPSE,(k,k)))
def contours(a,kind=cv.RETR_EXTERNAL):return cv.findContours(a,kind,cv.CHAIN_APPROX_SIMPLE)[0]
def thumb(n,a):Image.fromarray(cv.resize(a,(984,802),interpolation=cv.INTER_AREA)).save(n+'.png')
rows=list(openpyxl.load_workbook('originals/FX-03C.xlsx').active.values)[1:]
