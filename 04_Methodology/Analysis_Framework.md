# Data Analysis Framework

This document sets out, **before** the results are interpreted, what each hypothesis predicts, which indicator would test it, and what result would count as a failure. Writing this in advance is what separates analysis from rationalisation.

---

## 1. The framework, restated

Youth unemployment and foreign migration are treated as **joint outcomes** of a labour market with weak formal job creation and low participation, with migration feeding back into that market through remittances, labour loss and network formation.

The framework is set out in full in the paper (§11). Its four testable predictions are:

| Prediction | If the framework is right | If the simple push story is right |
|---|---|---|
| P1: Education gradient | Unemployment falls with education | Unemployment rises with education (graduate mismatch) |
| P2: Provincial pattern | Migration is not highest where unemployment is highest | Migration is highest where unemployment is highest |
| P3: Participation | High inactivity accompanies high migration | Migration leaves participation unaffected |
| P4: Remittances | High dependence coexists with weak formal job growth | Remittances would raise domestic job creation |

---

## 2. Hypothesis-by-hypothesis decision rules

### H1 — Low return on education pushes graduates abroad
- **Test indicator:** unemployment rate by education level; share of tertiary-educated outside the labour force.
- **Predicted if true:** graduate unemployment markedly higher than the rate for those with basic schooling.
- **Result that would refute it:** graduate unemployment substantially lower than the rate for the less educated. *(This is what was found: 6.3% vs 18.1%.)*
- **Decision rule:** if refuted on unemployment but the graduate inactivity share is high, the hypothesis is **revised**, not discarded — the mechanism moves from unemployment to exit.

### H2 — Too few graduate-level jobs, and weak job quality
- **Test indicators:** sectoral composition of employment; average days worked by wage earners; growth of formal salaried employment.
- **Predicted if true:** employment concentrated in low-productivity activity, short working days, no growth in salaried jobs.
- **Result that would refute it:** rapid growth in formal salaried employment alongside high graduate unemployment.
- **Limit:** no direct time series of formal jobs was available, so the hypothesis is assessed through proxies and is marked *supported*, not *proven*.

### H3 — Education quality and skills mismatch
- **Test indicators:** TVET enrolment trend against institutional capacity; employer skill-gap reports; graduate accounts of entry requirements.
- **Predicted if true:** technical enrolment falling or stagnant while institutions expand; employers and graduates each reporting the other as the obstacle.
- **Result that would refute it:** technical enrolment rising fast with employer satisfaction and no reported experience barrier.
- **Limit:** no employer survey was accessible. Treated as *partially supported* on secondary description only.

### H4 — Fiscal and institutional capacity constraints
- **Test indicators:** programme reach (beneficiaries ÷ registrants); service capability of Employment Service Centres.
- **Predicted if true:** low reach, weak job-matching capability.
- **Result that would refute it:** high reach and functional vacancy registration. *(Found: 6.9% reach; 63% of centres register no vacancies.)*

### H5 — Multiple migration drivers, including education
- **Test indicator:** volume of study no-objection certificates against labour permits; separate administrative channels.
- **Predicted if true:** both channels large and growing, recorded separately.
- **Result that would refute it:** study migration negligible relative to labour migration.

### H6 — Peer expectations and a culture of migration
- **Test indicator:** stated intentions and reference-group effects in survey data.
- **Status:** **not testable with the data available.** Recorded as a hypothesis for the proposed primary component. Presenting it as a finding would be fabrication.

---

## 3. How each table in the paper should be read

| Analysis | Question it answers | The error to avoid |
|---|---|---|
| Headline indicator table | How big is the problem, on which denominator? | Reading 12.6% and 4.7% as contradictory rather than as different denominators |
| Age gradient | Who is unemployed? | Assuming the youth rate implies mass youth joblessness, when youth participation is only ~26.5% |
| Sex and province table | Where is exclusion concentrated? | Treating the participation gap as a gender *unemployment* gap |
| Education and quintile table | Does education protect against unemployment? | Concluding that education does not matter, when graduates' problem is inactivity |
| Permit time series | How large and how circular is migration? | Reading permits as people |
| Provincial comparison | Does migration track unemployment? | Inferring individual behaviour from provincial aggregates (ecological fallacy) |
| Remittance series | How dependent is the macroeconomy? | Treating correlation with weak job growth as proof of Dutch disease |
| Policy delivery table | Does the policy work? | Confusing a legal entitlement with a delivered service |

---

## 4. Interpretation rules applied throughout

1. **Denominator first.** Every percentage is reported with what it is a percentage of.
2. **Period first.** Every figure carries its reference period. A 2022/23 figure is not evidence about 2026.
3. **Two mechanisms is one too few.** Where an association is consistent with more than one explanation, all credible explanations are listed.
4. **Ecological inferences are labelled.** Any sentence moving from provincial data to individual behaviour is marked as an inference.
5. **No causal verbs without causal designs.** "Is associated with", not "causes", unless the design supports the stronger claim.
6. **Disconfirming evidence is reported as prominently as confirming evidence.** The education gradient and the provincial paradox are in the paper's headlines because they cut against the expected story.

---

## 5. Reproducibility check (run before submission)

- [ ] Every `stat_id` cited in the paper exists in `Verified_Statistics.csv`
- [ ] Every `source_id` in the dataset exists in `Source_Register.csv`
- [ ] Every figure in the paper that carries `pending_primary_check` is flagged in the text
- [ ] Every derived figure has its arithmetic shown in Appendix D
- [ ] Every chart's footnote names its `stat_id`s
- [ ] `python3 03_Data_and_Statistics/make_charts.py` regenerates every chart without error
- [ ] Every in-text citation appears in the reference list, and vice versa
