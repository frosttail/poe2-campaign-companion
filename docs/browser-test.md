> **หมายเหตุ audit 2026-12-11:** ผลด้านล่างเป็น browser run เก่าก่อน audit นี้ จึงไม่นับเป็นหลักฐานผ่าน. ผล Chrome run ใหม่, viewport, offline, storage, screenshot และข้อจำกัดอยู่ใน [Functional Test Report](functional-test-report.md).

# Browser verification

ทดสอบกับไฟล์ `dist/index.html` โดยตรงผ่าน `file://` ด้วย Chrome for Linux 151.0.7922.77 ใน headless mode; ใช้ CDP pipe ผ่าน Node `child_process`, `Target.createTarget`, `Target.attachToTarget` (flatten), `Page.enable`, `Runtime.enable`, `Emulation.setDeviceMetricsOverride`, `Page.navigate` และ `Runtime.evaluate` ตามที่ผู้ใช้ระบุ โปรไฟล์อยู่ใน `/tmp/poe2-chrome-profile`; ไม่มีการเปิด server

รันตรวจซ้ำได้ด้วย `node /tmp/poe2-cdp-check.cjs` ใน environment นี้ (สคริปต์ชั่วคราวอยู่ใต้ `/tmp`). สั่ง `agent-browser` ครั้งแรกไม่สำเร็จเพราะ socket path เป็น read-only; เมื่อลองตั้ง `XDG_RUNTIME_DIR=/tmp` daemon เริ่มได้แต่หน้าไม่ให้ interactive snapshot จึงใช้ CDP โดยตรง

## ผลที่สังเกตได้

- Desktop 1365×900: document เปิด `file://`, แสดง 4 ปุ่ม Act, 16 พื้นที่ Act 1 และ `Riverbank`; ไม่ล้นแนวนอน
- Search `Miller`: กรองเหลือพื้นที่ `บอสตัวแรก Miller`; เลือกผลแล้วรายละเอียดแสดง Miller
- Task checkbox: ติ๊กแล้ว checked และมีสถานะใน LocalStorage
- Area status: ทำเครื่องหมายพื้นที่สำเร็จได้แยกจาก task
- Cross-Act: เลือก Act 2 แล้ว Next ไปพื้นที่ถัดไปตามลำดับ Act
- Filter: ตัวกรองโบนัสถาวรแสดง 1 รายการใน Act 2; ตัวกรองยังไม่เสร็จแสดง 19 พื้นที่ที่ยังไม่ทำเครื่องหมาย
- Reload: พื้นที่ล่าสุดยังเป็นพื้นที่ที่เลือกก่อน reload (`Riverbank` ในรอบตรวจซ้ำ); state มีอยู่ใน LocalStorage
- Mobile 375×812: layout เป็น block/คอลัมน์เดียว, scrollWidth 375 ตรงกับ viewport ไม่มี horizontal overflow
- Reset: หลัง reload พื้นที่ที่เคยทำเสร็จกลับเป็นสถานะไม่เสร็จ
- Runtime exception / console events ที่บันทึก: 0

ข้อจำกัด: assertions เป็นการตรวจพฤติกรรม DOM ผ่าน Chrome headless; ไม่ใช่การตรวจด้วยมือบนอุปกรณ์จริงหรือ screen reader
