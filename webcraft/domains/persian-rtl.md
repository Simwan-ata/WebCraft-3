# Persian and RTL engineering

Contents: 1 Document setup - 2 Fonts and typography - 3 Logical CSS - 4 Bidi and mixed text - 5 Text normalisation - 6 Digits, numbers, money - 7 Jalali dates - 8 Components in RTL - 9 Charts and tables - 10 Export (CSV/Excel/PDF) - 11 Test checklist.
Helpers: `assets/persian-utils.js` (tested) and `assets/tokens-rtl-starter.css`. Linter: `scripts/rtl_lint.py`.

## 1. Document setup
- `<html lang="fa" dir="rtl">`. Mixed pages: set `dir` on the smallest container that needs it; user-generated text gets `dir="auto"`.
- `<meta name="viewport" content="width=device-width, initial-scale=1">`. Do not rely on `direction` set only in JS after paint (flash of wrong layout).
- Decide and document once: **digit script** (Persian ۰-۹ or Latin 0-9) and **calendar** (Jalali, Gregorian, or both with clear labels).

## 2. Fonts and typography
- Persian glyphs render visually smaller than Latin at the same size: body 16px minimum, 17-18px for long reading; line-height 1.8-2.0 body, 1.4-1.6 headings.
- **Never set non-zero `letter-spacing`** on Arabic-script text: it breaks letter joining. Avoid `text-transform`, synthetic italic and faux bold (use real weights; Persian has no italics tradition).
- `text-align: start` (not left/right). Avoid `text-align: justify` for narrow columns (ugly gaps; Persian kashida is not applied by browsers by default).
- Candidate families (verify licence and glyph coverage for your use before recommending): Vazirmatn (OFL), Estedad (OFL), Sahel / Shabnam / Samim (OFL), Noto Sans Arabic / Noto Naskh Arabic (OFL), IBM Plex Sans Arabic (OFL; check Persian letters). IRANSans-family licences have varied by version: treat as **unverified** until the exact file's licence is checked.
- Glyph coverage test string - must render correctly: `پ چ ژ گ ک ی ۰۱۲۳۴۵۶۷۸۹ می‌شود کتاب‌ها`. Check the font build for how ASCII digits display (some families ship Persian-digit "FD" variants separately).
- Stack: `font-family: "Vazirmatn", "Noto Sans Arabic", Tahoma, system-ui, sans-serif;` - always include a real Arabic-script fallback; self-host (see `domains/delivery-offline.md`). Subset to needed ranges (U+0600-06FF, U+200C-200F, U+FB50-FDFF, U+FE70-FEFF, Latin basics) and use `font-display: swap`.
- Mixed Latin/Persian lines: pick a Latin font whose x-height matches the Persian font, or let one family cover both; check baseline alignment.
- Headings in Persian: avoid all-caps tricks and tight leading; descenders (ژ, ی) collide at line-height < 1.3.

## 3. Logical CSS (use everywhere, even in "LTR-only" code you may localise later)

| Physical (avoid) | Logical (use) |
|---|---|
| `margin-left/right`, `padding-left/right` | `margin-inline-start/end`, `padding-inline-*`, shorthand `margin-inline`, `padding-block` |
| `left: 0` / `right: 0` | `inset-inline-start: 0` / `inset-inline-end: 0` |
| `text-align: left/right` | `text-align: start/end` |
| `float: left/right` | `float: inline-start/inline-end` |
| `border-left`, `border-top-left-radius` | `border-inline-start`, `border-start-start-radius` |
| `translateX(10px)` for "forward" | `translateX(calc(10px * var(--dir)))` with `--dir: 1` (LTR) / `-1` (RTL) |
| Tailwind `ml-`, `pr-`, `left-`, `text-left`, `rounded-l` | `ms-`, `pe-`, `start-`, `text-start`, `rounded-s` |
- Flex/grid follow `direction` automatically; do not reverse with `flex-direction: row-reverse` as a hack.
- Mirror with `:dir(rtl)`. Scrollers: horizontal scroll starts at the right in RTL; `scrollLeft` is **negative** in modern browsers - use `scrollIntoView` or `scrollTo({left:...})` carefully and test.
- `background-position`, gradients, box-shadows and `transform-origin` are physical: flip them under `:dir(rtl)`.

## 4. Bidi and mixed text
- Neutral characters (punctuation, parentheses, `%`, `-`) take the surrounding direction and "jump" next to Latin text. Wrap foreign fragments in `<bdi>` or `<span dir="ltr">`; for unknown user text use `dir="auto"` or `unicode-bidi: plaintext`.
- Always LTR islands: URLs, emails, phone numbers, IBAN/card numbers, code, SKUs, file paths. Style: `direction: ltr; unicode-bidi: isolate; text-align: start` (or `end` to sit on the right).
- Inputs: `type="email|url|tel"` and numeric fields: `dir="ltr"`. Name/address fields: `dir="auto"`.
- Do not hard-code RLM/LRM marks into data; insert them only at display time. Strip stray bidi controls (U+200E/200F/202A-202E/2066-2069) from imported data (`normalizeFa` does).
- Percent and minus: `۱۲٪` vs `12%` and `-۵` vs `۵-` can display reversed; test negative numbers and percentages in tables explicitly.

## 5. Text normalisation (data quality, search, dedupe)
- Arabic `ي`(U+064A)/`ى` vs Persian `ی`(U+06CC); Arabic `ك`(U+0643) vs Persian `ک`(U+06A9); `ة/ۀ` vs `ه`. Mixed forms come from Windows keyboards, copy-paste and legacy systems and silently break search, joins and deduplication.
- **Store a canonical form; keep the original if it matters legally.** Use `normalizeFa()` for storage/comparison and `searchKey()` for search (also folds digits, strips diacritics, ignores ZWNJ).
- ZWNJ (U+200C, "نیم‌فاصله") is required in many compounds (می‌شود, کتاب‌ها). Never strip it from display text; always ignore it in search keys. Mobile keyboards often omit it - do not treat its absence as a validation error.
- Sorting: `Intl.Collator('fa')` (see `compareFa`), not `a < b`. Numeric collation for codes like "پروژه ۱۰".
- Phone numbers: accept ۰۹۱۲… and 0912… and +98…; normalise to one stored form.
- Iranian national ID (کد ملی): 10 digits with a check digit; validate with the standard algorithm if the product needs it, and treat it as sensitive personal data (see `domains/performance-security-seo.md`).

## 6. Digits, numbers, money
- **Parse with Latin digits, display in the chosen script.** `parseNumber("۱٬۲۳۴٫۵") -> 1234.5`. Never store Persian digits in numeric fields or JSON numbers.
- `Intl.NumberFormat('fa-IR')` gives Persian digits and ٬ ٫ separators; in dense data tables prefer Latin digits with `font-variant-numeric: tabular-nums` for alignment, or a Persian-digit font with tabular figures - decide and test alignment.
- Money: always show the unit. **Rial vs Toman (1 Toman = 10 Rial)** is the classic silent bug: store in one canonical unit (Rial recommended), convert only at display, label every figure. Large figures: `formatCompact()` (هزار، میلیون، میلیارد، هزار میلیارد).
- Percentages and ratios: say what the base is. Never mix units in one chart axis.

## 7. Jalali (Solar Hijri) dates
- Use `toJalali/toGregorian` from `persian-utils.js` (verified against `Intl` 'persian' calendar for 1900-2100 Gregorian) or `Intl.DateTimeFormat('fa-IR-u-ca-persian')` for display only. Native `<input type="date">` is Gregorian: use a custom Jalali picker or a text input with `parseJalaliString` + validation and a visible Gregorian preview when stakes are high.
- **Store ISO-8601 Gregorian (UTC or date-only) in data; convert at the edges.** Sort and compute on the stored value, never on Jalali strings except `YYYY/MM/DD` zero-padded Latin digits.
- Iranian week starts **Saturday**; official weekend Friday (many organisations also close Thursday): make week start and working days configurable. Month lengths: 1-6 = 31, 7-11 = 30, 12 = 29 (30 in leap years). Fiscal year commonly starts 1 Farvardin; confirm the organisation's fiscal calendar, never assume.
- Official holidays include lunar-calendar dates that shift each year: do not hard-code; use a maintained, versioned list the user supplies or confirms.
- Quarters and "month-over-month" in Jalali: define explicitly (Q1 = Farvardin-Khordad).

## 8. Components in RTL
- Mirror direction-implying icons (arrows, chevrons, back/forward, list indents, "send", progress direction, sliders, breadcrumbs separators). Do **not** mirror: play/pause, clock, checkmarks, logos, media scrubbers' time direction (convention varies - decide), icons of real-world objects (phone, magnifier handle is acceptable either way).
- Keyboard: in RTL, horizontal arrow semantics swap (ArrowLeft = next in a horizontal tablist/slider/carousel). Use proven primitives (Radix, React Aria, Base UI) and verify; custom widgets need explicit handling.
- Focus order follows DOM order; keep DOM order logical rather than reordering visually with CSS `order`.
- Placeholders and validation messages in Persian with proper ZWNJ; error text must not rely on colour alone.
- Toasts, drawers, dropdown alignment, tooltips, pagination ("قبلی/بعدی") all need explicit RTL placement tests.
- Progress bars fill from the right; step indicators advance leftwards.

## 9. Charts and tables
- Tables: the first column sits on the right automatically under `dir="rtl"`. Keep numeric columns consistently aligned (`text-align: end`) with `tabular-nums`; make a sticky first column with `inset-inline-start`.
- Charts: time axis direction is a **product decision** - many Persian dashboards run time right-to-left, others keep left-to-right for trend reading. Choose, apply to all charts, document. Value axis labels and legends must not collide with bars in RTL. Chart.js: `rtl`/`textDirection` on legend and tooltip plus `reverse: true` on the x scale; ECharts: `inverse: true` on the category axis; D3: reverse the range (verify against the installed version). Persian/Jalali tick labels need a custom formatter. Canvas text shaping depends on the browser's font stack: test labels in the real font.
- Tooltips mixing number + Persian label: wrap in `dir="auto"` / `<bdi>`.
- Accessibility: provide a data table or text summary for each chart; never encode status by colour only.

## 10. Export
- **CSV for Excel:** UTF-8 **with BOM** (`\uFEFF`), CRLF line endings, escape quotes, neutralise formula injection (`=+-@` prefix) - `toCSV()` does all of this.
- **XLSX:** set sheet RTL (`openpyxl`: `ws.sheet_view.rightToLeft = True`; SheetJS: sheet `!views`/`RTL` flag per version - verify), use a Persian-capable font in cells, keep numbers numeric (not text with Persian digits), store dates as real dates.
- **PDF:** browsers' print-to-PDF shapes Persian correctly via CSS (`@media print`, `@page`) and is the most reliable path for client-side tools. Libraries that draw text themselves (jsPDF without shaping, naive canvas) produce disconnected/reversed letters. Server-side Python: use `arabic-reshaper` + `python-bidi` with ReportLab/Matplotlib and a TTF font, or render HTML via headless Chromium. State which path was used and show a rendered page as evidence.
- Filenames: avoid exotic characters; keep ASCII-safe names plus a Persian title inside the file.

## 11. RTL test checklist (record results; do not claim without running)
- [ ] `lang`/`dir` correct; `scripts/rtl_lint.py` clean or waivers explained.
- [ ] Glyph test string renders in the real font (not fallback); ZWNJ visible/working.
- [ ] Persian, Latin and mixed content in: headings, buttons, inputs, tables, tooltips, toasts, empty states.
- [ ] Numbers: negative, percentage, 10+ digit, decimals, Rial/Toman labels, tabular alignment.
- [ ] Dates: Jalali display, leap year (e.g. 30 Esfand 1403), month boundaries, week starts Saturday.
- [ ] Icons/arrows mirrored where directional; keyboard arrows correct in tabs/sliders/menus.
- [ ] Charts and tables: axis direction decision applied, labels not clipped, tooltips readable.
- [ ] Search finds ي/ی, ك/ک, with/without ZWNJ, Persian/Latin digits.
- [ ] Export: CSV opens correctly in Excel; XLSX RTL; PDF letters connected.
- [ ] Narrow mobile width (360px) and 200% zoom (WCAG reflow).
