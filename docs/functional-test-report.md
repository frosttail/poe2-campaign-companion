# Functional Test Report — `dist/index.html`

**สถานะ: PASS WITH LIMITATIONS** — ฟังก์ชันหลัก, offline `file://`, storage error paths และ viewport ที่ระบุผ่านใน Chrome รอบนี้; YouTube/อุปกรณ์จริง/OS อื่นมีข้อจำกัดตามตาราง.

**ตรวจเมื่อ:** 2026-12-11. **Target:** `file:///home/chanwut/workspace/optiwise/playground/poe2-campaign-companion/dist/index.html`. **Browser:** Chrome for Linux 151.0.7922.77 ผ่าน agent-browser/CDP; named isolated session `poe2qa-872f5a1fb3a7`, profile `/tmp/poe2-companion-audit-profile`. ไม่มี server. การตรวจล่าสุดทำกับไฟล์หลัง build; final hash บันทึกไว้ใน final audit report.

## Functional assertions

|กรณี|วิธีตรวจ/หลักฐาน|ผล|
|---|---|---|
|เปิด `file://`|เปิด `dist/index.html` โดยตรง; title, heading Riverbank, Act 1 และ controls render|PASS|
|Act/พื้นที่และข้าม Act|เลือก Act 2; Previous ไปท้าย Act 1; Next กลับ Act 2; Next/Previous ใช้ลำดับ data. ตรวจการ clamp ที่หัวรายการกลับ Intro ไม่เกิน index แรก|PASS|
|Progress และตัวหาร|Act 1 แสดง 0/16 และ campaign Act 1–4 แสดง 0/63; ทดสอบใน UI อีกครั้งที่ Act 3 ได้ 1/19 และ 1/63. `ch-01` ที่อยู่ใน saved state ยังคงเก็บ แต่ไม่นับ campaign; ทดสอบ Intro แสดงข้อความ “ไม่นับในแคมเปญ”|PASS|
|Task กับสถานะพื้นที่|ติ๊ก task ทำให้ checkbox/LocalStorage เปลี่ยนโดยไม่ทำเครื่องหมายพื้นที่; mark area แยกจาก task; ติ๊ก/ยกเลิกแล้วตัวเศษกลับถูกต้อง|PASS|
|Permanent Rewards|Act 3 ตัวกรอง permanent เหลือ Aggorat รายการเดียว; ch-57 มี quest item แต่ไม่มี reward row, ch-58 มีแต้มเมื่อวางหัวใจ; หน้ารวมโบนัสแยกจาก progress พื้นที่|PASS|
|ค้นหาภาษาไทย/อังกฤษและข้าม Act|จาก Act 3 ค้น `Miller`, `แต้มสกิล`, และ `Finding the Forge`; ได้ผลข้าม Act. เลือกผลแล้ว Act ที่เลือก sync ตามพื้นที่; ปุ่ม Act ล้างคำค้น|PASS|
|ตัวกรอง|Act 3 permanent = 1 พื้นที่; unfinished = 19 พื้นที่เมื่อไม่มี completed areas|PASS|
|Compact/รายละเอียด|ค่าเริ่ม compact; click สลับ expand/collapse `<details>`; task/route ยังคงอยู่|PASS|
|timestamp และ tab ใหม่|ch-09 area link เป็น `https://youtu.be/Hmzh_fFnAeo?t=280`, task lead-in เป็น `...?t=272`; `target=_blank`, `rel=noopener`; click เปิด YouTube tab ใหม่ที่ `t=280`|PASS|
|YouTube playback แยกจาก URL check|YouTube page โหลด video ที่ `currentTime=280`, `readyState=4`; คลิก Play ผ่าน browser interaction แล้ว `paused=false`, เวลาเดินถึงราว 283.3 วินาที|PASS ในรอบตรวจนี้; เป็นเพียงการเล่นครั้งนี้ ไม่ใช่การรับรอง network/availability ทุกครั้ง|
|LocalStorage: refresh|area, task, compact บันทึกและคืนค่าหลัง reload|PASS|
|LocalStorage: browser restart|ปิด Chrome แล้วเปิดใหม่ด้วย `/tmp/poe2-companion-audit-profile` เดิม; Clearfell, task checked, compact=false ยังคงอยู่|PASS|
|Reset ยกเลิก/ยืนยัน|กด reset แล้ว browser native confirm; dismiss คง `ch-58` done; accept ล้าง done/task และคืน Riverbank + compact default|PASS|
|JSON เสีย/shape เก่า|ใส่ invalid JSON และ object ที่ act/area/done/task/filter/compact ผิดชนิด; reload แล้วยัง render Riverbank/Act controls ได้|PASS|
|Storage เขียนไม่ได้|override `Storage.prototype.setItem` ให้โยน `SecurityError`; เปลี่ยน Act ได้, ไม่มี uncaught page error, แสดง `บันทึกความคืบหน้าไม่ได้ในเบราว์เซอร์นี้`|PASS (handling path ที่ทดสอบ)|
|Offline/file://|Chrome offline mode เปิดแล้ว reload; เลือก Act/Next/Search ยังทำงาน. Network log มีเฉพาะ GET local `dist/index.html` 200; ไม่มี CDN, image, external CSS/JS หรือ request จำเป็นต่อฟังก์ชันหลัก|PASS|
|Assets/links|embedded CSS/JS/data; ไม่พบ `<img>`, external stylesheet/script, iframe หรือ href ที่ว่าง. YouTube เป็น external link ที่ผู้ใช้เลือกเปิด|PASS|

## Viewport, zoom และ accessibility

ขนาด viewport ถูกตั้งผ่าน agent-browser `set viewport` (Chrome Emulation); browser zoom ใช้ `chrome://settings/appearance` → Page zoom จริง 125%/150% แล้วกลับ 100%. ไม่ใช้ CSS `zoom` หรือจำลองด้วย device scale factor.

|Viewport/zoom|ผลตรวจ layout หลังแก้|ภาพ|
|---|---|---|
|1920×1080|ไม่มี horizontal overflow; sidebar 240px, main เริ่ม x=240px, content max 1000px|`docs/audit-evidence/desktop-1920x1080.png`|
|1366×768|ไม่มี horizontal overflow; controls แตะได้อย่างน้อย 48px สูง|`docs/audit-evidence/desktop-1366x768.png`|
|1280×720|ไม่มี horizontal overflow|`docs/audit-evidence/desktop-1280x720.png`|
|960×1080|ไม่มี horizontal overflow; main width 720px|`docs/audit-evidence/narrow-960x1080.png`|
|768×1024|ไม่มี horizontal overflow; main width 528px|`docs/audit-evidence/tablet-768x1024.png`|
|390×844|ไม่มี horizontal overflow; chooser ปิดค่าเริ่มต้นและพื้นที่ปัจจุบันมาก่อนรายการ|`docs/audit-evidence/mobile-390x844.png`|
|360×800|ไม่มี horizontal overflow; task แรกอยู่เหนือ fold; ปุ่มสูงอย่างน้อย 45px; chooser พับไว้|`docs/audit-evidence/mobile-360x800.png`|
|Chrome page zoom 125% / 150% ที่ viewport เดิม 1366×768|CSS viewport เป็น 1093×614 และ 911×512, DPR 1.25/1.5; ทั้งสองไม่มี horizontal overflow|`docs/audit-evidence/zoom-125pct.png`, `zoom-150pct.png`|

- Axe-core 4.12.1: 0 violations, 0 incomplete checks ที่ desktop และ mobile. Semantic landmarks มี header/complementary/main, headings, labels, disclosure summary; contrast rule ไม่มี violation.
- Keyboard check: ตอน chooser พับและ summary มี focus, Tab ไปปุ่ม Previous; computed outline เป็น `solid`. เมื่อ focus ช่องค้นหาและกด ArrowRight พื้นที่ปัจจุบันไม่เปลี่ยน; เลือกผล search ด้วย keyboard/mouse ได้และ chooser พับกลับ.
- Viewport checks รายงาน geometry/overflow/tap target; ไม่ใช่การทดสอบบนอุปกรณ์จริงหรือ screen reader.

## Runtime, links และเวลา

- วิธีวัดซ้ำ: Chrome Navigation Timing บน `file://` อ่าน `responseEnd`, `domContentLoadedEventEnd`, `loadEventEnd`; วัด interaction ด้วย `performance.now()` ก่อน/หลัง click Act แล้วตรวจ heading. รอบล่าสุด: responseEnd 2ms, DOMContentLoaded 27.7ms, load 30.2ms; click+render Act 2 ราว 0.8ms. ทรัพยากรย่อย `performance` นับ 0. ค่านี้เป็น sample เดียว ไม่ใช่ benchmark หลายรอบ.
- Console/page errors หลัง malformed JSON, storage exception, file offline และ UI navigation: 0 uncaught page errors ใน log ที่อ่านได้.
- Broken internal assets/links: 0; external YouTube link ถูกทดสอบแยกตาม URL/timestamp และ playback ข้างต้น.

## Known limitation

Chrome ยังรองรับ file origin LocalStorage ได้ในรอบนี้. หาก browser policy ปิด/ลบ LocalStorage ฟังก์ชันคู่มือยังใช้ได้ แต่ progress จะไม่คงข้าม reload; UI แสดงสถานะเมื่อเขียนไม่ได้. Screen reader จริง, physical phone/tablet, browser/OS อื่น และ YouTube playback นอก session นี้ไม่ได้ทดสอบ.

## Test-harness corrections

- Assertion หนึ่งครั้งคาดหวัง Act 1 ทั้งที่ test profile บันทึก Act 2 อยู่; final smoke ล้างเฉพาะ isolated profile แล้วตรวจ default Riverbank/Act 1 ผ่าน. นี่เป็น state ของ test profile ไม่ใช่ app failure.
- Assertion หนึ่งครั้งคาดหวัง 1/63 หลัง mark ยกเลิก ทั้งที่พื้นที่ Act 1 เป็นพื้นที่เดียวที่ทำเสร็จและเพิ่งถูกยกเลิก; ตรวจ state จริงแล้วค่าเป็น 0/63 ตามที่ควร. Intro `ch-01` ยังคงอยู่ใน object แต่ไม่นับ campaign. Search assertion ที่เคยล้มเมื่อค้น Miller ขณะ Act 3 เลือกอยู่เปิด defect จริง; หลังแก้ global search regression ผ่าน.
