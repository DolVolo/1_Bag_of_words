# รายงานสรุปการบ้าน: CrewAI กับ Google Gemini (เวอร์ชันภาษาไทย)

**หัวข้อ:** การสร้างระบบ AI Agents วางแผนพัฒนาอาชีพ (Career Plan Agents) โดยใช้ CrewAI ร่วมกับ Google Gemini API และปรับให้แสดงผลเป็นภาษาไทย

**ระบบปฏิบัติการ:** macOS · **เครื่องมือ:** Python 3.13, uv, CrewAI 1.15.2, Google Gemini

---

## 1. ภาพรวมระบบ

โปรเจกต์นี้เป็นระบบ **Multi-Agent** ที่ใช้ AI หลายตัวทำงานร่วมกันแบบต่อเนื่อง (sequential) เพื่อวิเคราะห์และวางแผนพัฒนาอาชีพให้ผู้เรียน โดยมี AI Agent 4 ตัว ส่งงานต่อกันเป็นทอดๆ:

```
Learner Profile (ข้อมูลผู้เรียน)
      ↓
1. Career Profile Analyst   → วิเคราะห์จุดแข็ง/จุดอ่อน/ความพร้อม
      ↓
2. Qualification Gap Analyst → เทียบทักษะปัจจุบันกับที่อาชีพต้องการ หาช่องว่าง
      ↓
3. Development Plan Designer → ออกแบบแผนพัฒนารายบุคคล
      ↓
4. Self Assessment Coach    → เขียนรายงานสรุปฉบับสมบูรณ์
      ↓
รายงานภาษาไทย → output/career_plan_report.md
```

| ส่วนประกอบ | หน้าที่ | ไฟล์ |
|---|---|---|
| Agent | AI ผู้เชี่ยวชาญแต่ละด้าน | `config/agents.yaml` |
| Task | งานที่มอบหมายให้ Agent | `config/tasks.yaml` |
| Crew | กลุ่ม Agent + Task ที่ทำงานร่วมกัน | `crew.py` |
| LLM | โมเดลภาษา (Gemini) | `.env` + `crew.py` |

---

## 2. การตั้งค่า Google Gemini

### 2.1 ติดตั้ง dependency

```bash
uv add "crewai[google-genai]"
```

### 2.2 สร้าง API Key

สร้างจาก [Google AI Studio](https://aistudio.google.com/) → **Create API key** แล้วเก็บไว้ในไฟล์ `.env`
(ห้าม commit ขึ้น Git — โปรเจกต์ใส่ `.env` ไว้ใน `.gitignore` แล้ว)

### 2.3 ตั้งค่าไฟล์ `.env`

```env
GEMINI_API_KEY=AIza...(ปกปิด)...
GOOGLE_API_KEY=AIza...(ปกปิด)...
MODEL=gemini/gemini-flash-lite-latest
```

### 2.4 ปัญหาที่เจอและวิธีแก้ (Troubleshooting)

ระหว่างทำ เจอ error หลายแบบ จึงต้องทดลองหาโมเดลที่ใช้ได้จริง:

| โมเดลที่ลอง | ผลลัพธ์ | สาเหตุ |
|---|---|---|
| `gemini/gemini-2.0-flash` | ❌ Error 429 | โควตา free tier = 0 (ต้องเปิด billing) |
| `gemini/gemini-2.5-flash` | ❌ Error 404 | ไม่เปิดให้ผู้ใช้ใหม่ (new user) แล้ว |
| **`gemini/gemini-flash-lite-latest`** | ✅ **ใช้ได้** | รุ่น lite มี free tier ให้ผู้ใช้ใหม่ |

**บทเรียน:** โมเดล Gemini แต่ละรุ่นมีสิทธิ์ใช้งาน (free tier) ไม่เท่ากัน ตรวจสอบรุ่นที่ API key เข้าถึงได้ด้วยคำสั่ง:
```
GET https://generativelanguage.googleapis.com/v1beta/models?key=<API_KEY>
```

---

## 3. การทำให้ผลลัพธ์เป็นภาษาไทย (หัวใจของการบ้าน)

**แนวคิดสำคัญ:** ภาษาของผลลัพธ์มาจาก **prompt (คำสั่ง)** ไม่ใช่จากตัวโมเดล — Gemini ตอบได้ทุกภาษา ขึ้นอยู่กับว่าเราสั่งอะไร ดังนั้นจึงเพิ่มคำสั่งภาษาไทยใน 2 ไฟล์ โดย**ไม่ต้องแก้โค้ด `crew.py` เลย**

### 3.1 `config/agents.yaml` — เพิ่มใน backstory ของทุก Agent

```yaml
self_assessment_coach:
  role: >
    Self Assessment Coach
  backstory: >
    You are a supportive assessment coach ...
    IMPORTANT: You always write ALL of your output in Thai (ภาษาไทย).
```

### 3.2 `config/tasks.yaml` — เพิ่มในทุก Task

```yaml
write_final_report_task:
  description: >
    Write a final report summarizing ...
    Write the ENTIRE final report in Thai (เขียนรายงานทั้งหมดเป็นภาษาไทย).
  expected_output: >
    A complete report in Thai (ภาษาไทย) with sections: ...
```

> ผลของการแยก config ออกจาก code: เปลี่ยนภาษาหรือเนื้อหาของ output ได้โดยแก้แค่ไฟล์ YAML ตัวโค้ด `crew.py` ไม่ต้องแตะ

---

## 4. วิธีรันโปรเจกต์

```bash
cd ~/crewai/career_plan_agents_thai
uv sync                          # ติดตั้ง dependency
uv run career_plan_agents_thai   # รันระบบ
```

ผลลัพธ์ (รายงานภาษาไทย) จะถูกบันทึกที่ `output/career_plan_report.md`

**(เสริม) เปิดเป็น REST API สำหรับต่อ frontend:**
```bash
uv run serve   # http://localhost:8000  (เอกสาร API อัตโนมัติที่ /docs)
```

---

## 5. ตัวอย่างผลลัพธ์จริง (ภาษาไทย จาก Gemini)

```markdown
# รายงานสรุปการวิเคราะห์และแผนพัฒนาอาชีพ (Final Career Development Report)

## 1. สรุปโปรไฟล์ผู้เรียน (Learner Profile)
คุณเป็นนักศึกษาในสาขาวิทยาการคอมพิวเตอร์ที่มีพื้นฐานทางเทคนิคที่แข็งแกร่ง...
ยังอยู่ในช่วงเปลี่ยนผ่านจาก "ผู้เรียนทฤษฎี" ไปสู่ "ผู้ปฏิบัติงานจริง"...

## 3. การวิเคราะห์ช่องว่างทางสมรรถนะ (Qualification Gap Analysis)
*   จุดที่ต้องเร่งแก้ไข (Critical Gaps):
    *   การจัดการเวอร์ชัน (Git/GitHub): ปัจจุบันระดับ 1 → ต้องพัฒนาสู่ระดับ 4
    *   การพัฒนาโปรเจกต์จริง: ปัจจุบันระดับ 1 → ต้องพัฒนาสู่ระดับ 5
```

*(ดูรายงานฉบับเต็มได้ที่ `output/career_plan_report.md`)*

---

## 6. สรุปสิ่งที่ได้เรียนรู้

1. **CrewAI Multi-Agent** — สร้าง AI หลายตัวที่มีบทบาทต่างกัน ทำงานส่งต่อกันเป็นทอด (sequential process)
2. **การเชื่อมต่อ Gemini API** — ตั้งค่าผ่าน `.env` และเลือกโมเดลให้เหมาะกับสิทธิ์ของบัญชี
3. **การแก้ปัญหาโควตา/เวอร์ชันโมเดล** — วิเคราะห์ error 429/404 และหาโมเดลที่ใช้งานได้จริง
4. **การควบคุมภาษาผลลัพธ์** — สั่งภาษาไทยผ่าน prompt (backstory / task) โดยไม่แก้โค้ด
5. **การแยก config ออกจาก code** — ทำให้ปรับแต่งง่าย บำรุงรักษาง่าย

---

*จัดทำโดยใช้ CrewAI + Google Gemini บน macOS*
