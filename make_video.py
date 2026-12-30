import json,sys,math,subprocess,os,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
from kokoro_onnx import Kokoro
ep=json.load(open(sys.argv[1]));preview=len(sys.argv)>2
W,H,F=1080,1920,30
def font(sz):
    p=subprocess.run(["fc-match","-f","%{file}","Lora"],capture_output=True,text=True).stdout
    return ImageFont.truetype(p,sz)
# Approved pronunciations (espeak-style phonemes). "banana" is a stand-in that is swapped after phonemizing.
LEX={"Tasawwuf":"təsˈʌvvʊf"}
def speak(k,text):
    import re
    hits=[]
    for w,p in LEX.items():
        text,n=re.subn(rf"\b{w}\b","banana",text,flags=re.I);hits+=[p]*n
    ph=k.tokenizer.phonemize(text,"en-us")
    for p in hits:
        assert "bɐnˈænə" in ph,ph
        ph=ph.replace("bɐnˈænə",p,1)
    print(ph) if hits else None
    return k.create(ph,voice=ep["voice"],speed=ep["speed"],is_phonemes=True)
wav=ep["slug"]+".wav";tj=ep["slug"]+".times.json"
if not os.path.exists(tj):
    k=Kokoro("kokoro.onnx","voices.bin");out=[np.zeros(int(24000*.2))];t=.2;T=[]
    for s in ep["segments"]:
        say=(s[2] if len(s)>2 and s[2] else s[0]).replace("\n"," ")
        a,sr=speak(k,say)
        d=len(a)/sr;T.append([t,t+d]);out+=[a,np.zeros(int(sr*s[1]))];t+=d+s[1]
    a=np.concatenate(out+[np.zeros(int(24000*1.5))])
    if ep.get("music","hijaz"):
        import music
        v=np.sqrt((a[np.abs(a)>.02]**2).mean())
        env=np.convolve(np.abs(a)>.02,np.ones(9600)/9600,"same")
        a=a+music.make(len(a)/24000,ep.get("music_seed",1),ep.get("music","hijaz"))*v*.17*(1.35-.45*np.clip(env*2,0,1))
    sf.write(wav,a/np.abs(a).max()*.85,24000);json.dump([T,len(a)/24000],open(tj,"w"))
T,D=json.load(open(tj));N=int(D*F);print("duration",round(D,1))
GOLD=(232,190,104);CR=(250,243,226)
def poly(c,r,n,rot):return [(c+r*math.cos(rot+2*math.pi*i/n),c+r*math.sin(rot+2*math.pi*i/n)) for i in range(n)]
S=1000
def ring(kind):
    im=Image.new("L",(S*2,S*2));d=ImageDraw.Draw(im);c=S
    if kind==0:
        for k in range(4):
            p=poly(c,900,4,k*math.pi/8);d.line(p+p[:2],fill=255,width=7,joint="curve")
        d.ellipse([c-960,c-960,c+960,c+960],outline=255,width=7)
    else:
        for k in range(2):
            p=poly(c,560,8,k*math.pi/8);d.line(p+p[:2],fill=255,width=7,joint="curve")
        for i in range(16):
            x,y=c+640*math.cos(i*math.pi/8),c+640*math.sin(i*math.pi/8);d.ellipse([x-12,y-12,x+12,y+12],fill=255)
    return im.resize((S,S),Image.LANCZOS)
R=[ring(0),ring(1)]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
v=yy/H;g=np.exp(-(((xx-W/2)/520)**2+((yy-820)/620)**2))
PAL={ # start-top, start-bottom, end-top, end-bottom
"dawn":[(7,14,30),(14,32,52),(8,40,38),(116,74,30)],
"garden":[(6,20,24),(10,38,40),(12,52,40),(70,92,44)],
"dusk":[(22,14,36),(44,24,52),(48,26,48),(128,66,44)],
"ocean":[(5,14,34),(8,34,60),(8,46,66),(36,104,108)]}
night,night2,dawn,dawn2=[np.array(c,np.float32) for c in PAL[ep.get("palette","dawn")]]
A=(night*(1-v[...,None])+night2*v[...,None]+g[...,None]*np.array([8,14,26]))
B=(dawn*(1-v[...,None])+dawn2*v[...,None]**2+g[...,None]*np.array([52,40,16]))
rng=np.random.default_rng(3);n=rng.normal(0,1.6,(H,W,1)).astype(np.float32)
A=Image.fromarray(np.clip(A+n,0,255).astype(np.uint8));B=Image.fromarray(np.clip(B+n,0,255).astype(np.uint8))
stars=Image.new("L",(W,H));d=ImageDraw.Draw(stars)
for _ in range(130):
    x,y=rng.integers(0,W),rng.integers(0,H);r=rng.random()*2+.6;d.ellipse([x-r,y-r,x+r,y+r],fill=int(rng.integers(60,200)))
def cap(s):
    txt=s[0];lay=Image.new("RGBA",(W,H));d=ImageDraw.Draw(lay);sz=84
    while max(d.textlength(l,font=font(sz)) for l in txt.split("\n"))>880:sz-=2
    sh=Image.new("L",(W,H));ImageDraw.Draw(sh).multiline_text((W/2,820),txt,font=font(sz),fill=235,anchor="mm",align="center",spacing=26)
    sh=sh.filter(ImageFilter.GaussianBlur(22)).point(lambda p:min(255,int(p*2.2)))
    lay.paste(Image.new("RGBA",(W,H),(4,14,18,255)),(0,0),sh)
    d.multiline_text((W/2,820),txt,font=font(sz),fill=CR+(255,),anchor="mm",align="center",spacing=26)
    if len(s)>3:d.text((W/2,1010),s[3],font=font(42),fill=GOLD+(255,),anchor="mm")
    return lay
caps=[cap(s) for s in ep["segments"]]
brand=Image.new("RGBA",(W,H));d=ImageDraw.Draw(brand);d.text((W/2,1440),"Lights of Divine Love",font=font(44),fill=GOLD+(220,),anchor="mm")
sm=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def frame(i):
    t=i/F;p=sm((t/D-.35)/.4)
    im=Image.blend(A,B,p)
    im.paste(CR,(0,0),stars.point(lambda q:int(q*(1-.75*p))))
    lvl=.20+.42*p+.03*math.sin(t*1.3)
    for j,(sp,sg) in enumerate(((3,1),(5,-1))):
        m=R[j].rotate(sg*sp*t,Image.BILINEAR).point(lambda q:int(q*lvl))
        im.paste(GOLD,(W//2-S//2,820-S//2),m)
    im.paste(brand,(0,0),brand)
    for (a,b),c in zip(T,caps):
        nx=[x for x,_ in T if x>a];e=nx[0] if nx else D-.6
        o=min(sm((t-a+.12)/.3),1-sm((t-e+.3)/.25))
        if o>0:im.paste(c,(0,0),c.getchannel("A").point(lambda q:int(q*o)))
    f=min(sm(.4+t/.15),sm((D-t)/.6))
    return im if f>=1 else Image.blend(Image.new("RGB",(W,H)),im,f)
if preview:
    ts=[T[1][0]+1,T[6][0]+1,T[7][0]+1,T[-1][0]+.8]
    s=Image.new("RGB",(540*4,960))
    for q,t in enumerate(ts):s.paste(frame(int(t*F)).resize((540,960)),(540*q,0))
    s.save("sheet.png");sys.exit()
o=ep["slug"]+".mp4"
P=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -i {wav} -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 48000 -movflags +faststart tmp.mp4".split(),stdin=subprocess.PIPE)
for i in range(N):P.stdin.write(frame(i).tobytes())
P.stdin.close();assert P.wait()==0;os.rename("tmp.mp4",o);print(o,os.path.getsize(o)/1e6,"MB")
