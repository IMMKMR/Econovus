"""Seamless 8 s loop from the client's own canopy photo: wind sway, leaf flutter, moving light."""
import numpy as np, subprocess, sys
from PIL import Image, ImageFilter
try: import cv2
except ImportError: cv2=None
print('cv2', bool(cv2))
N=1200; FPS=30; T=8*FPS; W='F:/COVANA/Econovus/website-v2/'
src=Image.open(W+'assets/images/sustainability-forest.png').convert('RGB').resize((N,N),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2))
im=np.asarray(src).astype(np.float32)/255
rng=np.random.default_rng(4)
def noise(c):
    k=np.kron(rng.random((c+3,c+3)).astype(np.float32),1) if False else rng.random((c,c)).astype(np.float32)
    a=np.asarray(Image.fromarray((k*255).astype('uint8')).resize((N,N),Image.BICUBIC)).astype(np.float32)/255; return (a-a.mean())/a.std()
hsv=np.asarray(src.convert('HSV')).astype(np.float32)/255
leaf=((hsv[...,0]>.14)&(hsv[...,0]<.5)&(hsv[...,2]>.13)).astype(np.float32)          # foliage moves, trunks mostly hold still
leaf=np.asarray(Image.fromarray((leaf*255).astype('uint8')).filter(ImageFilter.GaussianBlur(16))).astype(np.float32)/255
yy,xx=np.mgrid[0:N,0:N].astype(np.float32); c=N/2
rad=np.clip(np.hypot(xx-c,yy-c)/(N*.62),0,1); sway=(1-rad*.75)                        # tree tops (centre) swing more than the bases
ph=[noise(4)*1.1,noise(5)*1.2,noise(11)*1.6,noise(13)*1.6,noise(46)*2.6,noise(52)*2.6]; am=noise(7)*.25+1
lum=im@np.array([.3,.59,.11],np.float32); glow=np.clip((lum-.5)/.4,0,1)
glow=np.asarray(Image.fromarray((glow*255).astype('uint8')).filter(ImageFilter.GaussianBlur(14))).astype(np.float32)/255
ang=np.arctan2(yy-c*.96,xx-c*1.06); rays=[np.sin(ang*9+ph[0]),np.sin(ang*14+ph[1])]
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{N}x{N}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','slow','-crf','25','-pix_fmt','yuv420p','-movflags','+faststart','-an',W+'public/videos/nature.mp4'],stdin=subprocess.PIPE)
for f in range(T):
    t=2*np.pi*f/T; s=np.sin
    dx=9*sway*am*s(t+ph[0])+leaf*(3.4*s(2*t+ph[2])+1.5*s(5*t+ph[4])); dy=6*sway*am*s(t+1.1+ph[1])+leaf*(2.8*s(2*t+.7+ph[3])+1.4*s(6*t+ph[5]))
    o=cv2.remap(im,xx+dx,yy+dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    l=.5+.28*s(t+rays[0]*1.4)+.22*s(2*t+rays[1]*1.6); g=cv2.remap(glow,xx+dx,yy+dy,cv2.INTER_LINEAR)
    o=o*(.95+.1*l[...,None])+(g*l)[...,None]*np.array([.2,.17,.08],np.float32)
    p.stdin.write((np.clip(o,0,1)*255).astype(np.uint8).tobytes())
p.stdin.close(); print('ffmpeg',p.wait())
