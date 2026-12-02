# elite-openbot

ชุดทีมบอทคอนเทนต์สำเร็จรูปสำหรับ [OpenBot](https://github.com/nightly-labs/openbot) แบบ **Local Server** ใช้ได้กับแบรนด์ไหนก็ได้ ไม่มีข้อมูลแบรนด์ติดมา

A ready-made, brand-free content team for OpenBot, running on your own local server.

## ทีม 8 ตัว

| บอท | หน้าที่ |
|---|---|
| Chief of Staff | รับงานหน้าบ้าน ส่งต่อให้แผนก จดสถานะ สรุปปิดงาน สรุปตอนเช้า |
| Social Media Manager | หัวหน้าแผนก Production Contents แจกงาน คุมลำดับ ติดตามทุกชิ้น |
| Researcher | หาเทรนด์ เสนอ 3–5 หัวข้อพร้อมแหล่งที่มีวันที่ |
| Scriptwriter | เขียนบทจากเรื่องจริง พร้อมอ่านเป็นเสียง ยาว 57–60 วิ |
| Video Editor | ทำเสียง ตัดต่อ ตรวจคลิป ขออนุมัติ Final |
| Cover Designer | ปก A/B/C + ชุดข้อความ ผ่านเครื่องมือตรวจปก |
| Community Admin | สรุปคอมเมนต์และ DM ร่างคำตอบ |
| Publisher | เตรียมร่างโพสต์ โพสต์เมื่อเจ้าของสั่งเท่านั้น |

บอททุกตัว pin ค่าไว้ใน `team/team.json`: Claude · `claude-opus-5-5` · effort `medium` · สิทธิ์ full · Computer Use · แจ้งเตือน และ skill ที่ใช้พร้อม version (skill ทุกตัวมี sha256)

## ติดตั้ง

1. ติดตั้ง OpenBot บนเครื่องของคุณแบบเริ่มใหม่ (ไม่ต้อง Transfer)
2. ดาวน์โหลด repo นี้ (Code > Download ZIP) แล้วแนบไฟล์ zip ในแชตของบอทตัวแรก
3. พิมพ์: `แตกไฟล์นี้ใน workspace ของคุณ แล้วทำตาม installer/SKILL.md เพื่อติดตั้งทีม`
4. กดยืนยันในการ์ดที่ขึ้นมา
5. ปักหมุดบอท 2 ตัวไว้บนสุดของแถบด้านข้าง เรียงตามนี้: **Chief of Staff** แล้วตามด้วย **Social Media Manager** (กดเมนูของบอทแต่ละตัวในแถบด้านข้าง)

หลังติดตั้ง Social Media Manager จะถามข้อมูลแบรนด์ (ชื่อ กลุ่มเป้าหมาย น้ำเสียง สี ฟอนต์ แพลตฟอร์ม) ในงานแรก

## กฎหลักของทีม

- แต่ละบอทคุยกับเจ้าของเองในแชตของตัวเอง ใช้ `[DONE]` `[APPROVAL]` `[BLOCKED]`
- ห้ามเริ่มผลิตชิ้นใหม่ก่อนเจ้าของสั่ง · ห้ามโพสต์ ลบ จ่ายเงิน หรือส่งข้อความหาคนจริงโดยไม่มีคำสั่ง
- ส่งงานด้วย agent id เท่านั้น · ทำงานบนเครื่องนี้ ไม่ใช้ GitHub หรือ cloud ถ้าเจ้าของไม่ได้ตั้งค่า
- คลิป 57–60 วิ มี CTA กลางและท้าย · แฮชแท็กไม่เกิน 5 · ซับ 2–3 คำ

## โครงสร้าง

```
installer/SKILL.md      ขั้นตอนติดตั้งสำหรับบอท
team/team.json          รายชื่อบอท ค่าที่ pin skill ต่อบทบาท
team/agents/*.md        โปรไฟล์บอท 8 ตัว
team/TEAM_RULES.md      กฎทีม
team/PLAYBOOK.md        ลำดับงานและกฎการผลิต
team/templates/         แม่แบบ BRAND_BRIEF, VOICE_CONFIG, POST_LOG ฯลฯ
skills/                 local skill 10 ตัว
tools/                  cover_check.py, stt_check.py
```
