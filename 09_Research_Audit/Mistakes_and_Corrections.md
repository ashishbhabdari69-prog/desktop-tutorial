# Mistakes and Corrections — Research Audit

**Purpose:** a record of every error, overstatement, unresolved conflict and corrected assumption identified in this project, including errors in my own earlier drafts. Academic accuracy matters more than making the project look finished.

**Format:** ID · problem · why it is wrong or weak · correction · evidence · status.

Status values: **Corrected** (fixed in the current documents) · **Open** (acknowledged, not yet resolvable) · **Flagged** (carried forward with a warning attached).

---

## A01 — "About 1.51 million labour approvals" quoted without its two-year frame

**Problem.** The first draft README presented ~1.51 million approvals as a headline, with the fiscal years in a footnote.
**Why it is wrong.** The figure covers two fiscal years combined (2022/23 and 2023/24), and is now superseded by newer data. Presented alone it reads as an annual figure and overstates the flow threefold.
**Correction.** Report per-year totals: 771,319 (2022/23), 741,297 (2023/24), 839,266 (2024/25), 792,187 (2025/26). The two-year total is used only where explicitly labelled.
**Evidence.** MoLESS (2025); DoFE (2025, 2026). Source register S02–S04.
**Status.** Corrected.

## A02 — Assuming that educated youth are the most likely to be unemployed

**Problem.** The research notebook's primary hypothesis (H1, "low return on education") assumed graduates face the highest unemployment, supported by a widely quoted ILO figure of 26.1 per cent graduate unemployment.
**Why it is wrong.** NLSS IV 2022/23 shows unemployment *falling* with education: 18.1 per cent among those with basic schooling against 6.3 per cent among bachelor's degree holders. The 26.1 per cent figure comes from an ILO study of the early 2010s, uses a different age band (15–29) and is not comparable with NLSS IV.
**Correction.** H1 was revised rather than deleted: the graduate problem operates through inactivity and exit (28 per cent of tertiary-educated are outside the labour force) rather than through open unemployment. The two sources are now explicitly treated as describing different periods, not as contradicting each other.
**Evidence.** NSO (2024) via secondary reporting; World Bank (2023) for the inactivity figures; ILO (2016) for the original claim's provenance.
**Status.** Corrected — but the education gradient figures are `pending_primary_check`. Verifying them is task P01.

## A03 — Quoting the youth unemployment rate without the participation rate

**Problem.** The first presentation emphasised 22.7 per cent as evidence of a youth employment crisis, without noting that youth labour-force participation is only about 26.5 per cent.
**Why it is weak.** The rate is computed on a small labour force. Quoted alone it implies mass youth joblessness, which the survey does not show.
**Correction.** Every mention of the youth rate now carries the participation rate alongside it, and the paper's Section 13.2 explains why.
**Evidence.** NSO (2024).
**Status.** Corrected.

## A04 — Treating "informal sector 62.2%" and "informal employment 84.6%" as the same statistic

**Problem.** Two informality figures circulate and were used interchangeably in early notes.
**Why it is wrong.** 62.2 per cent is an *enterprise-based* measure of the informal sector (NLFS 2017/18). 84.6 per cent is a *worker-based* measure of informal employment including agricultural self-employment (2024). They measure different populations and are not comparable.
**Correction.** Both are reported with their definitions named, and the paper explicitly warns against interchanging them.
**Evidence.** NSO (2019); World Bank (2023).
**Status.** Corrected.

## A05 — Discrepancy in the 45–64 unemployment rate

**Problem.** The project notebook records 8.0 per cent for ages 45–64; a secondary analysis of the same survey reports 7.5 per cent.
**Why it matters.** One of the two is wrong, or they refer to different tables (e.g. a Table 13.13 age breakdown versus a different cut).
**Correction.** Not resolved. The paper reports the range "7.5–8.0 per cent" and marks both as pending. The figure is not load-bearing for any conclusion.
**Evidence.** Project notebook extraction; The Hindu (2025).
**Status.** **Open.** Resolution requires reading NLSS IV Table 13.13 directly.

## A06 — Three conflicting values for remittances as a share of GDP

**Problem.** The sources tracker recorded remittances at "35.8 per cent of GDP in FY26". NRB reports 25.3 per cent (2023/24) and 28.2 per cent (2024/25). One news report cites 26.89 per cent for 2024/25.
**Why it matters.** The 35.8 per cent figure is implausibly high relative to the central bank's own series and would materially overstate dependence if used.
**Correction.** The NRB series is used exclusively (25.3 → 28.2). The 35.8 per cent figure is **not used anywhere** in the paper and is marked `pending_primary_check` in the source register. The likely causes of divergence are recorded: differing GDP vintages after national-accounts revision, gross workers' remittances versus net secondary income, and fiscal-year versus calendar-year reporting.
**Evidence.** NRB (2025, 2026).
**Status.** **Open** (the 35.8 per cent figure remains unexplained and unused).

## A07 — Comparing NLSS IV unemployment with a Labour Force Survey figure as if it were a trend

**Problem.** The commonly repeated statement "unemployment rose from 11.4 per cent to 12.6 per cent" was initially accepted as a five-year change.
**Why it is wrong.** 11.4 per cent comes from the Nepal Labour Force Survey 2017/18; 12.6 per cent from NLSS IV 2022/23. Different instruments, different samples, different questionnaires. The difference is not a measured change.
**Correction.** The paper names the instrument every time either figure appears, and refuses to present a trend line between them.
**Evidence.** NSO (2019); NSO (2024).
**Status.** Corrected.

## A08 — Migrant worker deaths figure

**Problem.** A figure of 1,217 deaths between July 2024 and April 2025 was carried from policy commentary into an early draft as established fact.
**Why it is weak.** The primary source is the Foreign Employment Board's records, which were not accessed. The route was secondary commentary.
**Correction.** Retained with an explicit caveat and marked `pending_primary_check`; it supports no conclusion.
**Evidence.** Migration policy literature citing Foreign Employment Board data.
**Status.** **Flagged.**

## A09 — "1,500 Nepalis leave daily" (a widely circulated claim)

**Problem.** The claim appears in several sources and was considered for use.
**Why it is wrong.** Permit data imply roughly 2,300 *permits* per day in FY 2024/25 (839,266 ÷ 365), not 1,500 departures; and permits are not persons, since nearly half are renewals by people already abroad. The figure conflates issuance with departure and persons with permits.
**Correction.** Not used. The paper reports annual permit totals and the new/renewal split.
**Evidence.** DoFE (2025); MoLESS (2025).
**Status.** Corrected (excluded).

## A10 — Employment status of migrants before departure

**Problem.** Early drafts implied that migrants were unemployed before leaving.
**Why it is wrong.** No Nepali dataset records this. The Department of Foreign Employment collects age, sex, district, destination and occupation — not prior employment status.
**Correction.** Stated explicitly as a data gap in the paper (§10.6) and as the basis of recommendation R1. The paper never asserts a pre-migration employment status.
**Evidence.** MoLESS (2025) describing DoFE administrative fields.
**Status.** Corrected.

## A11 — Ecological inference in the provincial comparison

**Problem.** The provincial paradox (weakest labour market sends fewest migrants) was initially written as if it described individuals.
**Why it is wrong.** A relationship across provinces need not hold for individuals within them. This is the ecological fallacy.
**Correction.** The finding is stated at province level, labelled an inference rather than a measurement, and four candidate mechanisms are listed without choosing among them.
**Evidence.** Methodological standard; NSO (2024); MoLESS (2025).
**Status.** Corrected.

## A12 — Presenting designed primary research as if it were evidence

**Problem.** The first presentation deck described a survey of 20–30 young adults in a way that could be read as a completed or planned activity with results.
**Why it is wrong.** No survey was conducted and no interview was held. Presenting designed instruments as evidence would be fabrication.
**Correction.** Every document now labels the primary component "designed, not conducted"; it appears in no findings summary; and the questionnaire and interview guide carry explicit status headers.
**Evidence.** Project record.
**Status.** Corrected.

## A13 — "~37% of approvals are renewals"

**Problem.** A single renewal share was used as though it were stable.
**Why it is weak.** The renewal share has been rising: 35.9 per cent (2022/23), 37.9 per cent (2023/24), 39.7 per cent (2024/25), 48.7 per cent (2025/26).
**Correction.** All four years are reported, and the rise is used as evidence of circularity.
**Evidence.** DoFE (2025, 2026); MoLESS (2025).
**Status.** Corrected.

## A14 — Employment-to-population ratio confused with employment rate

**Problem.** Some sources describe the 32.4 per cent employed share as an "employment rate", which invites comparison with other countries' employment-to-population ratios without noting the 19th ICLS treatment of own-use production.
**Why it is weak.** Nepal's low share partly reflects a measurement convention that excludes subsistence production, not only a weak labour market.
**Correction.** The paper names the denominator and the framework every time, and discusses the convention explicitly (§10.1, §13.5).
**Evidence.** ILO (2013); NSO (2024).
**Status.** Corrected.

## A15 — NEET rate used without a verified source

**Problem.** A NEET figure of roughly one-third of young people was used in an early draft's regional comparison.
**Why it is weak.** No official Nepali NEET series was located. Estimates vary by source and year.
**Correction.** The review now reports NEET as "reported estimates cluster around a third" and explicitly flags that Nepal publishes no consistent NEET series — which is itself presented as an evidence gap.
**Evidence.** ILO (2020) for the regional framing.
**Status.** **Open.**

---

## Unresolved items carried forward

| ID | Issue | What would resolve it |
|---|---|---|
| A05 | 45–64 unemployment: 7.5% vs 8.0% | Read NLSS IV Table 13.13 |
| A06 | Remittance/GDP: 35.8% unexplained | Locate the World Bank table it came from |
| A08 | Migrant deaths 1,217 | Foreign Employment Board annual data |
| A15 | NEET rate | ILO/NSO NEET series |
| P01 | Education and quintile gradients (18.1/6.3; 17.2/8.5) | NLSS IV tables, §13.8 |
| P02 | Youth LFPR 26.5% | NLSS IV Table 13.13 |

These are listed as pending tasks in the project tracker, and in Notion under **Pending Tasks**. None of them changes the paper's central argument; two of them (P01, P02) would materially strengthen it if confirmed.
