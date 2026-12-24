import zipfile,glob,io,openpyxl,fitz,numpy as np
from PIL import Image,ImageDraw
im=Image.open('originals/FX_Master.png').convert('RGB')
