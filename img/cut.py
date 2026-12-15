import sys
from PIL import Image, ImageFilter
from collections import deque
src,dst=sys.argv[1],sys.argv[2]
im=Image.open(src).convert('RGBA');W,H=im.size;px=im.load()
def wh(p,t=28):return p[0]>255-t and p[1]>255-t and p[2]>255-t
seen=bytearray(W*H);q=deque()
for x in range(W):
  for y in (0,H-1): q.append((x,y))
for y in range(H):
  for x in (0,W-1): q.append((x,y))
while q:
  x,y=q.popleft();i=y*W+x
  if seen[i]: continue
  seen[i]=1
  if not wh(px[x,y]): continue
  px[x,y]=(255,255,255,0)
  for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
    nx,ny=x+dx,y+dy
    if 0<=nx<W and 0<=ny<H and not seen[ny*W+nx]: q.append((nx,ny))
a=im.split()[3].filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
im.putalpha(a)
im=im.crop(im.getbbox())
im.thumbnail((560,560),Image.LANCZOS)
im.save(dst,optimize=True);print(dst,im.size)
