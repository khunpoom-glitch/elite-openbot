#!/usr/bin/env python3
"""ถอดเสียงพากย์ด้วย ElevenLabs STT แล้วเทียบกับบท ก่อนส่งรีวิว
ใช้: python3 -I stt_check.py <voice.mp3> <narration.txt> [--key-file <path>]
 key: ตัวแปร ELEVENLABS_API_KEY หรือ --key-file (ห้ามพิมพ์ key ลงไฟล์หรือ log)
ผล: ความตรง (%) + จุดที่ต่าง และบันทึก <voice>_stt.txt ; ต่ำกว่า 97% = FAIL ต้องฟัง/แก้ก่อนส่ง
"""
import sys,os,json,re,argparse,difflib,subprocess
ap=argparse.ArgumentParser(); ap.add_argument("audio"); ap.add_argument("script"); ap.add_argument("--key-file"); ap.add_argument("--min",type=float,default=97.0)
a=ap.parse_args()
key=open(a.key_file).read().strip() if a.key_file else os.environ.get("ELEVENLABS_API_KEY","")
if not key: sys.exit("ไม่มี ELEVENLABS_API_KEY — แจ้งหัวหน้าแผนก (Social Media Manager)")
cfg="model_id=scribe_v1"
r=subprocess.run(["curl","-s","-H",f"xi-api-key: {key}","-F","model_id=scribe_v1","-F","language_code=tha","-F",f"file=@{a.audio}","https://api.elevenlabs.io/v1/speech-to-text"],capture_output=True)
d=json.loads(r.stdout or b"{}")
if "text" not in d: sys.exit(f"STT ไม่สำเร็จ: {str(d)[:300]}")
heard=d["text"]; open(os.path.splitext(a.audio)[0]+"_stt.txt","w",encoding="utf-8").write(heard)
norm=lambda s: re.sub(r"[\s\.\,\!\?\"'“”‘’…\-–—:;()\[\]]","",s).replace("ๆ","")
s1,s2=norm(open(a.script,encoding="utf-8").read()),norm(heard)
sm=difflib.SequenceMatcher(None,s1,s2,autojunk=False); score=sm.ratio()*100
print(f"ความตรงกับบท: {score:.1f}% ({'PASS' if score>=a.min else 'FAIL'} เกณฑ์ {a.min}%)")
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!="equal": print(f"- {op}: บท「{s1[max(0,i1-8):i2+8]}」 เสียง「{s2[max(0,j1-8):j2+8]}」")
print("หมายเหตุ: STT ถอดตัวเลข/ศัพท์อังกฤษต่างรูปได้ (เช่น 9 กับ เก้า) ให้ดูจุดต่างแล้วตัดสินเอง")
sys.exit(0 if score>=a.min else 1)
