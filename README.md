# 🧠 EEG Emotion Recognition System
### คู่มือพัฒนาและติดตั้งระบบจำแนกอารมณ์จากคลื่นสมองด้วย TGAM และ Machine Learning

โปรเจกต์นี้เป็นการพัฒนาระบบต้นแบบสำหรับจำแนกอารมณ์จากสัญญาณคลื่นสมอง EEG โดยใช้เซนเซอร์ TGAM ร่วมกับ Machine Learning เพื่อจำแนกข้อมูลออกเป็น 2 กลุ่ม ได้แก่ Positive และ Negative

ระบบพัฒนาด้วย Python บน Windows 11 ผ่าน Visual Studio Code ก่อนนำ Source Code และโมเดลขึ้น GitHub และย้ายไปติดตั้งบน Raspberry Pi 4 เพื่อเชื่อมต่อเซนเซอร์ TGAM และทดสอบการทำงานแบบ Real-time

---

# 📑 สารบัญ

- [1. ภาพรวมโปรเจกต์](#1-ภาพรวมโปรเจกต์)
- [2. ภาพรวมขั้นตอนการพัฒนา](#2-ภาพรวมขั้นตอนการพัฒนา)
- [3. Step 0 - เปิดเครื่องและเตรียม VS Code](#3-step-0---เปิดเครื่องและเตรียม-vs-code)
- [4. Step 1 - สร้าง Virtual Environment](#4-step-1---สร้าง-virtual-environment)
- [5. Step 2 - สร้างโครงสร้างโปรเจกต์](#5-step-2---สร้างโครงสร้างโปรเจกต์)
- [6. Step 3 - เก็บ Dataset](#6-step-3---เก็บ-dataset)
- [7. Step 4 - Train และประเมินผล](#7-step-4---train-และประเมินผล)
- [8. Step 5 - อัปโหลดขึ้น GitHub](#8-step-5---อัปโหลดขึ้น-github)
- [9. Step 6 - ติดตั้งบน Raspberry Pi 4](#9-step-6---ติดตั้งบน-raspberry-pi-4)
- [10. เชื่อมต่อ TGAM ผ่าน Bluetooth](#10-เชื่อมต่อ-tgam-ผ่าน-bluetooth)
- [11. ตรวจสอบก่อนส่งงาน](#11-ตรวจสอบก่อนส่งงาน)
- [12. ข้อจำกัดของระบบ](#12-ข้อจำกัดของระบบ)

---

# 1. ภาพรวมโปรเจกต์

## 1.1 วัตถุประสงค์

1. รับข้อมูลคลื่นสมอง EEG จากเซนเซอร์ TGAM
2. สร้างชุดข้อมูลสำหรับฝึกและทดสอบโมเดล
3. ประมวลผลสัญญาณและสกัดคุณลักษณะ (Feature Extraction)
4. ฝึกโมเดล Machine Learning เพื่อจำแนก Positive และ Negative
5. ประเมินประสิทธิภาพด้วย Cross-subject Evaluation
6. พัฒนาระบบทำนายผลแบบ Real-time
7. แสดงผลผ่าน Web Dashboard
8. ติดตั้งระบบบน Raspberry Pi 4 และเชื่อมต่อ TGAM จริง

## 1.2 เทคโนโลยีที่ใช้

| เทคโนโลยี | หน้าที่ |
|---|---|
| Python 3.10–3.12 | ภาษาหลัก |
| VS Code | เขียนและจัดการ Source Code |
| NumPy | ประมวลผลตัวเลข |
| Pandas | จัดการ Dataset |
| SciPy | ประมวลผลสัญญาณ |
| Scikit-learn | Machine Learning |
| Joblib | บันทึกและโหลดโมเดล |
| Flask | Web Dashboard และ API |
| Requests | ส่งข้อมูลผ่าน HTTP |
| PySerial | รับข้อมูล Serial |
| Git | Version Control |
| GitHub | จัดเก็บ Source Code |
| Raspberry Pi 4 | อุปกรณ์ประมวลผล |
| TGAM | เซนเซอร์ EEG |

---

# 2. ภาพรวมขั้นตอนการพัฒนา

การพัฒนาจะแบ่งออกเป็น 6 ขั้นตอนหลัก โดยทำบนคอมพิวเตอร์ให้เสร็จก่อนตั้งแต่ Step 0–5 จากนั้นจึงย้ายระบบไป Raspberry Pi 4

| Step | รายละเอียด | อุปกรณ์ |
|---|---|---|
| 0 | เปิดเครื่องและเตรียม VS Code | Windows 11 |
| 1 | สร้าง Virtual Environment และติดตั้ง Library | Windows 11 |
| 2 | สร้างโครงสร้างไฟล์และตั้งค่าโปรเจกต์ | Windows 11 |
| 3 | เก็บ Dataset และตรวจสอบข้อมูล | Windows 11 + TGAM |
| 4 | Train Model และทดสอบ Dashboard | Windows 11 |
| 5 | อัปโหลดโปรเจกต์ขึ้น GitHub | Windows 11 |
| 6 | ติดตั้งและทดสอบระบบจริง | Raspberry Pi 4 |

---

# 3. Step 0 - เปิดเครื่องและเตรียม VS Code

## 3.1 เปิดคอมพิวเตอร์และตรวจสอบ Windows

เปิดเครื่องคอมพิวเตอร์และเข้าสู่ Windows 11 ตามปกติ

ตรวจสอบว่าได้ติดตั้งโปรแกรมต่อไปนี้แล้ว

- Python 3.10–3.12
- Visual Studio Code
- Git for Windows

หากยังไม่มีโปรแกรม ให้ติดตั้งจากเว็บไซต์ทางการ

- Python: https://www.python.org/downloads/
- VS Code: https://code.visualstudio.com/
- Git: https://git-scm.com/downloads

## 3.2 เปิด VS Code

1. กดปุ่ม Windows บนคีย์บอร์ด
2. พิมพ์ `Visual Studio Code`
3. กด Enter เพื่อเปิดโปรแกรม

## 3.3 เปิดโฟลเดอร์โปรเจกต์

เมื่อเข้าสู่ VS Code แล้ว

1. คลิกเมนู `File`
2. คลิก `Open Folder...`
3. เลือกตำแหน่งจัดเก็บโปรเจกต์
4. ตัวอย่างตำแหน่ง

```text
D:\projects\eeg_emotion
```

5. คลิก `Select Folder`

หากเป็นการเปิดโฟลเดอร์ครั้งแรก VS Code อาจถามว่าเชื่อถือผู้พัฒนาหรือไม่ ให้เลือก Trust เฉพาะโฟลเดอร์โปรเจกต์ที่คุณสร้างหรือเชื่อถือ

## 3.4 เปิด Terminal

สามารถเปิด Terminal ได้ 2 วิธี

**วิธีที่ 1: ใช้คีย์บอร์ด**

กด

```text
Ctrl + `
```

**วิธีที่ 2: ใช้เมนู**

1. คลิก `Terminal`
2. เลือก `New Terminal`

Terminal จะปรากฏบริเวณด้านล่างของ VS Code

## 3.5 ตรวจสอบประเภท Terminal

ดูข้อความด้านซ้ายของบรรทัดคำสั่ง

**กรณี Windows PowerShell**

```powershell
PS D:\projects\eeg_emotion>
```

หมายความว่ากำลังทำงานบน Windows

**กรณี Raspberry Pi 4**

```bash
pi@raspberrypi:~/eeg_emotion $
```

หมายความว่ากำลังทำงานบน Linux

> สำคัญ: คำสั่ง PowerShell และ Bash ใช้แทนกันไม่ได้ทั้งหมด ต้องตรวจสอบก่อนเสมอว่ากำลังพิมพ์คำสั่งบนอุปกรณ์ใด

---

# 4. Step 1 - สร้าง Virtual Environment

Virtual Environment ใช้แยก Library ของโปรเจกต์นี้ออกจากโปรเจกต์อื่น เพื่อป้องกันปัญหาเวอร์ชันแพ็กเกจชนกัน

## 4.1 ตรวจสอบ Python

ตรวจสอบว่า Python สามารถเรียกใช้งานได้

```powershell
python --version
```

ผลลัพธ์ตัวอย่าง

```text
Python 3.12.x
```

หากขึ้นข้อความว่าไม่พบคำสั่ง Python ให้ตรวจสอบการติดตั้ง Python และ PATH ก่อนดำเนินการต่อ

## 4.2 สร้าง Virtual Environment

ตรวจสอบว่า Terminal อยู่ในโฟลเดอร์ `eeg_emotion` แล้วรัน

```powershell
python -m venv .venv
```

หลังจากสร้างสำเร็จ จะมีโฟลเดอร์ `.venv` เพิ่มขึ้นในโปรเจกต์

## 4.3 เปิดใช้งาน Virtual Environment

รันคำสั่ง

```powershell
.\.venv\Scripts\Activate.ps1
```

หากสำเร็จจะเห็นข้อความลักษณะนี้

```text
(.venv) PS D:\projects\eeg_emotion>
```

เครื่องหมาย `(.venv)` หมายถึงกำลังใช้งาน Environment ของโปรเจกต์แล้ว

### หากพบ Execution Policy Error

หาก PowerShell แจ้งว่าไม่อนุญาตให้รันสคริปต์ ให้ใช้คำสั่ง

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

หากระบบถามเพื่อยืนยัน ให้พิมพ์

```text
Y
```

จากนั้นกด Enter แล้วเปิดใช้งาน Environment ใหม่

```powershell
.\.venv\Scripts\Activate.ps1
```

## 4.4 อัปเกรด pip

```powershell
python -m pip install --upgrade pip
```

รอจนกว่าการติดตั้งเสร็จสมบูรณ์

## 4.5 ติดตั้ง Library

รันคำสั่ง

```powershell
pip install numpy pandas scipy scikit-learn joblib flask requests pyserial
```

แพ็กเกจที่ติดตั้งมีหน้าที่ดังนี้

| Package | หน้าที่ |
|---|---|
| numpy | จัดการข้อมูลตัวเลข |
| pandas | อ่านและจัดการ CSV |
| scipy | ประมวลผลสัญญาณ |
| scikit-learn | Train และประเมินโมเดล |
| joblib | บันทึกโมเดล |
| flask | สร้าง Dashboard |
| requests | ส่งข้อมูลไป API |
| pyserial | ติดต่ออุปกรณ์ Serial |

## 4.6 ตรวจสอบ Library

รันคำสั่ง

```powershell
pip list
```

ตรวจสอบว่ามีแพ็กเกจที่ติดตั้งครบทุกตัว

## 4.7 ตั้งค่า Python Interpreter ใน VS Code

ขั้นตอนนี้สำคัญมาก เพราะ VS Code ต้องใช้ Python จาก `.venv` ไม่ใช่ Python ตัวหลักของ Windows

1. กด `Ctrl + Shift + P`
2. พิมพ์ `Python: Select Interpreter`
3. กด Enter
4. เลือก Python ที่อยู่ในโฟลเดอร์โปรเจกต์

```text
.venv\Scripts\python.exe
```

หากไม่พบ ให้เลือก `Enter interpreter path...` แล้ว Browse ไปยังไฟล์ดังกล่าว

---

# 5. Step 2 - สร้างโครงสร้างโปรเจกต์

## 5.1 เปิด Explorer

กด

```text
Ctrl + Shift + E
```

หรือคลิกไอคอน Explorer ทางซ้ายของ VS Code

## 5.2 สร้างไฟล์

คลิกขวาที่โฟลเดอร์หลัก `eeg_emotion`

เลือก `New File`

สร้างไฟล์ดังต่อไปนี้ทีละไฟล์

```text
collect_eeg.py
features.py
train_eval.py
realtime_infer.py
dashboard_app.py
.gitignore
requirements.txt
```

## 5.3 สร้างโฟลเดอร์

คลิกขวาที่โฟลเดอร์หลัก

เลือก `New Folder`

สร้าง

```text
data
artifacts
```

## 5.4 โครงสร้างสุดท้าย

```text
eeg_emotion/
│
├── .venv/
│
├── .gitignore
├── requirements.txt
│
├── collect_eeg.py
├── features.py
├── train_eval.py
├── realtime_infer.py
├── dashboard_app.py
│
├── data/
│   └── Dataset CSV
│
└── artifacts/
    └── Trained Model
```

> หมายเหตุ: โฟลเดอร์ `.venv/` เป็น Environment สำหรับเครื่องปัจจุบัน ไม่ต้องนำขึ้น GitHub

## 5.5 บันทึก requirements.txt

หลังจากติดตั้ง Library เรียบร้อยแล้ว ให้บันทึกรายการแพ็กเกจ

```powershell
pip freeze > requirements.txt
```

เปิดไฟล์ `requirements.txt` ตรวจสอบว่ามีรายชื่อแพ็กเกจและเวอร์ชันปรากฏอยู่

## 5.6 บันทึกเวอร์ชัน Library สำคัญ

รันคำสั่ง

```powershell
python -c "import sklearn, numpy, scipy, joblib; print(sklearn.__version__, numpy.__version__, scipy.__version__, joblib.__version__)"
```

จดผลลัพธ์ไว้เพื่อใช้ตรวจสอบความเข้ากันได้เมื่อย้ายไป Raspberry Pi 4

## 5.7 ตั้งค่า .gitignore

เปิด `.gitignore` และใส่เนื้อหา

```gitignore
# Python
__pycache__/
*.py[cod]

# Virtual Environment
.venv/
venv/

# Dataset
data/*.csv
data/*.npy

# Temporary files
*.log
.DS_Store

# IDE
.vscode/
```

จุดสำคัญ:

- `.venv/` ไม่ถูกอัปโหลด
- `data/*.csv` ไม่ถูกอัปโหลด
- `data/*.npy` ไม่ถูกอัปโหลด
- `artifacts/` ยังสามารถอัปโหลดได้

---

# 6. Step 3 - เก็บ Dataset

การเก็บ Dataset แบ่งออกเป็น 2 ขั้นตอน

1. ทดสอบระบบด้วย Mock Data
2. เก็บข้อมูลจริงจาก TGAM

## 6.1 ทดสอบ Pipeline ด้วย Mock Data

ก่อนเชื่อมต่อ TGAM จริง ให้ตรวจสอบว่าโปรแกรมสามารถสร้าง CSV ได้

เปิด Terminal และตรวจสอบว่ามี `(.venv)` อยู่ด้านหน้า

รันคำสั่งทีละบรรทัด

**Subject 01 — Positive**

```powershell
python collect_eeg.py --subject sub01 --emotion Positive --trial 1 --duration 30 --mock
```

**Subject 01 — Negative**

```powershell
python collect_eeg.py --subject sub01 --emotion Negative --trial 1 --duration 30 --mock
```

**Subject 02 — Positive**

```powershell
python collect_eeg.py --subject sub02 --emotion Positive --trial 1 --duration 20 --mock
```

**Subject 02 — Negative**

```powershell
python collect_eeg.py --subject sub02 --emotion Negative --trial 1 --duration 20 --mock
```

## 6.2 ตรวจสอบ CSV

คลิกโฟลเดอร์ `data/` ใน Explorer

ตรวจสอบว่ามีไฟล์ `.csv` เกิดขึ้น

เปิดไฟล์ CSV ด้วย VS Code หรือ Excel

ตรวจสอบหัวตารางว่ามีคอลัมน์ดังนี้

```csv
timestamp,subject_id,emotion,trial_id,raw_eeg
```

ตรวจสอบว่ามีข้อมูลในแต่ละคอลัมน์จริง ไม่ใช่มีเพียงหัวตาราง

### ตรวจสอบจำนวน Samples

สูตรคำนวณ

```text
Samples = Duration × Sampling Rate
```

ตัวอย่าง

```text
30 วินาที × 512 Hz = 15,360 Samples
```

จำนวนข้อมูลจริงอาจคลาดเคลื่อนเล็กน้อยตามการทำงานของระบบรับข้อมูล

> Mock Data มีไว้ทดสอบการทำงานของ Pipeline เท่านั้น ห้ามนำผลจาก Mock Data ไปอ้างว่าเป็นประสิทธิภาพจากคลื่นสมองจริง

## 6.3 เก็บข้อมูล EEG จริงจาก TGAM

เมื่อ Mock Data ทำงานถูกต้องแล้ว ให้เริ่มเก็บข้อมูลจากเซนเซอร์จริง

กำหนดผู้ทดลองให้ชัดเจน

| Subject | หน้าที่ | การใช้งาน |
|---|---|---|
| sub01 | Training | ใช้ฝึกโมเดล |
| sub02 | Testing | ใช้ทดสอบโมเดล |

### Subject 01 — Training Data

แนวทางการเก็บข้อมูล

- Positive จำนวน 4–6 เซต
- Negative จำนวน 4–6 เซต
- แต่ละเซต 60–90 วินาที
- พักระหว่างเซต 30–60 วินาที
- ช่วงพักไม่ต้องกำหนด Label

### Subject 02 — Testing Data

แนวทางการเก็บข้อมูล

- Positive จำนวน 3–4 เซต
- Negative จำนวน 3–4 เซต
- แต่ละเซต 45–60 วินาที
- แยกจากข้อมูล Training อย่างชัดเจน

### ตรวจสอบการเก็บข้อมูล

ก่อนนำไป Train ให้ตรวจสอบว่า

- [ ] เก็บข้อมูลจาก TGAM จริง
- [ ] มี Positive และ Negative
- [ ] ไม่มีช่วงพักปะปนกับข้อมูลที่ติด Label
- [ ] ไม่มีไฟล์ของ sub01 ปะปนกับ sub02
- [ ] ไม่มีข้อมูลว่างหรือค่าที่ผิดปกติ
- [ ] Sampling Rate ที่ใช้สอดคล้องกับข้อมูลจริง
- [ ] รูปแบบ CSV ตรงกับที่โปรแกรมต้องการ

### ตั้งชื่อไฟล์

ตัวอย่าง

```text
data/
│
├── sub01_positive_01.csv
├── sub01_negative_01.csv
├── sub01_positive_02.csv
├── sub01_negative_02.csv
│
├── sub02_positive_01.csv
├── sub02_negative_01.csv
├── sub02_positive_02.csv
└── sub02_negative_02.csv
```

ชื่อไฟล์จริงต้องตรงกับรูปแบบที่ `train_eval.py` ใช้ค้นหา

---

# 7. Step 4 - Train และประเมินผล

เมื่อมี Dataset พร้อมแล้ว จึงเริ่มฝึกโมเดล

## 7.1 ตรวจสอบข้อมูลก่อน Train

เปิดโฟลเดอร์ `data/`

ตรวจสอบว่าไฟล์ของ sub01 และ sub02 ครบถ้วน

กำหนดบทบาท

```text
sub01 = Training Subject
sub02 = Testing Subject
```

ห้ามนำข้อมูล sub02 ไปใช้ฝึกโมเดล

## 7.2 เริ่ม Train Model

เปิด Terminal ที่มี Virtual Environment ทำงานอยู่

รันคำสั่ง

```powershell
python train_eval.py --data-dir data --train-subject sub01 --test-subject sub02 --fs 512 --out-dir artifacts
```

ความหมายของคำสั่ง

| Argument | ความหมาย |
|---|---|
| --data-dir data | ตำแหน่ง Dataset |
| --train-subject sub01 | ผู้ทดลองสำหรับฝึก |
| --test-subject sub02 | ผู้ทดลองสำหรับทดสอบ |
| --fs 512 | Sampling Rate ที่กำหนด |
| --out-dir artifacts | โฟลเดอร์เก็บผลลัพธ์ |

**สำคัญ:** ค่า `--fs 512` ต้องตรงกับ Sampling Rate ของข้อมูลที่ผ่านการตรวจสอบแล้ว ไม่ควรกำหนด 512 โดยอัตโนมัติหากอุปกรณ์ส่งข้อมูลด้วยอัตราอื่น

## 7.3 ตรวจสอบผลการ Train

หลังจากโปรแกรมทำงานเสร็จ ให้ตรวจสอบผลลัพธ์ใน Terminal

สิ่งที่ต้องบันทึก

| Metric | รายละเอียด |
|---|---|
| Accuracy | ความถูกต้องโดยรวม |
| Precision | ความแม่นยำของการทำนาย |
| Recall | ความสามารถในการตรวจจับ |
| F1-score | สมดุลระหว่าง Precision และ Recall |
| Confusion Matrix | ผลการทำนายถูกและผิด |

บันทึกภาพหน้าจอและผลลัพธ์ทั้งหมดไว้สำหรับรายงาน

## 7.4 สำรองโมเดลแต่ละรอบ

หากต้องการเก็บโมเดลหลายเวอร์ชันเพื่อเปรียบเทียบ สามารถเปลี่ยน Output Directory ได้

ตัวอย่าง

```powershell
python train_eval.py --data-dir data --train-subject sub01 --test-subject sub02 --fs 512 --out-dir artifacts_v1
```

โมเดลจะถูกบันทึกแยกจากรอบหลัก หากสคริปต์รองรับการสร้างโฟลเดอร์ปลายทางดังกล่าว

## 7.5 ตรวจสอบไฟล์โมเดล

เปิดโฟลเดอร์ `artifacts/`

ตรวจสอบว่ามีไฟล์

```text
artifacts/
└── eeg_model.joblib
```

ชื่อไฟล์และตำแหน่งต้องตรงกับที่ `realtime_infer.py` เรียกใช้งาน

## 7.6 ทดสอบ Dashboard บนคอมพิวเตอร์

ก่อนเปิด Real-time ต้องเปิด Dashboard ก่อน

### เปิด Terminal แท็บ A

คลิกเครื่องหมาย `+` บริเวณ Terminal

รันคำสั่ง

```powershell
python dashboard_app.py
```

หาก Flask เริ่มทำงาน ให้เปิด Browser

```text
http://127.0.0.1:5000
```

ตรวจสอบว่า Dashboard เปิดได้

### เปิด Terminal แท็บ B

คลิกเครื่องหมาย `+` อีกครั้ง

รันคำสั่ง

```powershell
python realtime_infer.py --model artifacts/eeg_model.joblib --user-id friend_a --dashboard-url http://127.0.0.1:5000/api/update --mock
```

ตรวจสอบว่า

- โปรแกรมโหลดโมเดลได้
- โปรแกรมทำงานโดยไม่มี Error
- สามารถส่งข้อมูลไปยัง Dashboard
- Dashboard รับข้อมูลได้
- ผลการทำนายแสดงผลได้

> หากต้องการทดสอบระบบจริง ต้องเปลี่ยนจาก Mock เป็นการรับสตรีม EEG จาก TGAM โดยตรวจสอบส่วนรับ Serial และรูปแบบข้อมูลในโปรแกรมก่อน

---

# 8. Step 5 - อัปโหลดขึ้น GitHub

เมื่อโปรเจกต์ผ่านการทดสอบบนคอมพิวเตอร์แล้ว ให้อัปโหลดขึ้น GitHub

## 8.1 สมัครและเข้าสู่ระบบ GitHub

เว็บไซต์

https://github.com/

หากยังไม่มีบัญชี ให้สมัครสมาชิกก่อน

## 8.2 สร้าง Repository

1. เข้าสู่ GitHub
2. คลิกเครื่องหมาย `+` มุมขวาบน
3. เลือก `New repository`
4. ตั้งชื่อ Repository เช่น `eeg_emotion`
5. เลือก Public หรือ Private ตามความต้องการ
6. หากจะ Push โปรเจกต์ที่มีอยู่แล้ว แนะนำไม่ต้องเลือก Initialize with README
7. คลิก `Create repository`

## 8.3 ตรวจสอบ .gitignore

กลับมาที่ VS Code

เปิด Terminal และรัน

```powershell
git status
```

ตรวจสอบว่าไม่มีไฟล์ต่อไปนี้อยู่ในรายการที่จะอัปโหลด

```text
.venv/
data/*.csv
__pycache__/
```

หากยังไม่เคยใช้ Git ในโปรเจกต์นี้ ให้ดำเนินการต่อ

## 8.4 เริ่มต้น Git Repository

```powershell
git init
```

กำหนด Branch หลัก

```powershell
git branch -M main
```

เพิ่มไฟล์ทั้งหมดที่อนุญาตให้อัปโหลด

```powershell
git add .
```

ตรวจสอบรายการไฟล์ก่อน Commit

```powershell
git status
```

## 8.5 Commit โปรเจกต์

```powershell
git commit -m "Add EEG feature pipeline, training script, dashboard, and model"
```

หาก Git แจ้งว่ายังไม่ได้กำหนดชื่อผู้ใช้และอีเมล ให้ตั้งค่าด้วยคำสั่ง

```powershell
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

จากนั้น Commit อีกครั้ง

## 8.6 เชื่อมต่อ GitHub

นำ URL ของ Repository ที่สร้างไว้มาใช้

ตัวอย่าง

```powershell
git remote add origin https://github.com/<USER>/<REPO>.git
```

แทนที่ `<USER>` และ `<REPO>` ด้วยข้อมูลจริง

## 8.7 Push ขึ้น GitHub

```powershell
git push -u origin main
```

หากระบบขอเข้าสู่ระบบ ให้ดำเนินการยืนยันตัวตนตามหน้าต่างที่ GitHub เปิดขึ้น

## 8.8 ตรวจสอบบนเว็บไซต์ GitHub

กลับไปที่ Repository บนเว็บไซต์ GitHub

ตรวจสอบว่าไฟล์ต่อไปนี้ปรากฏครบ

```text
collect_eeg.py
features.py
train_eval.py
realtime_infer.py
dashboard_app.py
.gitignore
requirements.txt
README.md
artifacts/
```

> Dataset CSV จะไม่ปรากฏเพราะถูก Ignore ไว้ ต้องสำรองแยกต่างหาก

## 8.9 สำรอง Dataset

สร้างไฟล์ ZIP จากโฟลเดอร์ `data/` หรือสำรองไว้ใน Google Drive

ตรวจสอบว่ามีทั้งข้อมูล sub01 และ sub02

เก็บไฟล์ไว้เพื่อใช้ในกรณีที่ต้อง Train Model ใหม่บน Raspberry Pi 4

---

# 9. Step 6 - ติดตั้งบน Raspberry Pi 4

เมื่ออัปโหลดโปรเจกต์ขึ้น GitHub เรียบร้อยแล้ว จึงเริ่มติดตั้งบน Raspberry Pi 4

## 9.1 เปิด Raspberry Pi 4

1. เชื่อมต่อ Raspberry Pi 4 กับจอภาพ
2. เชื่อมต่อคีย์บอร์ดและเมาส์
3. เชื่อมต่ออินเทอร์เน็ต
4. เปิดเครื่อง
5. เข้าสู่ Raspberry Pi OS

## 9.2 เปิด Terminal บน Raspberry Pi

กด

```text
Ctrl + Alt + T
```

ตรวจสอบ Python

```bash
python3 --version
```

ตรวจสอบ Git

```bash
git --version
```

หากยังไม่มี Git

```bash
sudo apt update
sudo apt install git python3-venv python3-pip -y
```

## 9.3 Clone Repository

ใช้ URL GitHub ของโปรเจกต์

```bash
git clone https://github.com/<USER>/<REPO>.git
```

เข้าโฟลเดอร์โปรเจกต์

```bash
cd <REPO>
```

## 9.4 สร้าง Virtual Environment

```bash
python3 -m venv .venv
```

เปิดใช้งาน

```bash
source .venv/bin/activate
```

เมื่อสำเร็จจะเห็น

```text
(.venv) pi@raspberrypi:~/eeg_emotion $
```

## 9.5 ติดตั้ง Library

```bash
python -m pip install --upgrade pip
```

จากนั้น

```bash
pip install -r requirements.txt
```

หากติดตั้งไม่ได้ ให้ตรวจสอบเวอร์ชัน Python, สถาปัตยกรรมระบบ และความเข้ากันได้ของแพ็กเกจกับ Raspberry Pi ก่อน ไม่ควรฝืนใช้เวอร์ชันเดียวกับ Windows โดยไม่ตรวจสอบ

## 9.6 ตรวจสอบไฟล์โมเดล

ตรวจสอบว่าไฟล์โมเดลอยู่ในโฟลเดอร์

```text
artifacts/eeg_model.joblib
```

จากนั้นทดสอบโหลดโมเดล

```bash
python -c "import joblib; b=joblib.load('artifacts/eeg_model.joblib'); print(type(b['model']), len(b['columns']))"
```

หากคำสั่งทำงานสำเร็จ แสดงว่าสามารถโหลดโมเดลและเข้าถึงส่วนประกอบที่โค้ดคาดหวังได้

> คำสั่งนี้ใช้ได้เมื่อไฟล์ Joblib ถูกบันทึกเป็น Dictionary ที่มี Key `model` และ `columns` เท่านั้น หากรูปแบบโมเดลต่างออกไป ต้องปรับคำสั่งตรวจสอบให้ตรงกับไฟล์จริง

## 9.7 กรณีโหลดโมเดลไม่ผ่าน

ตรวจสอบเวอร์ชัน Library ก่อน

หากจำเป็นต้อง Train ใหม่ ให้ส่ง Dataset จากคอมพิวเตอร์ไปยัง Raspberry Pi 4

เปิด PowerShell บนคอมพิวเตอร์

```powershell
scp -r .\data\ pi@<IP_PI>:~/\<REPO>/
```

เปลี่ยน `<IP_PI>` เป็น IP Address ของ Raspberry Pi 4

จากนั้นกลับไปที่ Terminal ของ Raspberry Pi

```bash
python train_eval.py --data-dir data --train-subject sub01 --test-subject sub02 --fs 512 --out-dir artifacts
```

---

# 10. เชื่อมต่อ TGAM ผ่าน Bluetooth

## 10.1 ตรวจสอบ Bluetooth

เปิด Terminal บน Raspberry Pi 4

ติดตั้งเครื่องมือที่จำเป็นหากยังไม่มี

```bash
sudo apt update
sudo apt install bluetooth bluez rfcomm -y
```

ตรวจสอบสถานะ Bluetooth

```bash
bluetoothctl
```

ภายใน Bluetooth CLI สามารถใช้คำสั่ง

```text
power on
agent on
default-agent
scan on
```

รอให้พบอุปกรณ์ TGAM ที่ต้องการเชื่อมต่อ

จด MAC Address ของอุปกรณ์ไว้

หยุดการสแกนด้วย

```text
scan off
```

จากนั้นออกจาก Bluetooth CLI

```text
exit
```

## 10.2 ผูก Bluetooth Serial

ตัวอย่างคำสั่ง

```bash
sudo rfcomm bind 0 <MAC_ADDRESS_TGAM> 1
```

โดย

- `0` คือหมายเลข RFCOMM Device
- `<MAC_ADDRESS_TGAM>` คือ MAC Address ของ TGAM
- `1` คือ Channel ตัวอย่าง ซึ่งต้องตรวจสอบกับอุปกรณ์จริง

ตรวจสอบอุปกรณ์

```bash
ls -l /dev/rfcomm*
```

หากสำเร็จควรพบ

```text
/dev/rfcomm0
```

## 10.3 ปรับระบบ Real-time ให้รับข้อมูลจริง

เปิดไฟล์

```text
realtime_infer.py
```

ตรวจสอบส่วนที่รับข้อมูลจาก TGAM

ต้องเปลี่ยนจาก Mock Data ไปเป็นข้อมูล EEG จริง

สิ่งที่ต้องตรวจสอบ

- Serial Port ถูกต้อง เช่น `/dev/rfcomm0`
- Baud Rate ตรงกับ TGAM
- อ่านแพ็กเกจข้อมูลได้ถูกต้อง
- ตรวจสอบ Checksum ของแพ็กเกจ
- ดึงเฉพาะ Raw EEG ที่ต้องการ
- ไม่ใช้ค่า Attention หรือ Meditation แทน Raw EEG
- ประมวลผล Features ด้วยวิธีเดียวกับตอน Train
- ใช้ลำดับ Features และ Scaler ให้ตรงกับโมเดล

> หมายเหตุ: TGAM ไม่ได้ส่ง Raw EEG เป็นตัวเลขธรรมดาทุกไบต์ ต้องถอดรหัส ThinkGear Packet Protocol ก่อนนำค่า EEG ไปใช้งาน และต้องตรวจสอบ Baud Rate กับรูปแบบข้อมูลของโมดูลที่ใช้งานจริง

## 10.4 เปิด Dashboard บน Raspberry Pi 4

เปิด Terminal แท็บ A

```bash
python dashboard_app.py
```

หากต้องการเปิด Dashboard จากคอมพิวเตอร์เครื่องอื่นในเครือข่ายเดียวกัน ต้องตั้ง Flask ให้รับการเชื่อมต่อจากภายนอก เช่น `host="0.0.0.0"` และตรวจสอบ Firewall ด้วย

เปิด Browser บนคอมพิวเตอร์

```text
http://<IP_PI>:5000
```

## 10.5 เปิด Real-time Inference

เปิด Terminal แท็บ B

รันโปรแกรมด้วยโหมดรับข้อมูลจริง โดยไม่ใส่ `--mock`

```bash
python realtime_infer.py --model artifacts/eeg_model.joblib --user-id friend_a --dashboard-url http://127.0.0.1:5000/api/update
```

คำสั่งนี้ใช้ได้เมื่อโปรแกรมรองรับการรับ Serial จริงเป็นค่าเริ่มต้น หรือกำหนดพารามิเตอร์ Serial ไว้แล้ว

ตรวจสอบว่า

- [ ] TGAM เชื่อมต่อ Bluetooth สำเร็จ
- [ ] Raspberry Pi อ่าน Raw EEG ได้
- [ ] โปรแกรมไม่ใช้ Mock Data
- [ ] Feature Extraction ทำงาน
- [ ] โหลดโมเดลได้
- [ ] ทำนายผลได้
- [ ] ส่งผลไป Dashboard ได้
- [ ] Dashboard แสดงผลได้ต่อเนื่อง

---

# 11. ตรวจสอบก่อนส่งงาน

## 11.1 ตรวจสอบ Source Code

- [ ] collect_eeg.py
- [ ] features.py
- [ ] train_eval.py
- [ ] realtime_infer.py
- [ ] dashboard_app.py
- [ ] requirements.txt
- [ ] .gitignore
- [ ] README.md

## 11.2 ตรวจสอบ Dataset

- [ ] Dataset จาก sub01
- [ ] Dataset จาก sub02
- [ ] มี Positive และ Negative
- [ ] ไม่มี Mock Data ปะปนกับข้อมูลจริง
- [ ] CSV มีคอลัมน์ถูกต้อง
- [ ] Sampling Rate ถูกต้อง

## 11.3 ตรวจสอบ Model

- [ ] Train Model สำเร็จ
- [ ] มีไฟล์ eeg_model.joblib
- [ ] ทดสอบโหลดโมเดลได้
- [ ] บันทึก Accuracy
- [ ] บันทึก Precision
- [ ] บันทึก Recall
- [ ] บันทึก F1-score
- [ ] บันทึก Confusion Matrix

## 11.4 ตรวจสอบ Raspberry Pi 4

- [ ] Clone Repository สำเร็จ
- [ ] ติดตั้ง Library สำเร็จ
- [ ] โหลดโมเดลได้
- [ ] เชื่อมต่อ TGAM จริงได้
- [ ] รับ Raw EEG ได้
- [ ] Real-time Inference ทำงาน
- [ ] Dashboard แสดงผลได้

## 11.5 สิ่งที่ต้องส่งอาจารย์

| รายการ | หลักฐาน |
|---|---|
| ระบบต้นแบบ | โปรแกรมที่ทำงานได้ |
| Source Code | GitHub Repository |
| Dataset | ไฟล์ CSV |
| Trained Model | ไฟล์ Joblib |
| Model Evaluation | ตารางผลการทดลอง |
| Confusion Matrix | รูปภาพผลการทดสอบ |
| Raspberry Pi 4 | ภาพหรือวิดีโอการทำงาน |
| TGAM | ภาพการเชื่อมต่อเซนเซอร์ |
| Demonstration Video | วิดีโอสาธิตระบบ |
| Documentation | README และขั้นตอนการพัฒนา |

---

# 12. ข้อจำกัดของระบบ

## 12.1 Single-channel EEG

TGAM ใช้การรับสัญญาณ EEG เพียงช่องเดียว จึงมีข้อจำกัดในการเก็บข้อมูลกิจกรรมสมองเมื่อเทียบกับระบบ EEG หลายช่องสัญญาณ

## 12.2 ความแตกต่างระหว่างบุคคล

รูปแบบสัญญาณ EEG ของแต่ละบุคคลมีความแตกต่างกัน จึงจำเป็นต้องทดสอบ Cross-subject เพื่อประเมินความสามารถในการนำโมเดลไปใช้กับบุคคลอื่น

## 12.3 สัญญาณรบกวน

การเคลื่อนไหว การกระพริบตา การเกร็งกล้ามเนื้อ และสภาพแวดล้อม อาจส่งผลต่อคุณภาพของสัญญาณ

## 12.4 ขนาด Dataset

จำนวนข้อมูลที่ใช้ฝึกโมเดลมีผลต่อประสิทธิภาพในการจำแนก จึงควรเก็บข้อมูลเพิ่มเติมและทดสอบกับผู้ทดลองหลายคนในอนาคต

## 12.5 การตีความอารมณ์

Positive และ Negative เป็น Label ที่ใช้ในการทดลอง ไม่ใช่การยืนยันสภาวะอารมณ์จริงของบุคคลอย่างสมบูรณ์

---

# 🎯 Final Project Workflow

```text
          WINDOWS 11 + VS CODE
                  |
                  v
         STEP 0: Environment
                  |
                  v
         STEP 1: Virtual Environment
                  |
                  v
         STEP 2: Project Structure
                  |
                  v
         STEP 3: Dataset Collection
                  |
                  v
         STEP 4: Train & Evaluation
                  |
                  v
         STEP 5: Upload to GitHub
                  |
                  v
          RASPBERRY PI 4
                  |
                  v
          Clone Repository
                  |
                  v
          Install Dependencies
                  |
                  v
          Load Trained Model
                  |
                  v
          Connect TGAM Bluetooth
                  |
                  v
          Real-time EEG Processing
                  |
                  v
          Emotion Classification
                  |
                  v
          Web Dashboard
                  |
                  v
          Record Demonstration
                  |
                  v
             SUBMIT PROJECT
```

---

**Project:** EEG Emotion Recognition System

**Platform:** Windows 11 / Raspberry Pi 4

**Language:** Python

**Machine Learning:** Scikit-learn

**Sensor:** TGAM EEG Sensor

**Deployment:** Raspberry Pi 4

**Repository:** GitHub
