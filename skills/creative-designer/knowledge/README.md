# คลังความรู้ Content Team (v3.1 · 2026-11-01)

> ใช้กับไฟล์ใน `knowledge/` และ `templates/` (สิ่งที่สมาชิกเห็น) · `internal/` และเอกสารโปรเจ็คเป็นของทีมสร้าง ไม่อัปโหลด
> Summary (EN): Content Team is a standalone content-consulting brain. Two layers, U (universal craft) + X (affiliate-trading principles). No tool catalog lives here (that is เครื่องมือผลิตที่เจ้าของเชื่อมไว้'s, updated separately). Every number is a default, not a rule. Member-facing files stay clean.

## หลัก 4 ข้อ
1. **สมองเดี่ยว แยกจากเครื่องมือ** คลังนี้มีแต่วิธีคิด ไม่มีรายชื่อ Template สมอง หรือสูตรเครื่องมือ (ของ เครื่องมือผลิตที่เจ้าของเชื่อมไว้ ทีมงานอัปเดตแยก) · agent บอกได้แค่ "ประเภท" ของสิ่งที่งานต้องใช้
2. **ค่าเริ่มต้น ไม่ใช่กฎ** ทุกตัวเลข (ช่วงเวลาแผน สัดส่วน จำนวนชิ้น ความยาว) ปรับตามที่สมาชิกขอ · ข้อห้ามและคำเตือนที่กฎหมาย แพลตฟอร์ม หรือกฎแบรนด์ของเจ้าของกำหนดยังใช้เสมอ
3. **สากล 2 ชั้น** U = หลักที่ใช้ได้ทุก niche (hook · โครงเรื่อง · funnel · วัดผล · ฟอร์แมต) · X = affiliate trading (5-Level · OPC · เส้นทางขาย) · ทุกไฟล์บอก Layer ในหัว
4. **คลีน** ไม่มีในไฟล์ที่สมาชิกเห็น: ชื่อคนและข้อมูลส่วนตัว · path ลิงก์ ID รหัส คีย์ ชื่อช่องภายใน · ตัวเลขรายได้หรือสถิติที่ยังไม่อนุมัติ · ข้อความคัดลอกจาก creator ภายนอก · ตรวจด้วย `bash tests/kb_privacy_check.sh` · ที่มาจริงอยู่ใน `internal/SOURCES.md`

## ไฟล์
| ไฟล์ | Layer | agent อ่านเมื่อ |
|---|---|---|
| `content-core.md` | U+X | วางแผน · ไอเดีย · ออกแบบชิ้นงาน · รีวิวผล |
| `story-structures-13.md` | U | เขียนบท: เลือกโครง 13 แบบ + หลักการ 12 ข้อ |
| `story-structures/NN-<id>.md` | U | เขียนบท: beat เต็มของโครงที่เลือก (อ่านไฟล์เดียว) |
| `story-structures/structures.json` | U | ต้นฉบับเดียวของโครงเรื่อง (เครื่องมือและหลังบ้านอ่าน · ไฟล์ .md สองแถวบนสร้างจากไฟล์นี้ด้วย `tools/beats.py md`) |
| `social-growth-core.md` | U+X | Social Growth: กลยุทธ์ช่อง · โพสต์ · วัดผล · SEO · เทรนด์ |
| `templates/profile.md` `plan.md` `brief.md` `review.md` | U+X | เมื่อบันทึกผลให้สมาชิก |
| `templates/growth-plan.md` `growth-report.md` | U+X | Social Growth: แผน 1 หน้า · รายงานรายสัปดาห์ |
| `creative-designer-core.md` | U+X | Creative Designer: ขนาด ระยะปลอดภัย โปสเตอร์ carousel คลิป prompt ส่งมอบ QC |
| `templates/visual-spec.md` | U+X | Creative Designer: สเปคพร้อมผลิตเมื่อไม่มีเครื่องมือต่อ |
| `social-craft.md` | U | เสียงสมาชิก · hook 2 บรรทัด · โครงโพสต์ข้อความ · content matrix · ให้คะแนน · ถอดคลิปอ้างอิง · วิจัยเทรนด์ · วิเคราะห์ Insights · โปรไฟล์ช่อง · คอมเมนต์ปักหมุด (อ่านเฉพาะส่วนที่ใช้) |
| `templates/voice.md` | U | เสียงของสมาชิกจากตัวอย่างงาน ทุกงานเขียนอ่านก่อน |
| `templates/prefs.md` | U | ความชอบที่จำไว้ต่อสมาชิกหรือแบรนด์ (โลโก้ ลงท้าย แฮชแท็ก ภาพ AI) ทุก agent อ่านก่อนทำ ไม่ถามซ้ำ |

## ภาษา
ไทยก่อนช่วง pilot · ก่อนขึ้น MCP เปลี่ยนเป็น EN ฐาน + ไทย locale

## ก่อนอัปโหลด
แก้ใน Draft → เจ้าของตรวจ → ย่อเข้า `knowledge/` → privacy check ผ่าน → รันเคสที่เกี่ยวข้อง → ใส่เวอร์ชันและวันที่
