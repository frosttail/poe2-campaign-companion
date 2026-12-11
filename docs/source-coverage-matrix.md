# Source Coverage Matrix

**สถานะ: PASS WITH LIMITATIONS** — อ่าน/parse 68 headings และเทียบ 609 timestamped transcript segments ครบ; ความจริงในเกมและ compatibility ของ route ส่วนใหญ่ไม่ยืนยันจากคลิปอย่างเดียว.

ตรวจเทียบ `sources/transcript-original.txt` (HTML export), `sources/transcript-readable.txt`, `docs/act-notes/` และ `data/campaign.json` เมื่อ 2026-12-11. ต้นฉบับถูก parse ตามลำดับ `<h3>` และ timestamp แรกในแต่ละบท; ทั้งสอง transcript มี 68 หัวข้อตามลำดับ. สถานะด้านล่างหมายถึงความครอบคลุมของสาระที่แสดงใน companion เทียบกับบทถอดเสียง ไม่ใช่การรับรองข้อเท็จจริงในเกมหรือแพตช์.

**เกณฑ์:** “สรุปคงความหมาย” = มี area และสรุป/รายละเอียดใน UI โดยอ้างบทและเวลาได้; คำแนะนำที่ขึ้นกับ build/run ระบุเป็นแนวทาง; จุดเสียงคลุมเครือระบุ uncertainty. “ไม่มีหลักฐาน” หมายถึง timestamp/ข้อเท็จจริงเฉพาะนั้นไม่มีหลักฐานพอในต้นฉบับ. ตารางระบุเรื่องที่ยังต้องยืนยัน ไม่ตีความช่องว่างของ data เป็นการตกหล่นโดยอัตโนมัติ.

|บท|หัวข้อจาก HTML export|เวลาเริ่ม|ตำแหน่ง UI/data|สถานะ|ข้อแตกต่าง/ประเด็นที่ต้องระวัง|
|---:|---|---:|---|---|---|
|1|Intro|0:00|ch-01 · Intro|สรุปคงความหมาย|บทเกริ่น; ไม่ใช่พื้นที่เล่น|
|2|กฏข้อ 1 บริหาร EXP|0:15|ch-02 · กฏข้อ 1 บริหาร EXP|สรุปคงความหมาย|แนวคิดประเมิน EXP และเดินหน้าหาทางต่อ ไม่ใช่สูตรเลเวลตายตัว|
|3|กฏข้อ 2 จัดกระเป๋าและไม่แช่ในเมือง|0:33|ch-03 · กฏข้อ 2 จัดกระเป๋าและไม่แช่ในเมือง|สรุปคงความหมาย|ย่อคำแนะนำ inventory/ขายของ; รายละเอียดวิธีเล่นย่อยถูกย่อ|
|4|กฏข้อ 3 รู้จัก Base ไอเทมและเช็คร้านค้าบ่อยๆ|1:03|ch-04 · กฏข้อ 3 รู้จัก Base ไอเทมและเช็คร้านค้าบ่อยๆ|สรุปคงความหมาย|คำเรื่อง socket ฟังไม่ชัด; data มี warning และ uncertainty|
|5|สอนวิ่ง ACT 1 - 4|ไม่มี timestamp|ch-05 · สอนวิ่ง ACT 1 - 4|ไม่มีหลักฐาน|HTML export ไม่มี timestamp segment ในบทนี้; data ใช้ null ถูกต้อง ไม่สร้างเวลา|
|6|Act 1 : Riverbank|1:25|ch-06 · Riverbank|สรุปคงความหมาย|ระบุวิ่งผ่านมอนเป็นหลักจนถึงบอส/ทางออก|
|7|บอสตัวแรก Miller|1:44|ch-07 · บอสตัวแรก Miller|สรุปคงความหมาย|ทิปปล่อยคลิกเพื่อเคลื่อน/หลบเป็นเทคนิคผู้บรรยาย|
|8|Clearfell : เมืองแรก|2:08|ch-08 · Clearfell : เมืองแรก; lead-in Grelwood ถูกลงที่ task ch-09|สรุปคงความหมาย|ซื้อ Talisman/Expedition เป็นบริบท run. ช่วงท้าย chapter นี้ที่ 4:32 เริ่มบอกให้หาเสา 4 ต้นใน Grelwood; เก็บใน task ch-09 พร้อม task timestamp link 4:32 เพราะเป็นเรื่องของพื้นที่ถัดไป. 1.0 Finding the Forge เริ่มจาก Renly หลังรักษา Hooded One; คลิปไม่บันทึก objective จึงมี warning ให้ตรวจ Quest Log|
|9|Grelwood|4:40|ch-09 · Grelwood (task link เพิ่มเติม 4:32)|สรุปคงความหมาย|เพิ่ม clue เสา 4 ต้นจากช่วงท้ายบทก่อนหน้า (4:32); คลิปใช้เห็ด/แม่น้ำและกล่าวชื่อที่ฟังคล้าย Deadwell (4:40) / Redvale (5:06), แต่ความสัมพันธ์ระหว่างเสา จุดหมาย และทางออกไม่มีหลักฐานชัด จึงติด uncertainty และไม่แต่งเป็น route ตายตัว|
|10|Redvale|6:42|ch-10 · Redvale|สรุปคงความหมาย|เลเวล 4–5 เป็นเป้าหมาย run; ไม่ควรตีความเป็นเงื่อนไขเกม|
|11|ส่งเควส Redvale|10:10|ch-11 · ส่งเควส Redvale|สรุปคงความหมาย|กลับเมือง/ส่งเควสและย้อนผ่าน waypoint ตามลำดับในคลิป|
|12|Grimtangle|10:57|ch-12 · Grimtangle|สรุปคงความหมาย|คำแนะนำเลเวล/ฟาร์มเป็นแนวทาง ไม่ใช่ข้อกำหนด|
|13|Cemetery of the Eternals|12:08|ch-13 · Cemetery of the Eternals|สรุปคงความหมาย|แยกสำรวจเสริมจากเป้าหมายเดินทาง; layout ไม่รับรอง|
|14|ซัพเจมการันตีของสุสานภรรยา|15:01|ch-14 · ซัพเจมการันตีของสุสานภรรยา|สรุปคงความหมาย|ชื่อ/เงื่อนไขของ Support Gem มีคำถอดเสียงไม่ชัด; ตรวจเกมก่อนอาศัยคำว่า “การันตี”|
|15|Lachlann วิธี skip|17:39|ch-15 · Lachlann วิธี skip|สรุปคงความหมาย|reset instance/ข้ามบทสนทนาเป็นเทคนิค; ไม่ยثبتว่าข้าม objective ได้|
|16|Hunting Ground / บอสแต้มสกิล / Freythorn / Spirit|18:28|ch-16 · Hunting Ground / บอสแต้มสกิล / Freythorn / Spirit|ไม่มีหลักฐาน|เสียงยืนยัน Uncut Spirit Gem หลังบอส Freythorn (19:12–19:21) และการเลือก Herald of Thunder; แต้มสกิลพบเฉพาะชื่อ chapter ไม่มีเงื่อนไข/จำนวนในเสียง จัดเป็น Source Only และแยกจาก gem แล้ว|
|17|Ogham Farmlands / เควส una / แต้มสกิล|20:33|ch-17 · Ogham Farmlands / เควส una / แต้มสกิล|สรุปคงความหมาย|ลำดับส่งเควสและรางวัลถอดตามคลิป; เงื่อนไขแพตช์ยังไม่ยืนยัน|
|18|Ogham Village / เควส renly / บอส|21:42|ch-18 · Ogham Village / เควส renly / บอส|สรุปคงความหมาย|เลเวลประมาณ 11 เป็น run goal; แยกจากข้อบังคับ|
|19|Manor Rampart / เก็บเวล 12|23:28|ch-19 · Manor Rampart / เก็บเวล 12|สรุปคงความหมาย|เลเวล 12 เป็นเป้าหมายของผู้บรรยาย|
|20|Ogham Manor / บอส Candlemass / Geonor|23:44|ch-20 · Ogham Manor / บอส Candlemass / Geonor|สรุปคงความหมาย|กิจกรรม/drop เสริมไม่รับประกัน; ตรวจอุปกรณ์ก่อนบอสเป็นคำแนะนำ|
|21|จบ Act 1 Geonor|27:05|ch-21 · จบ Act 1 Geonor|สรุปคงความหมาย|ทางผ่านไป Act 2 ตามคลิป|
|22|เริ่ม Act 2|27:26|ch-22 · เริ่ม Act 2|สรุปคงความหมาย|บทเปลี่ยน Act/คุย NPC|
|23|Vastiri Outskirts|27:36|ch-23 · Vastiri Outskirts|สรุปคงความหมาย|Support Gem/จุด campfire ตามคลิป; reward ยังต้องเทียบเวอร์ชัน|
|24|บอสไฮยีน่า|28:23|ch-24 · บอสไฮยีน่า|สรุปคงความหมาย|ชื่อบอสถอดจากเสียง; แนวทางสู้ขึ้นกับ build|
|25|เข้าเมือง Adura Caravan|28:48|ch-25 · เข้าเมือง Adura Caravan|สรุปคงความหมาย|เข้าเมือง/จัดของก่อนออกเดินทาง|
|26|Mawdun Quarry / Mawdun Mine|29:26|ch-26 · Mawdun Quarry / Mawdun Mine|สรุปคงความหมาย|การรวม Quarry/Mine เป็นบทเดียวตาม chapter; ลำดับภายในขึ้นกับทางผ่าน|
|27|กลับเมืองจัดกระเป๋า|32:11|ch-27 · กลับเมืองจัดกระเป๋า|สรุปคงความหมาย|ช่วงกลับเมืองย่อไว้ใน area เดียว|
|28|Traitor's Passage|32:26|ch-28 · Traitor's Passage|สรุปคงความหมาย|ไม่มี landmark ชัดพอจะเพิ่มคำแนะนำเส้นทางเฉพาะ|
|29|The Halani Gates|33:04|ch-29 · The Halani Gates|สรุปคงความหมาย|objective/ทางผ่านตามเสียง; compatibility ยังไม่ยืนยัน|
|30|Keth / ตีบอส / หา relic|34:44|ch-30 · Keth / ตีบอส / หา relic|สรุปคงความหมาย|Relic เป็นวัตถุประสงค์ในคลิป; ไม่จัดเป็น permanent reward ที่ยืนยันแล้ว|
|31|Lost city / Buried Shrine / บอส|35:49|ch-31 · Lost city / Buried Shrine / บอส|สรุปคงความหมาย|ชื่อพื้นที่/ลำดับต้องเทียบตามแพตช์; รายละเอียดทางไม่ชัด|
|32|Mastodon Badlands|38:21|ch-32 · Mastodon Badlands|สรุปคงความหมาย|EXP แนะนำตามความจำเป็น ไม่ใช่ต้องเคลียร์ทุกมอน|
|33|Bone pits|39:15|ch-33 · Bone pits|สรุปคงความหมาย|รายละเอียด route ในเสียงไม่ชัด; บันทึกเป็นข้อจำกัด|
|34|Valley Titan|40:01|ch-34 · Valley Titan|สรุปคงความหมาย|ชื่อในบทไม่เต็ม; objective ให้ตรวจในเกม|
|35|Titan Grotto|42:51|ch-35 · Titan Grotto|สรุปคงความหมาย|ทาง/เป้าหมายย่อจากเสียง|
|36|Deshar|44:00|ch-36 · Deshar|สรุปคงความหมาย|EXP/waypoint เป็นคำแนะนำตามคลิป|
|37|Path of Mourning|45:58|ch-37 · Path of Mourning|สรุปคงความหมาย|พื้นที่เชื่อม; ไม่มี landmark ยืนยันเพิ่ม|
|38|Spire of Deshar / ต้านธาตุสายฟ้า / บอส|46:40|ch-38 · Spire of Deshar / ต้านธาตุสายฟ้า / บอส|สรุปคงความหมาย|ที่ 47:03 ผู้บรรยายเรียก Lightning Resistance ว่าโบนัสถาวร; จำนวนยังไม่มีหลักฐานชัด จัดเป็น permanent reward แบบไม่ระบุตัวเลข. ที่ 48:26 กล่าวถึง Skill Gem Level 8; เปลี่ยนการ์ดโบนัสจากข้อความเตรียมต้านเป็นโบนัสที่กล่าวจริง|
|39|Dreadnought จบ Act 2 เวล 29.5|49:23|ch-39 · Dreadnought จบ Act 2 เวล 29.5|สรุปคงความหมาย|เลเวล 29.5 คือ run observation ไม่ใช่เป้าหมายทั่วไป|
|40|จบ Act 2|50:48|ch-40 · จบ Act 2|สรุปคงความหมาย|สรุปเปลี่ยน Act|
|41|เริ่ม Act 3 / SandSwept|51:53|ch-41 · เริ่ม Act 3 / SandSwept|สรุปคงความหมาย|สะกดชื่อพื้นที่ตาม transcript; แสดงชื่อในข้อมูลให้ตรวจ patch report ต่อ|
|42|Jungleruin|53:25|ch-42 · Jungleruin|สรุปคงความหมาย|ผ่านพื้นที่/EXP ตามบริบท run|
|43|Venom Crypt|54:05|ch-43 · Venom Crypt|สรุปคงความหมาย|objective/ชื่อจากเสียงมี uncertainty|
|44|Infested Barren|55:17|ch-44 · Infested Barren|สรุปคงความหมาย|ชื่อใน data ใช้รูป plural; ตรวจชื่อทางการภายหลัง|
|45|Chimera Wetland|56:01|ch-45 · Chimera Wetland|สรุปคงความหมาย|ชื่อพื้นที่ย่อจาก heading; บอสอยู่บทถัดไป|
|46|บอส Chimera|57:06|ch-46 · บอส Chimera|สรุปคงความหมาย|ทิปสู้ขึ้นกับ build|
|47|Jiquani's Machinarium / บอส|58:32|ch-47 · Jiquani's Machinarium / บอส|สรุปคงความหมาย|objective ถูกรวม; ต้องยืนยันรายละเอียดบอส/ทางกับเกมเวอร์ชันเป้าหมาย|
|48|Jiquani's Sanctum / Soulcore 2 / บอส|59:51|ch-48 · Jiquani's Sanctum / Soulcore 2 / บอส|สรุปคงความหมาย|จำนวน Soulcore/โบนัสเพิ่มเติมไม่ยืนยันจากเสียง|
|49|Matlan Waterways|1:01:15|ch-49 · Matlan Waterways|สรุปคงความหมาย|คันโยกและทางเปิดอาจเปลี่ยนตาม objective/layout|
|50|AzakBok / บอส / Spirit|1:02:39|ch-50 · AzakBok / บอส / Spirit|สรุปคงความหมาย|ชื่อถูก normalize ใน data; รายละเอียด Spirit/รางวัลไม่ชัด|
|51|สับคันโยก|1:04:09|ch-51 · สับคันโยก|สรุปคงความหมาย|บันทึกกลไกตามเสียง; ไม่ขยายลำดับที่ไม่มีหลักฐาน|
|52|The Drowned City|1:04:41|ch-52 · The Drowned City|สรุปคงความหมาย|หาเส้นต่อ Molten Vault ตามคลิป|
|53|เข้า Molten Vault / บอส / เควส Oswald|1:05:00|ch-53 · เข้า Molten Vault / บอส / เควส Oswald|สรุปคงความหมาย|objective และ reward ต้องตรวจ patch compatibility แยก|
|54|วิ่งหา apex of filth|1:05:27|ch-54 · วิ่งหา apex of filth|สรุปคงความหมาย|ใช้ checkpoint/ทางย้อนตามที่สาธิต; ไม่ยืนยัน universal route|
|55|Apex of Filth / บอส / หา temple of Idol|1:05:53|ch-55 · Apex of Filth / บอส / หา temple of Idol|สรุปคงความหมาย|เก็บเห็ดถูกแยกเป็น optional; เป้าหมาย Idol/Temple ต้องตรวจ objective|
|56|Temple of Kopec|1:07:28|ch-56 · Temple of Kopec|สรุปคงความหมาย|รอยแยกเป็น landmark จากคลิป; layout อาจไม่ universal|
|57|Utzaal / หาหัวใจ|1:09:02|ch-57 · Utzaal / หาหัวใจ|สรุปคงความหมาย|Sacrificial Heart เป็น quest item สำหรับปลดล็อกแต้มสกิลถาวร 2 แต้ม ไม่ใช่รางวัลที่ได้รับแล้ว; นำออกจากรายการ permanent reward เพื่อไม่ซ้ำกับจุดรับแต้มใน ch-58|
|58|Aggorat / ปักหัวใจ / BlackChamber|1:10:15|ch-58 · Aggorat / ปักหัวใจ / BlackChamber|สรุปคงความหมาย|เสียงยืนยันว่าได้รับแต้มเมื่อวางหัวใจ (1:10:15–1:10:24); เลเวล 39 เป็น run observation แยกออกจากรางวัล|
|59|จบ Act 3|1:10:47|ch-59 · จบ Act 3|สรุปคงความหมาย|บอส/จุดจบ Act ตามคลิป|
|60|Act 4 ในความคิดของริบ|1:11:28|ch-60 · Act 4 ในความคิดของริบ|สรุปคงความหมาย|ผู้บรรยายระบุว่ารายละเอียดน้อยและเลือกเริ่มได้หลายจังหวะ|
|61|Isle of Kin|1:13:08|ch-61 · Isle of Kin|สรุปคงความหมาย|ระดับผู้เล่น/พื้นที่เป็น run observation|
|62|Kedge Bay / แต้มสกิล|1:14:05|ch-62 · Kedge Bay / แต้มสกิล|สรุปคงความหมาย|ชื่อ NPC/ไอเทมฟังไม่ชัด; ต้องตรวจ objective/reward panel|
|63|Abandon Prison / Confine / บอส / Chapel|1:15:42|ch-63 · Abandon Prison / Confine / บอส / Chapel|สรุปคงความหมาย|ชื่อ/เงื่อนไข key ไม่ชัดและสะกดชื่อบทต่างจากชื่อทางการที่เป็นไปได้|
|64|Whakapanu Island / Singing|1:17:33|ch-64 · Whakapanu Island / Singing|สรุปคงความหมาย|วิธีตามเสียงไม่แน่ใจ; ข้ามบอสเป็นข้อกล่าวในคลิปแต่ reward/เงื่อนไขไม่ชัด|
|65|Shrike Island|1:20:13|ch-65 · Shrike Island|สรุปคงความหมาย|ปลายทาง/ทางเลือกในเสียงเพี้ยน; ระบุข้อจำกัดใน notes|
|66|Eye of Hinekora / Halls / Max Mana / 3 ต้าน / แต้มสกิล|1:21:39|ch-66 · Eye of Hinekora / Halls / Max Mana / 3 ต้าน / แต้มสกิล|สรุปคงความหมาย|จำนวน/รางวัลถาวรฟังไม่แน่; ห้ามใช้แทน reward panel เกม|
|67|Aratas / The Excavation|1:23:21|ch-67 · Aratas / The Excavation|สรุปคงความหมาย|คำแนะนำคุย NPC ซ้ำอาจสะท้อน bug/เวอร์ชันในคลิป|
|68|Ngakanu / Heart of Tribe / จบแอค 4|1:25:52|ch-68 · Ngakanu / Heart of Tribe / จบแอค 4|สรุปคงความหมาย|คำเตือนข้ามมอนเป็น conditional; ชื่อบอสไม่ชัด|

## ผลตรวจเชิงโครงสร้าง

- `data/campaign.json`: 68 areas, 68 unique IDs, source chapters 1–68 ครบและไม่มี chapter reference ซ้ำ; chapter refs ทุกอันชี้ area เดียว.
- ทุก area มี summary, task, detailedNotes และ sourceRef; หลังการแก้ที่ยืนยันได้ มีช่องว่างใน navigationHints 47/68, rewards 60/68, skipAdvice 63/68, warnings 50/68, uncertaintyNotes 50/68. ช่องว่างเหล่านี้อาจถูกต้องเมื่อไม่มีข้อมูลในบท แต่ UI ไม่แสดงหมวดว่าง; ต้องยืนยันเนื้อหาทีละบทกับเสียง/ภาพเกมก่อนแปลงเป็นข้อมูลเพิ่ม.
- แก้ misclassification ที่ตรวจพบจากต้นฉบับ: ch-16 แยก permanent skill-point claim จาก optional Spirit Gem และติดป้าย Source Only; ch-38 เปลี่ยนข้อความ permanent reward เป็น Lightning Resistance ตามเสียง (จำนวนไม่ระบุ); ch-57 ย้าย Sacrificial Heart ออกจาก permanent rewards เพราะเป็น quest item และคง reward ไว้ตรง ch-58 ที่ได้รับแต้มจริง. เพิ่ม warning Finding the Forge ใน Clearfell โดยอ้าง 1.0 Quest Changes แยกจากข้อมูลคลิป.
- ที่ยืนยันได้จาก transcript ทั้งสอง: 68 headings มีชื่อหลัง normalize ตรงกัน; 609 timestamp segments และข้อความ segment 609 ชุดตรงกันทุกอันตามลำดับระหว่าง HTML export กับ readable transcript. เวลาแรกของทุกบทตรงกับ sourceRefs ยกเว้นบท 5 ซึ่งไม่มี timestamp และเก็บเป็น `null`. HTML parser ต้องจับ timestamp class ที่อาจมี class เพิ่ม เช่น active state; การตรวจนี้รวม segment นั้นแล้ว.
- สถานะ “สรุปคงความหมาย” ยังไม่รับรอง accuracy ของชื่อเควส/ไอเทม เส้นทาง layout หรือจำนวนรางวัล. จุดคลุมเครือถูกระบุในคอลัมน์และ act notes; ความเข้ากันได้ของแพตช์แยกรายงานใน `patch-compatibility-report.md`.
