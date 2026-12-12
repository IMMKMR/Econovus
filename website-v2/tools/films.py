"""Site films cut from the client's own pictures. The camera really travels: near things move faster than far ones."""
import numpy as np, cv2, subprocess, sys
from PIL import Image, ImageFilter
W='F:/COVANA/Econovus/website-v2/'; F=W+'public/figma/'; A=W+'assets/images/'
def load(p,crop=None,w=2000,sky=None):
    im=Image.open(p)
    if im.mode in('RGBA','P','LA'):
        im=im.convert('RGBA'); g=np.zeros((im.height,im.width,4),np.uint8); t=np.linspace(0,1,im.height)[:,None]
        g[...,:3]=(np.array([150,186,206])*(1-t)+np.array([232,238,232])*t)[:,None,:].astype(np.uint8) if True else 0; g[...,3]=255
        b=Image.fromarray(g); b.alpha_composite(im); im=b
    im=im.convert('RGB')
    if crop: W0,H0=im.size; im=im.crop(tuple(int(v*s) for v,s in zip(crop,(W0,H0,W0,H0))))
    h=int(im.height*w/im.width); im=im.resize((w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2)); return np.asarray(im)
def enc(name,w,h,fps,crf): return subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-c:v','libx264','-preset','slow','-crf',str(crf),'-pix_fmt','yuv420p','-movflags','+faststart','-an',W+'public/videos/'+name],stdin=subprocess.PIPE)
def film(name,shots,w=1600,h=900,fps=25,dur=5.0,fade=.9,crf=26):
    n=int(dur*fps); nf=int(fade*fps); tot=len(shots)*(n-nf); out=enc(name,w,h,fps,crf); cache={}
    gy,gx=np.mgrid[0:h,0:w].astype(np.float32)
    def frame(i,f):
        im,vx,vy,k0,k1,sway,z=shots[i]; H,Wd=im.shape[:2]; t=f/(n-1); t=t*.8+.2*(t*t*(3-2*t))
        s=min(Wd/w,H/h)/z; X=(gx-w/2)*s; Y=(gy-h/2)*s; cx=Wd/2; cy=H/2                  # cover-fit, with a little margin
        dx=X+cx-vx*Wd; dy=Y+cy-vy*H; r=np.hypot(dx,dy)/(H*.5); k=k0+(k1-k0)*t
        q=1/(1+k*r); x=vx*Wd+dx*q+sway*Wd*(t-.5)*np.minimum(r,1.4); y=vy*H+dy*q
        return cv2.remap(im,x.astype(np.float32),y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    for g in range(tot):
        i,f=divmod(g,n-nf); a=frame(i,f)
        if f<nf:                                                                             # dissolve from the previous shot; the last one dissolves into the first
            b=frame((i-1)%len(shots),n-nf+f); u=(f+1)/(nf+1); u=u*u*(3-2*u); a=cv2.addWeighted(a,u,b,1-u,0)
        out.stdin.write(a.tobytes())
    out.stdin.close(); print(name,out.wait(),tot/fps,'s',flush=True)
def mist():
    w,h,fps,T=1280,720,24,240; im=np.asarray(Image.open(A+'intro-bg.webp').convert('RGB').resize((w+80,int((w+80)*768/1376)),Image.LANCZOS)).astype(np.float32)
    rng=np.random.default_rng(7); o=enc('intro-forest.mp4',w,h,fps,29)
    def tile(c,r):                                                                          # horizontally tileable soft noise
        a=rng.random((r,c)).astype(np.float32); a=np.concatenate([a,a,a],1); b=cv2.resize(a,(w*3,h),interpolation=cv2.INTER_CUBIC)[:,w:2*w]; b=cv2.GaussianBlur(np.concatenate([b,b,b],1),(0,0),22)[:,w:2*w]; return (b-b.min())/(b.max()-b.min())
    n1,n2,n3=tile(5,4),tile(8,6),tile(14,9); gy=np.linspace(0,1,h,dtype=np.float32)[:,None]
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    for f in range(T):
        u=f/T; a=2*np.pi*u
        b=cv2.remap(im,(xx+40+16*np.sin(a)).astype(np.float32),(yy+(im.shape[0]-h)/2+8*np.cos(a)).astype(np.float32),cv2.INTER_LINEAR)
        m=np.roll(n1,int(w*u),1)*.5+np.roll(n2,-int(w*u),1)*.28+np.roll(n3,int(2*w*u),1)*.22
        m=np.clip((m-.46)/.34,0,1)[...,None]; b=b*(1-.5*m)+np.array([150,172,160],np.float32)*.5*m
        o.stdin.write(np.clip(b,0,255).astype(np.uint8).tobytes())
    o.stdin.close(); print('intro',o.wait(),flush=True)
mist()
film('about-film.mp4',[(load(F+'about-hero.png',(0,.1,1,1)),.56,.42,0,.34,.02,1.0),(load(F+'about-infra-floor.png',(0,.08,1,1)),.5,.46,.02,.3,-.035,1.0),(load(F+'about-validation.png',(0,.02,1,.92)),.5,.3,.22,0,.03,1.0)],dur=6)
film('home-film.mp4',[(load(F+'manufacturing-export.png',(.12,.0,.92,1),2200),.36,.4,0,.26,.02,1.0),(load(A+'factory-aerial.png',(0,.14,1,.9)),.5,.04,.0,.3,.04,1.0),(load(F+'manufacturing-people.png',(.06,0,.94,1),2200),.45,.32,.02,.32,-.02,1.0),(load(F+'solution-6.png',(0,.3,1,.95)),.42,.45,.0,.26,.05,1.0)],dur=5.2)
# lighter copy of the canopy loop
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',W+'public/videos/nature.mp4','-vf','scale=1080:1080','-c:v','libx264','-preset','slow','-crf','29','-pix_fmt','yuv420p','-movflags','+faststart','-an',W+'public/videos/n2.mp4'])
import os; os.replace(W+'public/videos/n2.mp4',W+'public/videos/nature.mp4')
for v in('nature','intro-forest','about-film','home-film'): print(v,os.path.getsize(f'{W}public/videos/{v}.mp4')//1024,'KB')
print('ALLDONE')
