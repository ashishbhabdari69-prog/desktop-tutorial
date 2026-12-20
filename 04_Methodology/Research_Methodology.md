# Research Methodology

**Project:** Youth Unemployment and Foreign Migration in Nepal
**Status of the primary component: DESIGNED, NOT CONDUCTED.** No respondent has been approached. Nothing in the paper reports primary data.

---

## 1. Design rationale

The central research question requires two different kinds of evidence, and one student project cannot supply both.

*Establishing the level and composition of youth unemployment* requires a nationally representative household survey. NLSS IV has a sample of 9,600 households across 15 domains. A student cannot replicate that, and a small convenience sample presented as a substitute would be actively misleading.

*Understanding how young people reason about work and migration* requires talking to them. That is where a small sample can contribute — not as an estimate, but as evidence about mechanisms, language and stated reasoning.

The design therefore separates the two: **secondary data is the analytical backbone; primary data is exploratory and illustrative only.** The paper's findings rest entirely on the first. The second is designed and ready for approval, and is explicitly excluded from every conclusion.

---

## 2. Secondary component

### 2.1 Sources and their roles

| Source | Role in the design |
|---|---|
| NLSS IV 2022/23 (NSO) | Dependent-variable side: unemployment, participation, inactivity by age, sex, education, quintile, province |
| Nepal Labour Migration Report 2024 (MoLESS) | Independent-variable side: permit volume, destinations, sex, province of origin, returnees, census abstention counts |
| DoFE annual permit data | Time series and the new/renewal distinction, which measures circularity |
| NRB releases | Consequence side: remittance volume, GDP share, reserves |
| ILO (2025) PES assessment | Policy delivery: what the employment service actually does |
| World Bank briefs and CEM | Independent reading of NLSS IV; growth and jobs context |

### 2.2 Data management

Every extracted figure is entered into `03_Data_and_Statistics/Verified_Statistics.csv` with its source ID, definition, reference period and verification status. The rule applied throughout: **a figure is never entered without the definition that makes it comparable.** Where a definition is ambiguous, the ambiguity is recorded rather than resolved by assumption.

### 2.3 Analytical procedure

1. **Describe** — levels and shares, with denominators always stated.
2. **Disaggregate** — age, sex, education, consumption quintile, province.
3. **Triangulate** — compare across instruments; where they disagree, investigate and report the disagreement (see `02_Literature_Review/Source_Analysis.md`, §Conflicts).
4. **Discriminate between theories** — identify patterns on which competing explanations make *different* predictions, and use those patterns as tests. This is the method's core: the education gradient tests human-capital theory against signalling theory; the provincial pattern tests neoclassical against network accounts of migration.
5. **Interpret with causal restraint** — state the mechanisms consistent with each association, including those that would undermine the preferred reading.

### 2.4 Derived figures

Derivations are shown arithmetically in Appendix D of the paper. Derived values are hatched in charts and marked `derived` in the dataset so that no reader mistakes them for published figures.

---

## 3. Primary component (proposed)

### 3.1 Objective

To describe how a small group of young adults aged 18–24 in one district reason about employment, job search and migration, and to generate hypotheses and quotations for a future study. It is **not** designed to estimate any population parameter.

### 3.2 Population and sample

- **Target population:** adults aged 18–24, resident in the study district, not currently abroad.
- **Sampling:** purposive, with quotas to ensure a mix of (a) students, (b) employed, (c) unemployed and searching, and (d) returned migrants — because these four groups are expected to reason differently, and a purely convenience sample would over-represent students.
- **Target size:** 20–30 completed questionnaires. This is a descriptive sample; it is not powered for any statistical test and no significance testing will be conducted on it.
- **Exclusions:** anyone under 18; anyone unable to give informed consent; anyone currently in distress related to migration (e.g. a recent bereavement abroad), who will be offered the option to stop without explanation.

### 3.3 Instruments

- Structured questionnaire: `Survey_Questionnaire.md` (12 closed, 3 open questions; 8–10 minutes).
- Semi-structured interviews: `Interview_Guide.md` (3–5 interviews with Economics teachers; 1 with an Employment Service Centre officer if access is granted).
- Recording template: `Data_Collection_Template.md`.

### 3.4 Procedure

1. Obtain written approval from the supervising teacher and the college.
2. Approach respondents individually, in a neutral setting (college common room, not a workplace), with the information sheet.
3. Read the information sheet aloud; obtain verbal consent recorded on the consent line of the form.
4. Administer the questionnaire; the respondent may skip any question without giving a reason.
5. Code the form immediately (no names), and store it separately from the consent record.
6. Interviews: audio-recorded only with explicit permission; otherwise notes taken and read back for confirmation.

### 3.5 Ethics

Informed consent; voluntary participation; right to withdraw at any time without explanation; anonymity (code numbers, no names, no identifying details); no questions about household income beyond broad bands; no questions about undocumented migration; no inducement; data stored on a password-protected device and destroyed after submission on request. Full statement in `09_Research_Audit/Research_Limitations.md` and `01_Research_Proposal/Research_Proposal.md`, §7.

### 3.6 Analysis plan for primary data (if collected)

- Closed questions: frequency counts and simple percentages, reported with the base n for every item.
- Open questions: thematic coding into a maximum of six categories, with two illustrative quotations per theme.
- Triangulation against the secondary findings: the purpose is to see whether respondents' stated reasons are consistent with the mechanisms identified in the secondary analysis (wage differential, network, risk diversification, credential devaluation), and to note where they are not.
- **Prohibited uses:** no inference from the sample to the district, the province or Nepal; no correlation computed between migration intention and unemployment status (the sample is too small and self-selected for that to mean anything).

---

## 4. Validity, reliability and the threats that matter

| Threat | How it is handled |
|---|---|
| **Construct validity** — unemployment does not measure labour underutilisation | Participation, inactivity, informality and absenteeism analysed alongside the unemployment rate |
| **Ecological fallacy** — provincial patterns used to reason about individuals | Flagged at every point of use (paper, §16.2 and §18.3); conclusions stated at the level of provinces, not individuals |
| **Omitted variable bias** — migration correlates with many things | No multivariate claim is made; the paper states which mechanisms are consistent with the pattern and which cannot be separated |
| **Definitional drift** — figures from different instruments compared | Every figure carries its definition and period in the dataset; conflicts are reported, not resolved by preference |
| **Selection in the survey** — household surveys miss those abroad | Explicitly discussed as a source of bias in the labour-force denominators |
| **Researcher bias** — expecting to find that unemployment causes migration | Two hypotheses were formally revised against the data and the revisions are recorded (paper, §18.1–18.2) |
| **Primary-sample bias** — self-selection, small n | Primary data excluded from all conclusions; labelled exploratory wherever it appears |

---

## 5. What this methodology cannot do

It cannot establish causation. It cannot speak for Nepal as a whole from a 25-person sample. It cannot measure underemployment, informal earnings or recruitment costs, because no public dataset with those variables was identified. It cannot observe the counterfactual of a young person who migrated and what they would have earned at home.

The honest response to these limits is not to lower the ambition of the question but to state precisely which parts of it the evidence can reach — and to specify the data reform (paper, §20, R1) that would let the next researcher reach the rest.
