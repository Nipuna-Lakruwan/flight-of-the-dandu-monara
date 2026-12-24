# real heights -> one small picture: R,G height, B rivers. Projection: 1 cell = 0.5 km, centre 80.75E 7.87N
import numpy as np, heapq, math, time
from PIL import Image, ImageFilter
M=np.zeros((1024,768))
for i,x in enumerate((184,185,186)):
    for j,y in enumerate((120,121,122,123)):
        a=np.asarray(Image.open(f'_src/tiles/{x}-{y}.png').convert('RGB')).astype(float)
        M[j*256:j*256+256,i*256:i*256+256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
W,H=580,944; KX=111.32*math.cos(math.radians(7.87)); KY=110.6
xs=(np.arange(W)-W/2+.5)*.5; zs=(np.arange(H)-H/2+.5)*.5
lon=80.75+xs/KX; lat=7.87-zs/KY
px=((lon+180)/360*256-184)*256-.5; r=np.radians(lat); py=((1-np.arcsinh(np.tan(r))/np.pi)*128-120)*256-.5
def samp(M,py,px):
    y0=np.clip(np.floor(py).astype(int),0,1022); x0=np.clip(np.floor(px).astype(int),0,766); fy=np.clip(py-y0,0,1)[:,None]; fx=np.clip(px-x0,0,1)[None]
    g=lambda a,b:M[np.ix_(a,b)]
    return (g(y0,x0)*(1-fx)+g(y0,x0+1)*fx)*(1-fy)+(g(y0+1,x0)*(1-fx)+g(y0+1,x0+1)*fx)*fy
h=samp(M,py,px); print('lon',lon[0],lon[-1],'lat',lat[-1],lat[0],'max',h.max(),'land',(h>0).mean())
np.save('_src/h.npy',h)
im=np.zeros((H,W,3),np.uint8); im[...,2]=np.where(h>0,40,150); im[...,1]=np.where(h>0,np.clip(80+h/12,0,255),60); im[...,0]=np.where(h>0,np.clip(h/10,0,255),0); im[(h>-1.2)&(h<=0)]=[255,220,0]
Image.fromarray(im).save('_src/view.png')
# ---- tidy: drop specks, build the shoals, restore sharp peaks
def cell(la,lo): return (-(la-7.87)*KY/.5+H/2-.5,(lo-80.75)*KX/.5+W/2-.5)
land=h>0; lab=np.zeros((H,W),int); n=0; size=[0]
for j in range(H):
    for i in range(W):
        if land[j,i] and not lab[j,i]:
            n+=1; st=[(j,i)]; lab[j,i]=n; c=0
            while st:
                a,b=st.pop(); c+=1
                for da in(-1,0,1):
                    for db in(-1,0,1):
                        p,q=a+da,b+db
                        if 0<=p<H and 0<=q<W and land[p,q] and not lab[p,q]: lab[p,q]=n; st.append((p,q))
            size.append(c)
size=np.array(size); JJ,II=np.mgrid[0:H,0:W]; h[((size[lab]<25)|((size[lab]<400)&(JJ>230)))&land]=-6; h[(~land)&(h>-.3)]=-.3
JJ,II=np.mgrid[0:H,0:W]
sh=(~land)&(h>-1.5)&(II<66)&(JJ>176)&(JJ<218); h[sh&(np.sin(II*.9+JJ*.4)>-.35)]=2.5
for la,lo,m,s in((6.8096,80.4994,2243,430),(7.436,80.866,1310,420),(8.115,80.655,766,230),(7.0008,80.7734,2524,190),(7.957,80.760,215,30)):
    cj,ci=cell(la,lo); d=np.hypot(JJ-cj,II-ci)*.5; h=np.maximum(h,m-s*d)
# ---- rivers: fill pits, send every drop downhill, count what passes
t=time.time(); f=h.copy(); done=h<=0; Q=[]; to=np.full((H,W),-1); order=[]
for j in range(H):
    for i in range(W):
        if done[j,i]:
            if any(0<=j+a<H and 0<=i+b<W and h[j+a,i+b]>0 for a in(-1,0,1) for b in(-1,0,1)): Q.append((h[j,i],j,i))
heapq.heapify(Q)
while Q:
    z,j,i=heapq.heappop(Q)
    if h[j,i]>0: order.append((j,i))
    for a in(-1,0,1):
        for b in(-1,0,1):
            p,q=j+a,i+b
            if 0<=p<H and 0<=q<W and not done[p,q]: done[p,q]=True; f[p,q]=max(h[p,q],z+.01); to[p,q]=j*W+i; heapq.heappush(Q,(f[p,q],p,q))
acc=np.ones(H*W); T=to.ravel()
for j,i in reversed(order):
    k=j*W+i
    if T[k]>=0: acc[T[k]]+=acc[k]
acc=acc.reshape(H,W); riv=np.clip((np.log(acc)-math.log(700))/(math.log(16000)-math.log(700)),0,1)*(h>0)
riv=np.where(riv>0,.45+.55*riv,0)
R=np.asarray(Image.fromarray((riv*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.75))).astype(float)/255*1.5
for la,lo,ra,rb in((7.90,80.97,1.3,3.4),(8.02,80.55,1.9,3.2),(8.03,80.89,2.6,2),(8.15,80.92,2,1.8),(7.20,81.53,4,2.6),(7.24,80.79,3,1),(7.20,80.93,3.2,1.2),(6.45,80.85,1.9,3),(8.352,80.415,1.2,1.7),(7.65,81.22,2.4,2.8),(8.80,80.76,2,2),(8.37,80.99,1.7,2),(8.86,80.02,2.7,2.4),(7.70,81.02,1.6,1.4)):
    cj,ci=cell(la,lo); d=np.hypot((JJ-cj)*.5/rb,(II-ci)*.5/ra)+.12*np.sin(JJ*1.3)*np.cos(II*1.1); R=np.maximum(R,np.clip(2.6-2*d,0,1))
for k in range(300): # Batticaloa lagoon: too narrow for the height data, laid in 2.6 km behind the coast
    la=7.40+.37*k/299; cj,ci=cell(la,81.7); c0=int(cj); e=max(i for i in range(W) if h[c0,i]>0 and i<W-20); ci=e-5.2-1.5*math.sin(k*.05); wd=.75+.35*math.sin(k*.09); d=np.hypot((JJ-cj)*.5,(II-ci)*.5); R=np.maximum(R,np.clip(2.4-1.6*d/wd,0,1)); h=np.where((d<wd*1.6)&(h>0),np.minimum(h,3),h)
R=np.clip(R,0,1)*(h>0); print('rivers',round(time.time()-t,1),'s',(R>.4).sum())
v=np.clip((np.maximum(h,-60)+60)*2,0,65535).round().astype(int); out=np.zeros((H,W,3),np.uint8); out[...,0]=v>>8; out[...,1]=v&255; out[...,2]=(R*15).round()*17
Image.fromarray(out).save('_src/map.png',optimize=True)
import base64,os; b=base64.b64encode(open('_src/map.png','rb').read()).decode(); open('map.js','w',newline='\n').write(f"/* Sri Lanka, 0.5 km per cell, made by _src/map.py from open elevation data. R,G: height in half metres + 60 m. B: rivers and tanks */\nconst MAP={{w:{W},h:{H},src:'data:image/png;base64,{b}'}};\n")
print('map.js KB',os.path.getsize('map.js')//1024)
im[...]=0; im[h>0]=[60,110,60]; im[...,0]=np.maximum(im[...,0],np.clip(h/12,0,200)); im[R>.4]=[80,160,255]; im[(h<=0)]=[10,30,70]; Image.fromarray(im).save('_src/view.png')
