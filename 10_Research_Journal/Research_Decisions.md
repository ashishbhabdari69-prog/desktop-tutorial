# Research Decisions

A decision log. Each entry records the choice made, the alternatives rejected, the reason, and what would reverse the decision. This exists so that a reader can see the project's reasoning, not only its conclusions — and so that later changes are visible as changes rather than appearing to have always been the case.

---

## D01 — Research question reframed from causal to relational

**Date:** 12 December 2026
**Decision:** Ask *what is the relationship between youth unemployment and labour migration, and what does its structure imply about causes?* rather than *does unemployment cause migration?*
**Alternatives rejected:** (a) keep the causal question and infer from provincial aggregates; (b) keep the causal question and use the designed survey as evidence.
**Reason:** No dataset links individual pre-migration employment status to migration. Provincial aggregates would require ecological inference, and a 20–30 person purposive sample cannot identify a causal parameter. Both alternatives would have produced a confident answer to a question the data cannot answer.
**What would reverse it:** access to DoFE's individual permit records linked to a labour-force survey, or a panel dataset.

## D02 — Secondary research as the evidence base; primary research designed only

**Date:** 12 December 2026
**Decision:** All findings rest on published data. The survey and interviews are designed, documented, and explicitly not conducted.
**Alternatives rejected:** conducting the survey with classmates (no consent framework, no supervision, no time); omitting primary design altogether.
**Reason:** An unsupervised survey of minors and young adults raises consent and privacy problems that a Grade 11 project cannot resolve on its own; and a designed instrument demonstrates methodological competence without pretending to evidence.
**What would reverse it:** written teacher approval, a consent process, and a revised timeline.

## D03 — Refuse to present a five-year unemployment "trend"

**Date:** 15 December 2026
**Decision:** Report 11.4 per cent (NLFS 2017/18) and 12.6 per cent (NLSS IV 2022/23) as two separate survey estimates, never as a change.
**Alternatives rejected:** presenting them as a trend line, which is the common practice in news coverage.
**Reason:** The instruments differ in questionnaire design, sample frame and reference period. The difference between them is not a measured change, and plotting it as one would be a fabricated time series.
**What would reverse it:** a comparability study establishing that the two instruments measure the same construct.

## D04 — Use the NRB remittance series; exclude the 35.8 per cent figure

**Date:** 17 December 2026
**Decision:** Report 25.3 per cent (2023/24) rising to 28.2 per cent (2024/25). Record the 35.8 per cent figure as unused and unexplained.
**Alternatives rejected:** using the higher figure because it makes the dependence argument stronger; averaging the two.
**Reason:** The central bank's own series is internally consistent and reproducible. The higher figure cannot be reconciled with it and would overstate the argument. Averaging incommensurable figures manufactures a number that no source reports.
**What would reverse it:** locating the World Bank table and establishing that it measures something the NRB series does not.

## D05 — Report competing informality measures side by side

**Date:** 18 December 2026
**Decision:** Report 62.2 per cent (enterprise-based, NLFS 2017/18) and 84.6 per cent (worker-based, 2024) with their definitions named, and state explicitly that they are not a trend.
**Alternatives rejected:** choosing the more dramatic figure; choosing the official NLFS figure and ignoring the other.
**Reason:** They measure different populations. Choosing either alone would misrepresent the evidence; reporting both teaches the reader why the number varies, which is more useful than a single number.
**What would reverse it:** an official reconciliation of the two measures.

## D06 — Keep the disproved hypothesis in the paper

**Date:** 13 December 2026
**Decision:** The starting hypothesis (that education raises youth unemployment) is stated, then shown to be unsupported by NLSS IV, then replaced with a revised explanation. It is not deleted from the record.
**Alternatives rejected:** rewriting the project as though the correct framing had been the starting point.
**Reason:** A hypothesis that was tested and rejected is a result. Removing it would misrepresent the research process and would hide the strongest evidence that the project was genuinely investigative rather than confirmatory.
**What would reverse it:** nothing; this is a matter of integrity, not of evidence.

## D07 — Every statistic carries a verification status

**Date:** 14 December 2026
**Decision:** Three statuses (`verified_primary_text`, `verified_secondary`, `pending_primary_check`), applied to all 78 logged statistics and propagated into the paper's caveats.
**Alternatives rejected:** binary verified/unverified, which collapses "read the table" and "read a newspaper's summary of the table" into one category.
**Reason:** The distinction between a figure read in the issuing institution's report and one read in a newspaper's account of it is exactly the distinction a reader needs in order to judge the claim.
**What would reverse it:** nothing; the register is the project's main methodological contribution.

## D08 — Charts generated from code, never hand-edited

**Date:** 19 December 2026
**Decision:** All six figures are produced by `make_charts.py` reading `Verified_Statistics.csv`. No figure is drawn by hand or edited in an image editor.
**Alternatives rejected:** hand-built charts in a spreadsheet, which cannot be audited.
**Reason:** A chart that can be regenerated from a script and a CSV can be checked by anyone; a chart edited by hand cannot. This also makes corrections propagate: fixing a number in the CSV fixes the chart.
**What would reverse it:** nothing.

## D09 — Notion as a management layer, not a second copy of the research

**Date:** 20 December 2026
**Decision:** Notion holds status, tasks, decisions, source metadata and links. Documents and datasets stay in GitHub; the deck stays in Google Slides.
**Alternatives rejected:** mirroring the full text of documents in Notion, which would create two versions of every file and no way to know which was current.
**Reason:** One canonical copy of each artefact. Notion answers "where is this and what state is it in"; GitHub answers "what does it say".
**What would reverse it:** a collaborator who needs to comment on text inside Notion, which would justify pulling specific sections in as read-only copies with links back.

## D10 — No costed recommendations

**Date:** 20 December 2026
**Decision:** The eight recommendations are not given fiscal costs, even though a costed proposal looks more professional.
**Alternatives rejected:** estimating unit costs from unrelated programmes to produce a plausible total.
**Reason:** No data on unit costs per employment-service centre or per apprenticeship place were available. An invented cost would be the most damaging kind of fabrication in a policy document, because it would be quoted.
**What would reverse it:** MoLESS budget documents and programme expenditure reports.

## D11 — Primary sampling would be purposive, not random

**Date:** 15 December 2026
**Decision:** If approved, the survey samples 20–30 people aged 18–24 purposively, and reports itself as descriptive only.
**Alternatives rejected:** attempting a random sample from a school or ward list, which would look more rigorous while being unrepresentative anyway at that size.
**Reason:** A small random sample invites inference it cannot support; an explicitly purposive sample does not. The design question is not "how do we make 25 people representative" but "what can 25 people legitimately tell us", and the answer is: how people reason, not how many do what.
**What would reverse it:** a sampling frame and resources for a genuinely representative sample of at least several hundred.

## D12 — Exclude student migration from the migration measure, but discuss it

**Date:** 16 December 2026
**Decision:** The migration figures used are labour permits. Student departures are reported separately and are not added to them.
**Alternatives rejected:** summing labour and student departures into a single "emigration" figure, which would be a more dramatic number.
**Reason:** They are recorded in different systems, they have different intentions and durations, and adding them would double-count anyone who later converts status.
**What would reverse it:** a published dataset reconciling the two flows at individual level.
