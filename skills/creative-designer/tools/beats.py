#!/usr/bin/env python3
"""Story structures helper (Content Team) — reads knowledge/story-structures/structures.json.

  beats.py list                                        all structures (id, length, goal)
  beats.py get <id> [--duration S] [--short] [--json]  beats with times scaled to S seconds
  beats.py prompt <id> --topic "..." [--duration S] [--short] [--no-examples] [--no-rules]
  beats.py check <script.json>                         compare a timed script with its structure
  beats.py validate                                    check structures.json itself (timing, ids)
  beats.py md                                          rebuild the .md files agents read

structures.json is the only source. The .md files are generated from it; edit the JSON, then run `md`:
  knowledge/story-structures-13.md            index: pick a structure + 12 principles (short)
  knowledge/story-structures/NN-<id>.md        one file per structure: beat table + extras
Scaling rule: new_time = round(time_at_standard * S / standard_duration_s, 1); pct stays the same.
--short uses a structure's short_version (e.g. Person Turn Story 60-90 s): keep the listed beats,
share the time by their original lengths.
Standard library only. Python 3.8+.
"""
import argparse
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "knowledge" / "story-structures" / "structures.json"
MD_PATH = ROOT / "knowledge" / "story-structures-13.md"
MD_DIR = ROOT / "knowledge" / "story-structures"


def load():
    with open(DATA_PATH, encoding="utf-8") as f:
        return json.load(f)


def find(data, sid):
    for st in data["structures"]:
        if st["id"] == sid or str(st["no"]) == str(sid):
            return st
    ids = ", ".join(s["id"] for s in data["structures"])
    sys.exit(f"ไม่พบโครง '{sid}' · ใช้ได้: {ids}")


def scale(st, duration=None):
    d0 = st["standard_duration_s"]
    d = d0 if duration is None else float(duration)
    k = d / d0
    out = []
    for b in st["beats"]:
        nb = dict(b)
        nb["start_s"] = round(b["start_s"] * k, 1)
        nb["end_s"] = round(b["end_s"] * k, 1)
        out.append(nb)
    return d, out


def short(st, duration=None):
    sv = st.get("short_version")
    if not sv:
        sys.exit(f"โครง {st['id']} ไม่มีฉบับสั้น (short_version)")
    d = float(duration) if duration is not None else (sv["duration_min_s"] + sv["duration_max_s"]) / 2
    keep = [b for b in st["beats"] if b["order"] in sv["beat_orders"]]
    total = sum(b["end_s"] - b["start_s"] for b in keep)
    out, t, acc = [], 0.0, 0.0
    for i, b in enumerate(keep, 1):
        acc += b["end_s"] - b["start_s"]
        end = d if i == len(keep) else round(acc / total * d, 1)
        nb = dict(b, order=i, source_order=b["order"], start_s=round(t, 1), end_s=end)
        nb["pct"] = round((end - t) / d * 100)
        out.append(nb)
        t = end
    return d, out


def timed(st, duration=None, use_short=False):
    sv = st.get("short_version")
    if not use_short and sv and duration is not None and float(duration) <= sv["duration_max_s"] * 1.5:
        print(f"(ข้อแนะนำ: {fmt(float(duration))} วิ สั้นสำหรับ {len(st['beats'])} beat · ลองเพิ่ม --short "
              f"ใช้ฉบับสั้น {len(sv['beat_orders'])} beat)", file=sys.stderr)
    return short(st, duration) if use_short else scale(st, duration)


def fmt(x):
    return str(int(x)) if float(x).is_integer() else f"{x:.1f}"


def role_name(data, rid):
    return next(r["name_en"] for r in data["roles"] if r["id"] == rid)


def cmd_list(data, _args):
    for st in data["structures"]:
        wrap = " · ครอบโครงอื่น" if st["wraps_other"] else ""
        sv = st.get("short_version")
        sv = f" · ฉบับสั้น {fmt(sv['duration_min_s'])}–{fmt(sv['duration_max_s'])} วิ (--short)" if sv else ""
        print(f"{st['no']:>2}. {st['id']:<22} {fmt(st['standard_duration_s']):>3} วิ  {st['goal_th']}{wrap}{sv}")
    for g in data.get("goal_map_extra", []):
        print(f"    {g['goal_th']}: {' หรือ '.join(g['structure_ids'])} ({g['note_th']})")


def cmd_get(data, args):
    st = find(data, args.id)
    d, beats = timed(st, args.duration, args.short)
    if args.json:
        print(json.dumps({"id": st["id"], "short": bool(args.short), "duration_s": d, "beats": beats},
                         ensure_ascii=False, indent=2))
        return
    label = " · ฉบับสั้น" if args.short else ""
    print(f"{st['no']}. {st['name']} · {st['title_th']} · {fmt(d)} วิ{label} (มาตรฐาน {fmt(st['standard_duration_s'])})")
    print(st["use_when_th"])
    for b in beats:
        print(f"  {b['order']}. [{role_name(data, b['role']):<7}] {fmt(b['start_s']):>5}–{fmt(b['end_s']):<5} {b['pct']:>3}%  {b['name']}")
        print(f"      เป้าหมาย: {b['goal_th']}")
        print(f"      ตัวอย่าง: “{b['example_th']}”")


def build_prompt(data, st, topic, duration=None, examples=True, rules=True, use_short=False):
    d, beats = timed(st, duration, use_short)
    head = "| # | Beat | หน้าที่ | เวลา (วิ) | เป้าหมาย: จบจุดนี้คนดู… |"
    sep = "| --- | --- | --- | --- | --- |"
    if examples:
        head += " ตัวอย่างประโยค (แนวทาง เขียนใหม่ให้เป็นของเรื่องนี้) |"
        sep += " --- |"
    rows = []
    for b in beats:
        row = f"| {b['order']} | {b['name']} | {role_name(data, b['role'])} | {fmt(b['start_s'])}–{fmt(b['end_s'])} | {b['goal_th']} |"
        if examples:
            row += f" {b['example_th']} |"
        rows.append(row)
    out = (f'เขียนบทคลิปเรื่อง "{topic}" ความยาว {fmt(d)} วิ ตามโครง "{st["name"]}" ({st["title_th"]}) ด้านล่าง\n'
           'ให้แต่ละบรรทัดทำให้ "เป้าหมาย" ของ beat นั้นเกิดขึ้น ใช้ภาษาพูดไทย สั้น กระชับ\n\n'
           + head + "\n" + sep + "\n" + "\n".join(rows) + "\n")
    if st["wraps_other"]:
        out += '\nหมายเหตุ: ช่วง "เนื้อหาหลัก" ให้ใส่โครงอื่น (เช่น 8-Beat Loop หรือ Proof Stack) ย่อเวลาให้พอดีช่วงนั้น\n'
    if st.get("fill_template_th"):
        out += "\nแม่แบบเติมคำ:\n" + "\n".join(f"- {x}" for x in st["fill_template_th"]) + "\n"
    out += "\nส่งกลับเป็นตาราง: # | Beat | เวลา | บทพูด | ภาพ/ข้อความบนจอ"
    if rules:
        out += "\n\nหลักการ (แนวทาง):\n" + "\n".join(
            f"{p['no']}. {p['title_th']}: {p['how_th']}" for p in data["principles"])
    return out


def cmd_prompt(data, args):
    st = find(data, args.id)
    print(build_prompt(data, st, args.topic, args.duration, not args.no_examples, not args.no_rules, args.short))


# ---- check a timed script -------------------------------------------------
# Two levels, both phrased as suggestions (suggestions only; brand, legal and platform rules still apply):
#   "ปรับเวลา" = the script's timing does not line up with the structure (exit code 1, for automation)
#   "แนะนำ"   = a principle that could make the clip stronger

def check(data, script):
    """script = {"structure": id, "duration_s": S, "short"?: bool,
                 "beats": [{"beat", "start_s", "end_s", "text", "visuals"?: [s, ...]}]}
    Returns a list of (level, principle_no, message)."""
    st = find(data, script["structure"])
    d, plan = timed(st, script.get("duration_s"), bool(script.get("short")))
    sb = script["beats"]
    issues = []

    if len(sb) != len(plan):
        issues.append(("ปรับเวลา", 2, f"บทมี {len(sb)} beat ส่วนโครง {st['name']} มี {len(plan)} beat"))
    if sb and abs(sb[0]["start_s"]) > 0.05:
        issues.append(("ปรับเวลา", 11, f"beat แรกเริ่มที่ {fmt(sb[0]['start_s'])} วิ ลองเริ่มที่ 0"))
    for a, b in zip(sb, sb[1:]):
        if abs(a["end_s"] - b["start_s"]) > 0.05:
            issues.append(("ปรับเวลา", 11, f"ช่องว่าง/ทับกันระหว่าง '{a['beat']}' กับ '{b['beat']}' ({fmt(a['end_s'])} → {fmt(b['start_s'])})"))
    if sb and abs(sb[-1]["end_s"] - d) > 0.05:
        issues.append(("ปรับเวลา", 11, f"beat สุดท้ายจบที่ {fmt(sb[-1]['end_s'])} วิ ส่วนคลิปยาว {fmt(d)} วิ"))
    for b in sb:
        if not str(b.get("text", "")).strip():
            issues.append(("ปรับเวลา", 2, f"beat '{b['beat']}' ยังไม่มีบท"))

    roles = [p["role"] for p in plan[: len(sb)]]

    first_gain = next((b["start_s"] for b, r in zip(sb, roles) if r in ("value", "proof")), None)
    if first_gain is None or first_gain > 10:
        issues.append(("แนะนำ", 1, "ยังไม่มีคุณค่า/หลักฐานก่อนวินาทีที่ 10 ถ้า Hook ยังไม่ได้ให้คำตอบสั้น ๆ ลองย้ายของชิ้นแรกขึ้นมา"))

    for i, r in enumerate(roles):
        if r == "tension":
            answered = any(x in ("value", "proof") for x in roles[i + 1:])
            last_text = str(sb[-1].get("text", "")) if sb else ""
            if not answered and "ตอนหน้า" not in last_text:
                issues.append(("แนะนำ", 4, f"คำถามค้างใน '{sb[i]['beat']}' ยังไม่มีคำตอบในคลิป ลองเฉลย หรือบอกว่าตอบตอนหน้า"))

    closes = [i for i, r in enumerate(roles) if r == "close"]
    if not closes or closes[-1] != len(roles) - 1:
        issues.append(("แนะนำ", 10, "ลองจบด้วย beat ปิด (Close) ที่ชวนทำ 1 อย่าง"))

    for b in sb:
        length = b["end_s"] - b["start_s"]
        marks = sorted(set([b["start_s"], *b.get("visuals", []), b["end_s"]]))
        gaps = [y - x for x, y in zip(marks, marks[1:])]
        if gaps and max(gaps) > 4.05:
            need = math.ceil(length / 4) - 1
            issues.append(("แนะนำ", 11, f"'{b['beat']}' ยาว {fmt(length)} วิ มีช่วงไม่มีภาพ/ข้อความใหม่ {fmt(max(gaps))} วิ "
                                        f"(ลองใส่ visuals {need} จุด)"))
    return issues


def cmd_check(data, args):
    with open(args.script, encoding="utf-8") as f:
        script = json.load(f)
    issues = check(data, script)
    titles = {p["no"]: p["title_th"] for p in data["principles"]}
    if not issues:
        print("ผ่าน · เวลาตรงโครง และผ่านหลักการที่วัดจากเวลาได้ทั้งหมด (ข้ออื่นอ่านบทเทียบคำถามท้ายหลักการ)")
        return 0
    for level, no, msg in issues:
        print(f"{level}  ข้อ {no} {titles.get(no, '')}: {msg}")
    fix = sum(1 for i in issues if i[0] == "ปรับเวลา")
    print(f"\nปรับเวลา {fix} · แนะนำ {len(issues) - fix}")
    return 1 if fix else 0


# ---- validate the data file -----------------------------------------------

def validate(data):
    errs = []
    ids = [s["id"] for s in data["structures"]]
    if len(set(ids)) != len(ids):
        errs.append("id ซ้ำ")
    nos = [s["no"] for s in data["structures"]]
    if nos != list(range(1, len(nos) + 1)):
        errs.append(f"เลขโครงไม่เรียง 1..{len(nos)}: {nos}")
    roles = {r["id"] for r in data["roles"]}
    for s in data["structures"]:
        b, T = s["beats"], s["standard_duration_s"]
        if [x["order"] for x in b] != list(range(1, len(b) + 1)):
            errs.append(f"{s['id']}: order ของ beat ไม่เรียง")
        if b[0]["start_s"] != 0:
            errs.append(f"{s['id']}: beat แรกไม่เริ่มที่ 0")
        for x, y in zip(b, b[1:]):
            if abs(x["end_s"] - y["start_s"]) > 1e-9:
                errs.append(f"{s['id']}: '{x['name']}' จบ {x['end_s']} แต่ '{y['name']}' เริ่ม {y['start_s']}")
        if abs(b[-1]["end_s"] - T) > 1e-9:
            errs.append(f"{s['id']}: beat สุดท้ายจบ {b[-1]['end_s']} ไม่ใช่ {T}")
        for x in b:
            if x["role"] not in roles:
                errs.append(f"{s['id']}: role '{x['role']}' ไม่มีใน roles")
            if x["end_s"] <= x["start_s"]:
                errs.append(f"{s['id']}: '{x['name']}' ยาว 0 หรือติดลบ")
            want = round((x["end_s"] - x["start_s"]) / T * 100)
            if abs(x["pct"] - want) > 1:
                errs.append(f"{s['id']}: '{x['name']}' pct {x['pct']} แต่จากเวลาได้ {want}")
        sv = s.get("short_version")
        if sv:
            missing = set(sv["beat_orders"]) - {x["order"] for x in b}
            if missing:
                errs.append(f"{s['id']}: short_version อ้าง beat ที่ไม่มี {sorted(missing)}")
    for g in data.get("goal_map_extra", []):
        for sid in g["structure_ids"]:
            if sid not in ids:
                errs.append(f"goal_map_extra อ้างโครงที่ไม่มี: {sid}")
    return errs


def cmd_validate(data, _args):
    errs = validate(data)
    for e in errs:
        print("ผิด ·", e)
    print(f"{len(data['structures'])} โครง · " + ("ข้อมูลถูกต้อง" if not errs else f"พบ {len(errs)} จุด"))
    return 1 if errs else 0


# ---- generate the markdown the agents read --------------------------------

def md_name(s):
    return f"{s['no']:02d}-{s['id']}.md"


def build_md(data):
    """Returns {path: text}: the index plus one file per structure."""
    S = data["structures"]
    files = {}
    L = []
    w = L.append
    w(f"# โครงเล่าเรื่องคลิป {len(S)} แบบ — ไทม์ไลน์ + เป้าหมายทุกจุด")
    w("")
    w("Layer: U · สร้างจาก `knowledge/story-structures/structures.json` ด้วย `python3 tools/beats.py md` "
      "(แก้ที่ JSON แล้วสร้างใหม่ ไม่แก้ไฟล์นี้ตรง ๆ) · เลือกโครงจากตารางนี้ แล้วเปิดเฉพาะไฟล์ของโครงนั้น "
      "(คอลัมน์ \"beat เต็ม\") เพื่อดูเวลา เป้าหมาย และตัวอย่างประโยคทุก beat")
    w("")
    w("## หน้าที่ของ beat")
    w(" · ".join(f"**{r['name_en']}** {r['name_th']} ({r['viewer_gets']})" for r in data["roles"]))
    w("")
    w("## เลือกโครงตามเป้าหมาย")
    w("| อยากให้คลิป… | โครง | ยาวมาตรฐาน | beat | beat เต็ม |")
    w("|---|---|---|---|---|")
    for s in S:
        length = f"{fmt(s['standard_duration_s'])} วิ"
        sv = s.get("short_version")
        if sv:
            length += f" (ฉบับสั้น {fmt(sv['duration_min_s'])}–{fmt(sv['duration_max_s'])} วิ)"
        if s.get("sales_kit"):
            length += " หรือ 7 คลิป"
        wrap = " (ครอบโครงอื่น)" if s["wraps_other"] else ""
        w(f"| {s['goal_th']} | {s['no']}. {s['name']}{wrap} | {length} | {' → '.join(b['name'] for b in s['beats'])} | "
          f"`knowledge/story-structures/{md_name(s)}` |")
    for g in data.get("goal_map_extra", []):
        w(f"\n{g['goal_th']}: {g['note_th']}")
    w("")
    w(f"วิธีใช้: เลือกโครง → ปรับเวลาตามความยาวจริงโดยรักษา % ของทุก beat "
      f"(`{data['scaling_rule']}`) → เขียนบททีละ beat ให้แต่ละบรรทัดทำให้ \"เป้าหมาย\" ของ beat นั้นเกิดขึ้น "
      "→ ส่งเป็นตาราง `# | Beat | หน้าที่ | เวลา | บทพูด | ภาพ/ข้อความบนจอ` · มี Python: "
      "`python3 tools/beats.py get <id> --duration <วิ>` คำนวณเวลาให้")
    w("")
    w("## หลักการ 12 ข้อ (แนวทาง ใช้เป็นคำถามก่อนโพสต์)")
    for p in data["principles"]:
        w(f"{p['no']}. **{p['title_th']}** — {p['how_th']} · {p['self_check_th']}")
    w("")
    if data.get("proof_stack_steps"):
        w("## Proof Stack — วิธีใช้หลักฐานให้น่าเชื่อ (ใช้ในโครงไหนก็ได้)")
        for p in data["proof_stack_steps"]:
            w(f"{p['order']}. **{p['title_th']}** {p['how_th']}")
        w("")
    w("## ใช้กับ AI ตัวอื่น")
    w("คัดลอกตาราง beat ของโครงที่เลือก แล้วสั่ง: \"เขียนบทคลิปเรื่อง ___ ความยาว ___ วิ ตามตารางนี้ "
      "ให้แต่ละบรรทัดทำให้ 'เป้าหมาย' ของ beat นั้นเกิดขึ้น ใช้ภาษาพูดไทย สั้น กระชับ\" · "
      "มี Python: `python3 tools/beats.py prompt <id> --topic \"...\" --duration <วิ>`")
    files[MD_PATH] = "\n".join(L) + "\n"
    for s in S:
        L = []
        w = L.append
        w(f"# {s['no']}. {s['name']} — {s['title_th']}")
        w("")
        w("Layer: U · สร้างจาก `structures.json` ด้วย `python3 tools/beats.py md` (แก้ที่ JSON) · "
          "หน้าที่ของ beat และหลักการ 12 ข้ออยู่ใน `knowledge/story-structures-13.md`")
        w("")
        w(f"id `{s['id']}` · มาตรฐาน {fmt(s['standard_duration_s'])} วิ · {s['use_when_th']}")
        w("")
        w(f"เวลาในตารางคือที่ความยาวมาตรฐาน {fmt(s['standard_duration_s'])} วิ · คลิปยาวเท่าไรก็คูณสัดส่วนเดิม (% คงที่)")
        w("")
        w("| # | Beat | หน้าที่ | เวลา (วิ) | % | เป้าหมาย: จบจุดนี้คนดู… | ตัวอย่างประโยค |")
        w("|---|---|---|---|---|---|---|")
        for b in s["beats"]:
            w(f"| {b['order']} | {b['name']} | {role_name(data, b['role'])} | {fmt(b['start_s'])}–{fmt(b['end_s'])} | "
              f"{b['pct']}% | {b['goal_th']} | {b['example_th']} |")
        sv = s.get("short_version")
        if sv:
            keep = [b for b in s["beats"] if b["order"] in sv["beat_orders"]]
            w(f"\n**ฉบับสั้น {fmt(sv['duration_min_s'])}–{fmt(sv['duration_max_s'])} วิ** ({len(keep)} beat): "
              + " → ".join(b["name"] for b in keep) + f" · {sv['note_th']}")
        if s.get("fill_template_th"):
            w("\n**แม่แบบเติมคำ**")
            for i, x in enumerate(s["fill_template_th"], 1):
                w(f"{i}. {x}")
        if s.get("techniques_th"):
            w("\n**เทคนิคที่ทำให้โครงนี้ได้ผล**")
            for x in s["techniques_th"]:
                w(f"- {x}")
        k = s.get("sales_kit")
        if k:
            w(f"\n**แผน 7 วัน** ({k.get('seven_day_plan_note_th', '')})")
            w("| วัน | มุม | ข้อสงสัยที่ตอบ | เป้าหมาย | ตัวอย่าง |")
            w("|---|---|---|---|---|")
            for r in k["seven_day_plan"]:
                w(f"| {r['day_th']} | {r['angle_th']} | {r['doubt_th']} | {r['goal_th']} | {r['example_th']} |")
            w(f"\n**4 เทคนิค BoFu** — {k.get('techniques_note_th', '')}")
            w("| # | เทคนิค | ต่อกับมุม | แม่แบบประโยค | ตัวอย่าง |")
            w("|---|---|---|---|---|")
            for r in k["techniques"]:
                w(f"| {r['no']} | {r['name_th']} | {r['angle_th']} | {r['template_th']} | {r['example_th']} |")
            w(f"\n**12 รูปแบบคอนเทนต์ทั้งเพจ** — {k.get('page_formats_note_th', '')}")
            w("| # | รูปแบบ | ช่วงกรวย | แม่แบบสั้น |")
            w("|---|---|---|---|")
            for r in k["page_formats"]:
                w(f"| {r['no']} | {r['name_th']} | {r['funnel']} | {r['template_th']} |")
            if k.get("closing_tip_th"):
                w(f"\nปิดการขาย: {k['closing_tip_th']}")
            w(f"\n**4 คำถามก่อนเสนอขาย** — {k.get('discovery_note_th', '')}")
            w("| # | คำถาม | ได้รู้อะไร | ใช้คู่กับ | แม่แบบ | ตัวอย่าง |")
            w("|---|---|---|---|---|---|")
            for r in k["discovery_questions"]:
                w(f"| {r['no']} | {r['question_th']} | {r['learn_th']} | {r['fits_th']} | {r['template_th']} | {r['example_th']} |")
            if k.get("discovery_close_th"):
                w(f"\nปิดท้าย: {k['discovery_close_th']}")
        files[MD_DIR / md_name(s)] = "\n".join(L) + "\n"
    return files


def cmd_md(data, args):
    errs = validate(data)
    if errs:
        for e in errs:
            print("ผิด ·", e)
        return 1
    files = build_md(data)
    if args.check:
        stale = [p for p, t in files.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
        stale += [p for p in MD_DIR.glob("[0-9][0-9]-*.md") if p not in files]
        for p in stale:
            print("ไม่ตรง JSON ·", p.relative_to(ROOT))
        print("ไฟล์ .md ตรงกับ JSON" if not stale else "รัน `python3 tools/beats.py md` เพื่อสร้างใหม่")
        return 1 if stale else 0
    for old in MD_DIR.glob("[0-9][0-9]-*.md"):
        if old not in files:
            old.unlink()
    for path, text in files.items():
        path.write_text(text, encoding="utf-8")
    print(f"เขียนแล้ว {len(files)} ไฟล์: {MD_PATH.relative_to(ROOT)} + {MD_DIR.relative_to(ROOT)}/NN-<id>.md")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Story structures helper (Content Team)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    g = sub.add_parser("get"); g.add_argument("id"); g.add_argument("--duration", type=float)
    g.add_argument("--short", action="store_true"); g.add_argument("--json", action="store_true")
    p = sub.add_parser("prompt"); p.add_argument("id"); p.add_argument("--topic", required=True)
    p.add_argument("--duration", type=float); p.add_argument("--short", action="store_true")
    p.add_argument("--no-examples", action="store_true"); p.add_argument("--no-rules", action="store_true")
    c = sub.add_parser("check"); c.add_argument("script")
    sub.add_parser("validate")
    m = sub.add_parser("md"); m.add_argument("--check", action="store_true", help="only report .md files that are out of date")
    args = ap.parse_args()
    data = load()
    rc = {"list": cmd_list, "get": cmd_get, "prompt": cmd_prompt, "check": cmd_check,
          "validate": cmd_validate, "md": cmd_md}[args.cmd](data, args)
    sys.exit(rc or 0)


if __name__ == "__main__":
    main()
