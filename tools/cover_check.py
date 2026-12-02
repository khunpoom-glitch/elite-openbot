#!/usr/bin/env python3
"""ตรวจปกเป็นตัวเลข (ไม่ต้องติดตั้งไลบรารี ใช้ ffmpeg)
ใช้: python3 -I cover_check.py <cover.png> [--spec spec.json] [--platform tiktok|reels|all] [--history <โฟลเดอร์ปกเก่า>]
spec.json (Cover Designer เขียนคู่กับปก):
 {"text_boxes":[{"role":"main","text":"...","bbox":[x,y,w,h],"font_px":140,"fg":"#F5EBDD","bg":"#171717"}, ...]}
 role: main = ข้อความหลัก (>=120px) อื่น ๆ >=56px ; ถ้าไม่ใส่ fg/bg จะสุ่มวัดสีจากภาพในกรอบ (ค่าประมาณ)
ผล: PASS/WARN/FAIL ต่อข้อ + ไฟล์ <ชื่อ>_thumb160.png สำหรับดูด้วยตาว่ายังอ่านออก
"""
import sys,os,json,struct,subprocess,argparse,glob
W,H=1080,1920
# พื้นที่ปลอดภัยค่าเริ่มต้นของทีม (px บนภาพ 1080x1920) top,bottom,left,right — ปรับได้ถ้าแอปเปลี่ยน
SAFE={"tiktok":(150,480,60,150),"reels":(220,420,60,120)}
def run(a): return subprocess.run(a,capture_output=True).stdout
def size(p):
    o=run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",p]).decode().strip()
    w,h=o.split(",")[:2]; return int(w),int(h)
def rgb(p,w,h):
    return run(["ffmpeg","-v","error","-i",p,"-vf",f"scale={w}:{h}","-f","rawvideo","-pix_fmt","rgb24","-"])
def lum(c):
    def ch(v):
        v/=255; return v/12.92 if v<=0.03928 else ((v+0.055)/1.055)**2.4
    r,g,b=c; return 0.2126*ch(r)+0.7152*ch(g)+0.0722*ch(b)
def hexc(s): s=s.lstrip("#"); return tuple(int(s[i:i+2],16) for i in (0,2,4))
def ratio(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)
def dhash(p):
    raw=run(["ffmpeg","-v","error","-i",p,"-vf","scale=9:8,format=gray","-f","rawvideo","-"])
    return [1 if raw[r*9+c]>raw[r*9+c+1] else 0 for r in range(8) for c in range(8)] if len(raw)>=72 else None
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("cover"); ap.add_argument("--spec"); ap.add_argument("--platform",default="all"); ap.add_argument("--history")
    a=ap.parse_args(); res=[]
    def R(level,msg): res.append((level,msg))
    w,h=size(a.cover)
    R("PASS" if (w,h)==(W,H) else "FAIL",f"ขนาดภาพ {w}x{h} (ต้อง {W}x{H})")
    boxes=json.load(open(a.spec,encoding="utf-8")).get("text_boxes",[]) if a.spec else []
    if not boxes: R("WARN","ไม่มี spec.json — ตรวจพื้นที่ปลอดภัย ขนาดตัวอักษร และ contrast ไม่ได้")
    px=rgb(a.cover,W,H) if boxes else b""
    plats=list(SAFE) if a.platform=="all" else [a.platform]
    for i,b in enumerate(boxes,1):
        x,y,bw,bh=b["bbox"]; name=f"กล่อง {i} ({b.get('role','other')}: {b.get('text','')[:20]})"
        for pl in plats:
            t,bo,l,r=SAFE[pl]
            ok= y>=t and y+bh<=H-bo and x>=l and x+bw<=W-r
            R("PASS" if ok else "FAIL",f"{name} อยู่ในพื้นที่ปลอดภัย {pl} (บน{t}/ล่าง{bo}/ซ้าย{l}/ขวา{r})")
        need=120 if b.get("role")=="main" else 56; fp=b.get("font_px",0)
        R("PASS" if fp>=need else "FAIL",f"{name} ขนาดตัวอักษร {fp}px (ต้อง ≥{need})")
        if b.get("fg") and b.get("bg"):
            cr=ratio(hexc(b["fg"]),hexc(b["bg"])); src="จากสีใน spec"
        else:
            cols=[]
            for yy in range(max(0,y),min(H,y+bh),4):
                for xx in range(max(0,x),min(W,x+bw),4):
                    o=(yy*W+xx)*3; cols.append(tuple(px[o:o+3]))
            cols.sort(key=lum); n=max(1,len(cols)//10)
            dark=tuple(sum(c[k] for c in cols[:n])//n for k in range(3)); light=tuple(sum(c[k] for c in cols[-n:])//n for k in range(3))
            cr=ratio(dark,light); src="วัดจากภาพ (ประมาณ)"
        R("PASS" if cr>=4.5 else "FAIL",f"{name} contrast {cr:.1f}:1 {src} (ต้อง ≥4.5:1)")
    thumb=os.path.splitext(a.cover)[0]+"_thumb160.png"
    subprocess.run(["ffmpeg","-v","error","-y","-i",a.cover,"-vf","scale=160:-1",thumb])
    R("WARN",f"ดูด้วยตาที่ขนาด 160px ว่ายังอ่านข้อความหลักออก: {thumb}")
    if a.history:
        me=dhash(a.cover); me_real=os.path.realpath(a.cover)
        old=[p for p in glob.glob(os.path.join(a.history,"*.png"))+glob.glob(os.path.join(a.history,"*.jpg"))
             if os.path.realpath(p)!=me_real and "_thumb160" not in p and "preview" not in p]
        old=sorted(old,key=os.path.getmtime)[-3:]
        if not old: R("WARN","ไม่มีปกเก่าให้เทียบ")
        for p in old:
            d=sum(x!=y for x,y in zip(me,dhash(p)))
            R("PASS" if d>=12 else ("WARN" if d>=8 else "FAIL"),f"ต่างจากปกเก่า {os.path.basename(p)}: {d}/64 (≥12 ผ่าน, <8 ซ้ำ)")
    for lv,m in res: print(f"[{lv}] {m}")
    fails=sum(1 for lv,_ in res if lv=="FAIL"); print(f"\nสรุป: FAIL {fails} | WARN {sum(1 for lv,_ in res if lv=='WARN')}")
    sys.exit(1 if fails else 0)
main()
