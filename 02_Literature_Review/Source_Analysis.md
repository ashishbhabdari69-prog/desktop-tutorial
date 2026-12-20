# Source Analysis

A source-by-source assessment of reliability, bias and *what each source can and cannot be used to argue*. This document exists because the most common failure in student research is not using a bad source — it is using a good source to support a claim it cannot support.

---

## Tier definitions

| Tier | Meaning | Consequence for use |
|---|---|---|
| **1** | Official statistical producer or government/international institution publishing its own data (NSO, MoLESS, DoFE, NRB, ILO, World Bank) | Can support a factual claim directly |
| **2** | Institutional research or reputable reporting that reproduces official data | Can support a factual claim if the underlying figure is identified |
| **3** | News, aggregator, or commentary | Can support a claim about *what is being said*, or a fact only after checking the primary source |

---

## Tier 1 sources

### S01 — NSO, *Nepal Living Standards Survey IV 2022/23* (2024)
- **What it is:** nationally representative household survey, 9,600 households, 800 enumeration areas, 15 analytical domains, fieldwork July 2022–June 2023, LSMS methodology.
- **Strengths:** the authoritative source for unemployment, participation, education, consumption, poverty and remittances; documented sampling; published tables.
- **Limits:** measures 2022/23 only; a household survey administered in Nepal cannot observe household members who are abroad, which biases the labour-force denominators for exactly the population of interest; the 19th ICLS framework places subsistence production outside the labour force, which lowers measured participation.
- **Can be used for:** levels of unemployment, participation, sex/age/province/education variation, remittance receipt.
- **Cannot be used for:** trends since 2023; anything about the employment status of migrants before departure; causal claims.

### S02 — MoLESS, *Nepal Labour Migration Report 2024* (published November 2025)
- **What it is:** official report built on DoFE administrative data for FY 2022/23 and 2023/24, plus census and NLSS material.
- **Strengths:** the only comprehensive published account of permits, destinations, sex, occupation, province of origin and returnees; includes the census absence counts and the study-NOC figure.
- **Limits:** administrative data measure *permissions*, not people; excludes migration to India, undocumented movement and student visas; records nothing about migrants' prior employment; published two years after the data period.
- **Can be used for:** scale, composition, provincial origin, circularity.
- **Cannot be used for:** number of unique individuals abroad; the employment status of migrants before leaving; causal inference.

### S03 / S04 — DoFE annual permit data (FY 2024/25, 2025/26)
- **What they are:** departmental counts released through press briefings and reported by news outlets; the underlying microdata is not public.
- **Strengths:** the most current figures available; internally consistent with the NLMR series.
- **Limits:** tier 2/3 because they reach the researcher through reporting rather than a published table; S04 in particular comes from a small aggregator.
- **Can be used for:** the recent trend and the new/renewal split.
- **Cannot be used for:** precise point estimates without corroboration; the 2025/26 figure should be re-checked against a DoFE publication before any formal submission.

### S05 / S06 — Nepal Rastra Bank, macroeconomic release and Annual Report 2024/25
- **Strengths:** the authoritative source for remittances, growth estimates and reserves; the Annual Report states the remittance/GDP ratio directly.
- **Limits:** remittance/GDP depends on the GDP vintage used, and Nepal has revised its GDP series. This is the source of the conflict documented in audit A06.
- **Can be used for:** remittance levels, growth rates, reserve adequacy.
- **Cannot be used for:** causal statements about remittances' effect on growth.

### S07 — ILO, *Assessment of Public Employment Services and Labour Market Policies in Nepal* (2025)
- **Strengths:** an external institutional assessment with documented fieldwork (December 2024–January 2025), a DOI, and quantified findings (63 per cent of centres registering no vacancies; 51 per cent with no IT registration).
- **Limits:** commissioned at the government's request, so it is not adversarial; measures service processes rather than employment outcomes; no counterfactual.
- **Can be used for:** describing the delivery capacity of the employment service.

### S08 — World Bank, *Nepal Poverty and Equity Brief* (2023)
- **Strengths:** independent reading of NLSS IV; supplies the out-of-labour-force figures by education (52 per cent secondary, 28 per cent tertiary) used in Finding F3.
- **Limits:** a brief, not a full report; some tables mix poverty lines and years.

### S09 — World Bank / ILO modelled estimates
- **Strengths:** consistent international series; useful for cross-country context.
- **Limits:** modelled, not measured; partially constructed from the same surveys; must not be spliced with survey-year figures.

### S17 — NSO, *Nepal Labour Force Survey 2017/18*
- **Strengths:** the previous dedicated labour-force survey; source of the 11.4 per cent unemployment and 62.2 per cent informal-sector figures.
- **Limits:** a different instrument from NLSS IV. The frequently quoted "unemployment rose from 11.4 to 12.6 per cent" compares two instruments, not two points in a single series.

---

## Tier 2 / 3 sources and how they are handled

| Source | Used for | Handling |
|---|---|---|
| **S15** The Hindu data analysis of NLSS IV | Age gradient; education and quintile gradients; absentee rates | Tier 3. These are the paper's most consequential numbers and are marked `pending_primary_check`. They are discussed as *a finding to be verified*, not as an established fact — and audit A02 lists verifying them as the top priority. |
| **S16** Kathmandu Post (2024) | Cross-check on headline NLSS IV figures; NLFS comparison values | Tier 3 but consistent with S01's own text on every figure it repeats. |
| **S14** ILO youth study via CESLAM (2016) | The origin of the 26.1 per cent graduate unemployment claim | Tier 2. Explicitly treated as historical and not spliced with NLSS IV. |
| **S18** Policy Nepal compilation | PMEP FY 2024/25 outcome figures | Tier 3. The figures are specific and plausible and corroborated in direction by the ILO assessment; flagged for replacement with a MoLESS source before publication. |
| **S19** Kantipur | Destination minimum wages; Nepal-set salary floors | Tier 3. Consistent with known policy positions (Qatar's 2021 non-discriminatory minimum wage; Malaysia's 2025 increase); exchange-rate conversions are indicative only. |
| **S20** Annapurna Express | CTEVT enrolment pattern | Tier 3. Used qualitatively; the specific numbers (800→1,700 institutions, 56,000→38,000 students) require a CTEVT annual report before being quoted. |
| **S10 / S11** World Bank CEM and Development Update | Growth context; 2030 jobs estimate; a remittance figure that conflicts with NRB | Marked `pending_primary_check`. The 35.8 per cent remittance figure in S11 is **not used** — see audit A06. |

---

## Two conflicts analysed rather than resolved by choice

**Conflict 1 — Remittances as a share of GDP.** NRB reports 25.3 per cent (2023/24) and 28.2 per cent (2024/25). One secondary source records 35.8 per cent for FY26, and a news article cites 26.89 per cent for 2024/25. The differences are consistent with (a) different GDP vintages — Nepal has revised its national accounts, and a smaller denominator raises the ratio; (b) gross workers' remittances versus net secondary income, which are different balance-of-payments lines; and (c) fiscal versus calendar year. **Decision:** use the NRB Annual Report series (25.3 → 28.2), state the series, and record the alternatives. The 35.8 per cent figure is not used anywhere.

**Conflict 2 — Youth unemployment by education.** The ILO study of the early 2010s found graduate unemployment at 26.1 per cent, three times the rate for those with no education. NLSS IV finds 6.3 per cent for bachelor's holders against 18.1 per cent for those with basic schooling. **Decision:** treat these as statements about different periods rather than as a contradiction, and state the reasoning explicitly (paper, Section 13.4). The alternative — silently preferring the NLSS IV figure because it is newer — would conceal a substantive change that deserves attention.

---

## Sources deliberately not used

- **Social-media and blog commentary** on youth migration: no verifiable data.
- **Aggregator statistics pages** (e.g. wage-comparison sites) offering Nepali salary figures with no published methodology: the numbers look precise and are unverifiable.
- **A widely circulated claim that ~1,500 Nepalis leave daily**: arithmetically close to the permit data (839,266 ÷ 365 ≈ 2,300 permits, not 1,500 departures) but it conflates permits with people and is inconsistent with the same sources that quote it. The paper uses the permit figures directly instead.
