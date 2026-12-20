# Data Collection Template

Use these templates for any figure added to the project, whether from a PDF, a press release or an interview. The purpose is to make it impossible to add a number to the paper without also recording where it came from and what it means.

---

## Template 1 — Secondary statistic log

Copy this block into `03_Data_and_Statistics/Verified_Statistics.csv` (one row per statistic).

```
stat_id:            ST__
theme:              Unemployment | Employment | Participation | Education | Migration |
                    Remittances | Macroeconomy | Wages | Policy | Labour market |
                    Demography | Poverty | Inequality
indicator:          plain-language name of the measure
value:              number only, no commas
unit:               e.g. % of labour force | permits | NPR billion | days
period:             REFERENCE PERIOD OF THE DATA (not the publication year)
geography:          Nepal | province | destination country
source_id:          S__ (must exist in Source_Register.csv)
definition_note:    what it measures, and any comparability warning
status:             verified_primary_text | verified_secondary | pending_primary_check
```

**Decision rule for `status`**
- Read the number in the document that publishes it → `verified_primary_text`
- Read the number in a report *about* the document → `verified_secondary`
- Could not reach the publishing document at all → `pending_primary_check`, and the figure may not support a conclusion.

---

## Template 2 — Source record

Copy into `08_References/Source_Register.csv`.

```
source_id:      S__
author_org:     organisation or author as it appears on the document
year:           publication year of the edition used
title:          full title, including subtitle
publisher:      publisher / issuing body
url:            direct link if one exists; otherwise the portal
data_period:    the period the source reports on
type:           official statistical report | administrative data | institutional study |
                legislation | news report
tier:           1 | 2 | 3   (see 02_Literature_Review/Source_Analysis.md)
status:         verification level of the source
accessed:       YYYY-MM-DD
notes:          what the source is used for, and any caution
```

---

## Template 3 — Reading note for a table or chart in a PDF

Fill this in before extracting anything, so that definitions are settled first.

| Field | Entry |
|---|---|
| Document, table number, page | |
| What the table's rows are | |
| What its columns are | |
| Denominator used (population? labour force? employed?) | |
| Reference period | |
| Age or population restriction | |
| Any footnote that changes the meaning | |
| Figure(s) extracted, with units | |
| Definition matches an existing row in my dataset? | Yes — do not duplicate / No — new row needed |
| Anything that conflicts with a figure I already hold? | |

The last row is the one students skip and should not: **a new figure that contradicts an old one is more informative than a new figure that agrees with it.**

---

## Template 4 — Survey entry (if the primary component is approved)

One row per respondent. No names anywhere in the file.

| Column | Content |
|---|---|
| `code` | R01, R02 … (links to the paper form) |
| `date` | YYYY-MM-DD |
| `location_type` | college / workplace / other |
| `q1_age` | years (18–24 only; any row outside this range is a data-entry error and must be deleted) |
| `q2_education` | category code 1–6 |
| `q3_sex` | F / M / PNS |
| `q4_main_activity` | category code 1–6 |
| `q5_job_type` | category code 1–5, blank if not working |
| `q6_income_band` | category code 1–6 |
| `q7_search_duration` | category code 1–5, blank if not searching |
| `q8_search_channels` | semicolon-separated codes (multi-response) |
| `q9_offers` | 0 / 1 / 2+ |
| `q10_worked_abroad` | Y / N |
| `q11a_months_abroad` | number, blank if never |
| `q11b_reason` | category code 1–6 |
| `q12_considering` | definitely / probably / probably not / no / dk |
| `q13_main_reason` | category code 1–8 |
| `q14_text` `q15_text` `q16_text` | verbatim, with identifying details replaced by `[removed]` |
| `enumerator_note` | anything that affected the interview |

---

## Template 5 — Interview record

| Field | Entry |
|---|---|
| Interviewee code | I01, I02 … |
| Role description (for citation) | e.g. "an Economics teacher at a college in Bagmati Province" |
| Date, duration, mode | |
| Consent to record | Yes / No |
| Question-by-question notes | mark `[fact]` or `[view]` on each |
| Quotations approved for use | Yes / No / Pending |
| Claims made with numbers | record as *their* claim, attributed |
| What surprised me | |

---

## Template 6 — Decision log entry

Every time an analytical choice is made that a reader might query, record it in `10_Research_Journal/Research_Decisions.md`:

```
DATE:
DECISION:
ALTERNATIVES CONSIDERED:
WHY THIS ONE:
EVIDENCE:
WHAT WOULD CHANGE IT:
```
