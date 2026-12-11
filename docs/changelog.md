# Changelog — Full Quality Audit

**สถานะงาน: PASS WITH LIMITATIONS** — รายงานทั้งห้าพร้อม, build/dist regression ผ่าน; patch route compatibility และการทดสอบอุปกรณ์จริงยังมีข้อจำกัดตาม final audit report.

## 2026-12-11

- Parse/compare transcript 68 chapters and 609 timestamped text segments; confirm no chapter/segment order loss, except chapter 5 has no timestamp in the source. Create 68-row Source Coverage Matrix.
- Correct campaign classifications: ch-16 separates Source Only skill-point claim from optional Spirit Gem; ch-38 records permanent Lightning Resistance as heard; ch-57 Sacrificial Heart is an objective, with permanent points at ch-58. Add 1.0 Finding the Forge warning at Clearfell.
- Add Grelwood four-pillar lead-in from 4:32 and uncertainty for unclear Deadwell/Redvale spoken labels; task links directly to 4:32. No schema changes.
- Fix global progress denominator/numerator (Act 1–4, 63 areas; intro excluded while old state keys are retained), global cross-Act search, mobile collapsed area chooser with current objective first, duplicate repeated text, safe text/JSON embedding, and storage error handling.
- Add Patch Compatibility Report with claim-level 1.0 status and direct-source access limitation.
- Add Functional Test Report, final audit report, screenshots in `docs/audit-evidence/`; label older browser/source audit docs as historical rather than current evidence.
- Built and tested `dist/index.html` directly with Chrome via `file://`; final regression PASS. SHA-256: `bd45182b987ab2e72179c8511de5acd23c255551fc03be904303a068864cb0b4`.
- `sources/` unchanged. No commit/push.
