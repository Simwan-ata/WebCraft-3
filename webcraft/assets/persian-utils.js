/* persian-utils.js — dependency-free helpers for Persian/RTL web tools. (UMD: works in <script>, Node, bundlers)
 * Contents: text normalisation, digit conversion, number/Rial/Toman formatting, Jalali<->Gregorian conversion,
 *           Persian-aware search & sort, CSV (Excel-safe) export with injection guard.
 * Jalali algorithm: standard 33-year-cycle arithmetic (same family as jalaali-js, MIT); verified against
 * Intl 'persian' calendar by the dev package's test (Jalali conversion checked for every day 1900-2100 Gregorian).
 */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.PersianUtils = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  /* ---------- 1. Normalisation ---------- */
  var FA_DIGITS = "۰۱۲۳۴۵۶۷۸۹", AR_DIGITS = "٠١٢٣٤٥٦٧٨٩";

  /** Arabic-script digits (Persian ۰-۹ and Arabic-Indic ٠-٩) -> ASCII 0-9. Also ٫ (decimal) -> '.', ٬ (thousands) -> ''. */
  function toLatinDigits(s) {
    return String(s == null ? "" : s)
      .replace(/[۰-۹]/g, function (d) { return FA_DIGITS.indexOf(d); })
      .replace(/[٠-٩]/g, function (d) { return AR_DIGITS.indexOf(d); })
      .replace(/٫/g, ".").replace(/[٬،]/g, "");
  }
  /** ASCII digits -> Persian digits (display only; never store or parse these). */
  function toPersianDigits(s) { return String(s == null ? "" : s).replace(/\d/g, function (d) { return FA_DIGITS[+d]; }); }

  /** Canonical form for storage/comparison: Arabic ي/ك/ە -> ی/ک/ه, strips tatweel, normalises spaces; keeps ZWNJ. */
  function normalizeFa(s) {
    return String(s == null ? "" : s)
      .replace(/[يىئ]/g, function (c) { return c === "ئ" ? "ئ" : "ی"; })
      .replace(/ك/g, "ک").replace(/[ەۀة]/g, "ه")
      .replace(/ـ/g, "")
      .replace(/[\u200E\u200F\u202A-\u202E\u2066-\u2069]/g, "")      // stray bidi controls from copy-paste
      .replace(/[  ]/g, " ").replace(/\s+/g, " ").trim();
  }
  /** Search key: normalizeFa + Latin digits + strip diacritics + ZWNJ->nothing + lowercase. */
  function searchKey(s) {
    return toLatinDigits(normalizeFa(s)).replace(/[ً-ٰٟ]/g, "").replace(/\u200C/g, "").toLowerCase();
  }
  function matches(haystack, needle) { return searchKey(haystack).indexOf(searchKey(needle)) !== -1; }
  var collator = typeof Intl !== "undefined" && Intl.Collator ? new Intl.Collator("fa", { numeric: true, sensitivity: "base" }) : null;
  function compareFa(a, b) { return collator ? collator.compare(String(a), String(b)) : String(a) < String(b) ? -1 : 1; }

  /** Parse a user-typed number (any digit script, ٬ or , separators, ٫ decimal). Returns NaN if not numeric. */
  function parseNumber(s) {
    var t = toLatinDigits(s).replace(/,/g, "").replace(/\s/g, "");
    return /^[-+]?\d*\.?\d+$/.test(t) ? Number(t) : NaN;
  }

  /* ---------- 2. Formatting ---------- */
  function formatNumber(n, opts) {                         // fa-IR digits and separators
    return new Intl.NumberFormat("fa-IR", opts || {}).format(n);
  }
  function formatNumberLatin(n, opts) {                    // Latin digits, Persian-friendly grouping: use in tables/exports
    return new Intl.NumberFormat("en-US", opts || {}).format(n);
  }
  /** Money: ALWAYS show the unit. unit: 'ریال' | 'تومان'. Convert explicitly; never mix silently. */
  function formatMoney(amount, unit, opts) {
    return formatNumber(amount, Object.assign({ maximumFractionDigits: 0 }, opts)) + " " + (unit || "ریال");
  }
  function rialToToman(r) { return r / 10; }
  function tomanToRial(t) { return t * 10; }
  /** Compact: 1250000000 -> '۱٫۲۵ میلیارد' (Persian magnitude words). */
  function formatCompact(n, digits) {
    var a = Math.abs(n), units = [[1e12, "هزار میلیارد"], [1e9, "میلیارد"], [1e6, "میلیون"], [1e3, "هزار"]];
    for (var i = 0; i < units.length; i++) if (a >= units[i][0]) return formatNumber(n / units[i][0], { maximumFractionDigits: digits == null ? 2 : digits }) + " " + units[i][1];
    return formatNumber(n, { maximumFractionDigits: digits == null ? 2 : digits });
  }

  /* ---------- 3. Jalali <-> Gregorian ---------- */
  var BREAKS = [-61, 9, 38, 199, 426, 686, 756, 818, 1111, 1181, 1210, 1635, 2060, 2097, 2192, 2262, 2324, 2394, 2456, 3178];
  function div(a, b) { return ~~(a / b); }
  function mod(a, b) { return a - ~~(a / b) * b; }
  function jalCal(jy) {
    var bl = BREAKS.length, gy = jy + 621, leapJ = -14, jp = BREAKS[0], jm, jump = 0, leap, leapG, march, n, i;
    if (jy < jp || jy >= BREAKS[bl - 1]) throw new RangeError("Invalid Jalali year " + jy);
    for (i = 1; i < bl; i += 1) {
      jm = BREAKS[i]; jump = jm - jp;
      if (jy < jm) break;
      leapJ = leapJ + div(jump, 33) * 8 + div(mod(jump, 33), 4); jp = jm;
    }
    n = jy - jp;
    leapJ = leapJ + div(n, 33) * 8 + div(mod(n, 33) + 3, 4);
    if (mod(jump, 33) === 4 && jump - n === 4) leapJ += 1;
    leapG = div(gy, 4) - div((div(gy, 100) + 1) * 3, 4) - 150;
    march = 20 + leapJ - leapG;
    if (jump - n < 6) n = n - jump + div(jump + 4, 33) * 33;
    leap = mod(mod(n + 1, 33) - 1, 4);
    if (leap === -1) leap = 4;
    return { leap: leap, gy: gy, march: march };
  }
  function g2d(gy, gm, gd) {
    var d = div((gy + div(gm - 8, 6) + 100100) * 1461, 4) + div(153 * mod(gm + 9, 12) + 2, 5) + gd - 34840408;
    return d - div(div(gy + 100100 + div(gm - 8, 6), 100) * 3, 4) + 752;
  }
  function d2g(jdn) {
    var j = 4 * jdn + 139361631;
    j = j + div(div(4 * jdn + 183187720, 146097) * 3, 4) * 4 - 3908;
    var i = div(mod(j, 1461), 4) * 5 + 308, gd = div(mod(i, 153), 5) + 1, gm = mod(div(i, 153), 12) + 1;
    return { gy: div(j, 1461) - 100100 + div(8 - gm, 6), gm: gm, gd: gd };
  }
  function j2d(jy, jm, jd) { var r = jalCal(jy); return g2d(r.gy, 3, r.march) + (jm - 1) * 31 - div(jm, 7) * (jm - 7) + jd - 1; }
  function d2j(jdn) {
    var gy = d2g(jdn).gy, jy = gy - 621, r = jalCal(jy), jdn1f = g2d(gy, 3, r.march), k = jdn - jdn1f, jm, jd;
    if (k >= 0) {
      if (k <= 185) return { jy: jy, jm: 1 + div(k, 31), jd: mod(k, 31) + 1 };
      k -= 186;
    } else { jy -= 1; k += 179; if (r.leap === 1) k += 1; }
    jm = 7 + div(k, 30); jd = mod(k, 30) + 1;
    return { jy: jy, jm: jm, jd: jd };
  }
  function toJalali(gy, gm, gd) { return d2j(g2d(gy, gm, gd)); }                   // gm is 1-12
  function toGregorian(jy, jm, jd) { var g = d2g(j2d(jy, jm, jd)); return { gy: g.gy, gm: g.gm, gd: g.gd }; }
  function isJalaliLeap(jy) { return jalCal(jy).leap === 0; }
  function jalaliMonthLength(jy, jm) { return jm <= 6 ? 31 : jm <= 11 ? 30 : isJalaliLeap(jy) ? 30 : 29; }
  function isValidJalali(jy, jm, jd) { try { return jm >= 1 && jm <= 12 && jd >= 1 && jd <= jalaliMonthLength(jy, jm); } catch (e) { return false; } }
  var MONTHS = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"];
  var WEEKDAYS_SAT_FIRST = ["شنبه", "یکشنبه", "دوشنبه", "سه‌شنبه", "چهارشنبه", "پنجشنبه", "جمعه"];  // Iranian week starts Saturday
  /** JS Date.getDay() (0=Sun) -> index in WEEKDAYS_SAT_FIRST. */
  function weekdayIndex(jsDay) { return (jsDay + 1) % 7; }
  /** Parse user input like '1403/07/15' or '۱۴۰۳-۷-۱۵' -> {jy,jm,jd} or null. Uses UTC-free pure arithmetic. */
  function parseJalaliString(s) {
    var m = /^(\d{4})\D+(\d{1,2})\D+(\d{1,2})$/.exec(toLatinDigits(s).trim());
    if (!m) return null; var jy = +m[1], jm = +m[2], jd = +m[3];
    return isValidJalali(jy, jm, jd) ? { jy: jy, jm: jm, jd: jd } : null;
  }
  function formatJalali(j, style) {
    var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
    if (style === "long") return toPersianDigits(j.jd) + " " + MONTHS[j.jm - 1] + " " + toPersianDigits(j.jy);
    return j.jy + "/" + p2(j.jm) + "/" + p2(j.jd);                                   // sortable, Latin digits
  }

  /* ---------- 4. CSV for Excel ---------- */
  /** Excel opens UTF-8 CSV with Persian text correctly only with a BOM. Guards against formula injection (= + - @ and tab/CR). */
  function csvCell(v) {
    var s = v == null ? "" : String(v);
    if (/^[=+\-@\t\r]/.test(s) && isNaN(Number(s))) s = "'" + s;
    return /[",\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
  }
  function toCSV(rows, withBOM) {
    var body = rows.map(function (r) { return r.map(csvCell).join(","); }).join("\r\n");
    return (withBOM === false ? "" : "\uFEFF") + body;
  }

  return {
    toLatinDigits: toLatinDigits, toPersianDigits: toPersianDigits, normalizeFa: normalizeFa, searchKey: searchKey,
    matches: matches, compareFa: compareFa, parseNumber: parseNumber,
    formatNumber: formatNumber, formatNumberLatin: formatNumberLatin, formatMoney: formatMoney, formatCompact: formatCompact,
    rialToToman: rialToToman, tomanToRial: tomanToRial,
    toJalali: toJalali, toGregorian: toGregorian, isJalaliLeap: isJalaliLeap, jalaliMonthLength: jalaliMonthLength,
    isValidJalali: isValidJalali, parseJalaliString: parseJalaliString, formatJalali: formatJalali,
    MONTHS: MONTHS, WEEKDAYS_SAT_FIRST: WEEKDAYS_SAT_FIRST, weekdayIndex: weekdayIndex,
    csvCell: csvCell, toCSV: toCSV
  };
});
