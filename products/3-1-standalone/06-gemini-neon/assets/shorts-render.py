import math, subprocess, wave, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W,H,FPS=1080,1920,24
FB="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FR="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
def font(s,bold=True): return ImageFont.truetype(FB if bold else FR,s,index=0)

VOICE_DUR=[5.717417,8.976667,7.31,6.865583,4.643333,6.56925]
PAD=0.35
STARTS=[]; _t=0.0
for d in VOICE_DUR:
    STARTS.append(_t); _t+=d+PAD
DUR=_t
print("DUR",DUR,"starts",STARTS)

# title lines, subtitle lines, kind
SCENES=[
 ("諦めない。\n出しゃばらない。","強いモデルより","諦めない・出しゃばらない","balance"),
 ("Neon vs Carbon","過小対応 43%減","過剰介入 13%減","bars1"),
 ("Helium","出力トークン 40%以上減","最高スコアに並ぶ","bars2"),
 ("毎日使う、という訓練","エンジニア10万人超が毎日","毎日のブラインドテスト","people"),
 ("数字をどこまで信じるか","数字はGoogle側の発表","第三者の再現結果ではない","caution"),
 ("新しい物差し","「諦める」と「出しゃばる」を測る","詳しくは記事で","scale"),
]
ATTR=["","※Google公式発表（Carbon比）","※Google公式発表","※Google公式発表","※第三者再現なし","※数字はGoogle公式発表"]

# background gradient precompute (deep violet navy)
px=np.zeros((H,W,3),dtype=np.uint8)
for y in range(H):
    k=y/H
    px[y,:,0]=int(26+22*k); px[y,:,1]=int(18+10*k); px[y,:,2]=int(54+30*(1-k))
BG=Image.fromarray(px)

def rounded(d,box,r,fill,outline=None,width=1):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def center(d,y,text,f,fill,spacing=14):
    d.multiline_text((W//2,y),text,font=f,fill=fill,anchor="ma",align="center",spacing=spacing)

def bar(d,x,y,w,label,valtxt,frac,col,prog):
    d.text((x,y),label,font=font(40),fill=(235,230,255,255))
    d.text((x+w,y-6),valtxt,font=font(52),fill=col,anchor="ra")
    rounded(d,[x,y+62,x+w,y+104],21,(255,255,255,45))
    bw=max(42,int(w*frac*min(1,prog)))
    rounded(d,[x,y+62,x+bw,y+104],21,col)

def frame(t):
    img=BG.copy(); d=ImageDraw.Draw(img,"RGBA")
    for i in range(80):
        x=(i*167+53)%W; y=(i*197+29)%1280; r=2+(i%3)
        a=70+int(60*math.sin(t*2.2+i*1.7))
        d.ellipse([x-r,y-r,x+r,y+r],fill=(190,160,255,max(25,a)))
    # badge
    rounded(d,[320,80,760,146],33,(150,110,255,255))
    center(d,93,"Gemini Neon 単発",font(36),(255,255,255,255))
    idx=max(i for i,s in enumerate(STARTS) if t>=s)
    local=t-STARTS[idx]; span=VOICE_DUR[idx]+PAD
    fade=min(1,local/0.35)
    alpha=int(255*fade); slide=int((1-min(1,local/0.4))*34)
    title,sub1,sub2,kind=SCENES[idx]
    center(d,190+slide,title,font(80),(248,244,255,alpha),spacing=16)
    prog=min(1,max(0,(local-0.3)/1.6))
    # data panel 500..960
    rounded(d,[80,500,1000,960],40,(255,255,255,26),outline=(190,160,255,120),width=3)
    if kind=="balance":
        for j,(lab,col) in enumerate([("諦める", (120,220,255,255)),("出しゃばる",(255,170,220,255))]):
            cx=330+j*420; cy=690+int(18*math.sin(t*2.4+j*3.14))
            d.ellipse([cx-105,cy-105,cx+105,cy+105],fill=col)
            d.text((cx,cy),lab,font=font(36),fill=(40,25,70,255),anchor="mm")
        d.line([330,840,750,840],fill=(255,255,255,180),width=8)
        d.polygon([(540,840),(505,900),(575,900)],fill=(255,217,122,255))
        center(d,905,"釣り合いを測る",font(40),(255,240,210,255))
    elif kind=="bars1":
        bar(d,140,585,800,"過小対応（諦める）","-43%",0.43,(120,220,255,255),prog)
        bar(d,140,770,800,"過剰介入（出しゃばる）","-13%",0.13,(255,170,220,255),prog)
    elif kind=="bars2":
        bar(d,140,600,800,"出力トークン","-40%以上",0.40,(140,255,205,255),prog)
        center(d,790,"Hydrogenの最高スコアに並ぶ",font(46),(248,244,255,255))
        center(d,862,"（標準の思考設定）",font(36),(210,200,240,255))
    elif kind=="people":
        center(d,545,"10万人超",font(120),(255,217,122,255))
        center(d,700,"Googleのエンジニアが毎日使う",font(44),(248,244,255,255))
        for j in range(7):
            cx=240+j*100; on=(t*2+j)%7<3
            d.ellipse([cx-34,815,cx+34,883],fill=(150,110,255,255) if on else (255,255,255,60))
            d.text((cx,849),"日",font=font(34),fill=(255,255,255,255),anchor="mm")
    elif kind=="caution":
        rounded(d,[150,575,930,790],36,(255,217,122,255))
        center(d,615,"Google側の発表",font(64),(90,58,12,255))
        center(d,700,"第三者の再現結果ではない",font(46),(90,58,12,255))
        center(d,830,"物差しの選び方を見る",font(44),(248,244,255,255))
    elif kind=="scale":
        d.line([200,700,880,700],fill=(255,255,255,200),width=10)
        for j,(lab,col) in enumerate([("諦める",(120,220,255,255)),("出しゃばる",(255,170,220,255))]):
            cx=280+j*520; cy=700+int(16*math.sin(t*2.4+j*3.14))
            d.line([cx,700,cx,cy+70],fill=(255,255,255,160),width=5)
            d.ellipse([cx-86,cy+45,cx+86,cy+217],fill=col)
            d.text((cx,cy+131),lab,font=font(34),fill=(40,25,70,255),anchor="mm")
        d.polygon([(540,640),(500,710),(580,710)],fill=(255,217,122,255))
    if ATTR[idx]:
        d.text((W//2,985),ATTR[idx],font=font(34),fill=(215,205,245,255),anchor="ma")
    # maru: clear zone y 1040..1360 (below panel/attr, above subtitle 1410)
    targets=[270,450,630,790,630,540]
    if idx==0: mx=targets[0]
    else:
        k=min(1,local/0.8); k=k*k*(3-2*k); mx=targets[idx-1]+(targets[idx]-targets[idx-1])*k
    bounce=abs(math.sin(t*3.2))*24
    my=1200-bounce; r=100
    d.ellipse([mx-82,1312,mx+82,1344],fill=(0,0,0,90))
    for rr in range(r,0,-4):
        k=rr/r
        col=(int(255-35*(1-k)),int(183-38*(1-k)),int(158-30*(1-k)),255)
        d.ellipse([mx-rr,my-rr,mx+rr,my+rr],fill=col)
    d.ellipse([mx-58,my-74,mx-8,my-32],fill=(255,225,205,150))
    for ex in (-34,34):
        d.ellipse([mx+ex-9,my-13,mx+ex+9,my+13],fill=(60,40,35,255))
    d.arc([mx-19,my+8,mx+19,my+40],start=15,end=165,fill=(60,40,35,255),width=6)
    # subtitle box
    rounded(d,[60,1410,1020,1670],36,(255,250,242,244))
    center(d,1446,sub1,font(54),(52,36,86,alpha))
    center(d,1536,sub2,font(52),(110,70,190,alpha))
    rounded(d,[90,1745,990,1765],10,(255,255,255,60))
    rounded(d,[90,1745,90+max(22,900*min(1,t/DUR)),1765],10,(190,160,255,255))
    if t<0.4 or t>DUR-0.5:
        a=int(255*(1-min(t/0.4,(DUR-t)/0.5,1)))
        ov=Image.new("RGBA",(W,H),(0,0,0,max(0,a)))
        img=Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB")
    return img

os.makedirs("/tmp/gemini-neon/work",exist_ok=True)
# scene stills (mid-scene)
for i,s in enumerate(STARTS):
    frame(s+VOICE_DUR[i]/2).save(f"/tmp/gemini-neon/work/scene{i+1}.png")

# --- BGM: self-composed, bright 132bpm C-G-Am-F ---
sr=48000; n=int(sr*DUR); tt=np.arange(n)/sr
bpm=132; beat=60/bpm; bar_len=beat*4
chords=[[261.63,329.63,392.00],[196.00,246.94,293.66],[220.00,261.63,329.63],[174.61,220.00,261.63]]
roots=[130.81,98.00,110.00,87.31]
bgm=np.zeros(n)
for bi in range(int(DUR/bar_len)+1):
    ch=chords[bi%4]; root=roots[bi%4]; start=int(bi*bar_len*sr)
    L=int(bar_len*sr)
    for f in ch:
        seg=np.sin(2*np.pi*f*tt[:L])*0.045+np.sin(2*np.pi*f*2*tt[:L])*0.012
        env=np.minimum(1,np.arange(L)/(0.08*sr))*np.minimum(1,(L-np.arange(L))/(0.15*sr))
        e=min(n,start+L); bgm[start:e]+=seg[:e-start]*env[:e-start]
    notes=ch+[ch[0]*2,ch[1]*2,ch[2]*2,ch[0]*4]
    for s in range(16):
        st=int((bi*bar_len+s*beat/4)*sr); ln=int(beat/4*sr*1.8)
        if st>=n: break
        f=notes[s%len(notes)]*2; seg_t=np.arange(min(ln,n-st))/sr
        bgm[st:st+len(seg_t)]+=(np.sin(2*np.pi*f*seg_t)*0.11+np.sin(2*np.pi*f*2*seg_t)*0.035)*np.exp(-seg_t*7)
    for s in range(8):
        st=int((bi*bar_len+s*beat/2)*sr); ln=int(beat/2*sr)
        if st>=n: break
        seg_t=np.arange(min(ln,n-st))/sr
        bgm[st:st+len(seg_t)]+=np.sin(2*np.pi*root*(2 if s%4==3 else 1)*seg_t)*0.16*np.exp(-seg_t*4)
        if s%2==0:
            ln2=int(0.14*sr); seg2=np.arange(min(ln2,n-st))/sr
            bgm[st:st+len(seg2)]+=np.sin(2*np.pi*(110-55*seg2/0.14)*seg2)*0.28*np.exp(-seg2*18)
        else:
            ln2=int(0.05*sr); rng=np.random.default_rng(bi*10+s)
            noise=np.diff(np.concatenate([[0],rng.standard_normal(min(ln2,n-st))]))
            bgm[st:st+len(noise)]+=noise*0.05*np.exp(-np.arange(len(noise))/(0.015*sr))
bgm*=np.minimum(1,tt/0.5)*np.minimum(1,(DUR-tt)/1.2)
bgm*=0.5/max(0.001,np.max(np.abs(bgm)))

# --- voice track assembly ---
voice=np.zeros(n)
for i in range(6):
    raw=subprocess.run(["ffmpeg","-v","error","-i",os.path.expanduser(f"~/workspace/gemini-neon-shorts/voice-{i+1}.mp3"),
                        "-ac","1","-ar",str(sr),"-f","s16le","-"],capture_output=True,check=True).stdout
    a=np.frombuffer(raw,dtype=np.int16).astype(np.float64)/32768.0
    st=int((STARTS[i]+0.15)*sr); e=min(n,st+len(a))
    voice[st:e]+=a[:e-st]
    print(i+1,"voice samples",len(a)/sr)
vrms=np.sqrt(np.mean(voice[voice!=0]**2)); brms=np.sqrt(np.mean(bgm**2))
# scale BGM to ~13dB under voice RMS
bgm*= (vrms*10**(-13/20))/brms
print("voice rms db",20*np.log10(vrms),"bgm rms db",20*np.log10(np.sqrt(np.mean(bgm**2))))
mix=np.column_stack([voice+bgm, voice+bgm*0.96])
peak=np.max(np.abs(mix)); print("mix peak",peak)
if peak>0.89: mix*=0.89/peak
with wave.open("/tmp/gemini-neon/work/mix.wav","wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
    wf.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())

proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
                       "-an","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium",
                       "/tmp/gemini-neon/work/silent.mp4"],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for i in range(int(DUR*FPS)):
    proc.stdin.write(frame(i/FPS).tobytes())
proc.stdin.close(); proc.wait()
print("silent",proc.returncode)
