# Data Dictionary

**Files covered:** `Verified_Statistics.csv`, `Source_Register.csv`, `Charts/make_charts.py`

This dictionary exists so that any reader — a teacher, a moderator, a university admissions tutor — can check any number in the paper without asking the researcher what it means.

---

## 1. `Verified_Statistics.csv`

One row per statistic. 78 rows.

| Field | Meaning | Allowed values / notes |
|---|---|---|
| `stat_id` | Stable identifier, referenced in the paper and in chart footnotes (e.g. `ST01`) | `ST01`–`ST78` |
| `theme` | Analytical grouping | Unemployment, Employment, Participation, Education, Migration, Remittances, Macroeconomy, Wages, Policy, Labour market, Demography, Poverty, Inequality |
| `indicator` | Plain-language name of the measure | Free text |
| `value` | Numeric value | Number, no thousands separators |
| `unit` | Unit and, where needed, denominator | e.g. `% of labour force`, `permits`, `NPR billion` |
| `period` | **Reference period of the data**, not the publication year | e.g. `2022/23`, `2024/25`, `from 2025-07-17` |
| `geography` | Coverage | Nepal, province, or destination country |
| `source_id` | Foreign key to `Source_Register.csv` | `S01`–`S20` |
| `definition_note` | What the number actually measures, and any comparability warning | Free text |
| `status` | Verification level (see §3) | `verified_primary_text`, `verified_secondary`, `pending_primary_check` |

## 2. `Source_Register.csv`

| Field | Meaning |
|---|---|
| `source_id` | `S01`–`S20` |
| `author_org`, `year`, `title`, `publisher` | APA-style elements |
| `url` | Official link where one exists; `https://moless.gov.np`-style portal link where a document is not directly addressable |
| `data_period` | Period the source *reports on*, not when it was published |
| `type` | Official statistical report, administrative data, institutional study, legislation, news report |
| `tier` | 1 = official statistical or government source; 2 = institutional research (ILO, World Bank) or reputable secondary reporting of official data; 3 = news or aggregator reporting |
| `status` | Verification level of the source itself |
| `accessed` | Date the source was read |
| `notes` | What the source is used for, and any caution |

## 3. Verification statuses — the most important part of this document

**`verified_primary_text`** — the figure was checked against the text of the document that publishes it (the report's own prose, table or release). Example: 22.7 per cent youth unemployment, read in the NLSS IV text; 839,266 permits, read in the DoFE briefing as reported; NPR 1,723.27 billion remittances, read in the NRB release.

**`verified_secondary`** — the figure is reported by a reputable source citing the primary document, and the underlying table has not yet been inspected by the researcher. Example: the sex-disaggregated unemployment rates from Table 13.9, which come from the researcher's own extraction but have not been re-checked against the PDF page.

**`pending_primary_check`** — used only as supporting context, flagged wherever it appears in the paper, and **never used to support a conclusion**. Six statistics carry this status: the education and quintile gradients (which are discussed at length precisely because the reader should know they are pending), the 25–44 and 45–64 unemployment rates, the absentee rates, the migrant deaths figure and the 2030 jobs estimate.

This three-level scheme is deliberately conservative. A reader should be able to look at the `status` column and know exactly how much weight the dataset can bear.

## 4. Known comparability traps

| Trap | Detail |
|---|---|
| Unemployment rate vs. unemployed share | 12.6% is a share of the labour force; 4.7% is a share of all persons 15+. Both are correct; they answer different questions. |
| NLSS IV vs. NLFS | 12.6% (NLSS IV, 2022/23) and 11.4% (NLFS, 2017/18) come from different instruments. Their difference is not a measured change over time. |
| Informal sector vs. informal employment | 62.2% (enterprise-based, NLFS 2017/18) and 84.6% (worker-based, 2024) are not interchangeable. |
| Census absentee count vs. NLSS absentee estimate | 2,190,592 (census 2021) vs. 3,017,235 (NLSS 2022/23, reported in MoLESS 2025 Table 3.18). Different methods and dates; neither corrects the other. |
| NLSS IV vs. ILO modelled estimates | 22.7% (2022/23 survey) vs. 20.82% (2024 modelled). Model-based series are smoothed and should not be spliced with survey years. |
| Labour approvals vs. migrants | Permits, not people. One worker may hold several; India, undocumented movement and student visas are excluded. |
| Remittance/GDP | 25.3% (2023/24) and 28.2% (2024/25) from NRB; 35.8% appears in one secondary source for FY26. The NRB series is used; see audit A06. |
| Wage comparisons | Minimum wages are gross, nominal and converted at rates quoted in reporting. They ignore recruitment costs, living costs, purchasing power and non-payment. |

## 5. Derived figures and how they were derived

| Derived figure | Derivation | Shown in |
|---|---|---|
| 2022/23 new and renewal permits | Published two-year totals minus published 2023/24 components (Appendix D of the paper) | Figure 3, Table 15.1 |
| Renewal shares by year | Renewals ÷ total, per year | Table 15.1 |
| 2022/23 remittance inflow (chart only) | NPR 1,445.32bn ÷ 1.165, from the reported 16.5% growth rate | Figure 5 |
| PMEP reach rate | 55,151 ÷ 797,725 | Finding F9 |

Derived figures are hatched or annotated in the charts, and never presented as if published.

## 6. Reproducing the charts

```
python3 03_Data_and_Statistics/make_charts.py
```

Requires matplotlib. Values are read from the same numbers recorded in `Verified_Statistics.csv`; the figure footnotes name the `stat_id` of every series used, so the chain from chart to source is complete.
