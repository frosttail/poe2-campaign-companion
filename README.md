# PoE 2 Campaign Companion

เปิด `dist/index.html` ในเบราว์เซอร์ด้วย `file://` ได้โดยตรง หรือเผยแพร่ไฟล์นี้ผ่าน GitHub Pages ไม่มี CDN/backend/dependency

## แก้ข้อมูลและ build

แก้ `data/campaign.json` และหน้าตา/พฤติกรรมใน `src/index.html`; จากนั้นรัน `python3 build.py` เพื่อสร้าง `dist/index.html`. บันทึกถอดความทีละช่วงอยู่ใน `docs/act-notes/`; ตรวจความครอบคลุมที่ `docs/source-audit.md`. ต้นฉบับใน `sources/` ไม่ได้แก้ไข

สถานะพื้นที่/งาน/compact เก็บใน LocalStorage ของเบราว์เซอร์ การ reset ลบสถานะนั้น

## ข้อจำกัดข้อมูล

ถอดจาก transcript อัตโนมัติของคลิปตาม source-notes ไม่ได้ตรวจแพตช์ 1.0 หรือปัจจุบัน ชื่อ/เงื่อนไขที่ฟังไม่ชัดติดป้ายความไม่แน่ชัด; เลเวล 12 ที่ Manor Rampart และเลเวลอื่นเป็นเป้าหมายใน run ของผู้บรรยาย ไม่ใช่ข้อบังคับทั่วไป โบนัสแสดงเฉพาะสิ่งที่บันทึกพอระบุได้
