# Research Journal — Progress Log

A dated record of what was actually done. Entries are written when work happens, not reconstructed at the end. Where a decision was changed, the earlier entry is left in place and a later entry records the change — the journal shows the reasoning process, including its wrong turns.

---

## 3–6 December 2026 — Starting point

Received the assignment brief and the two source documents supplied by the school (a proposal and a research notebook). Read both fully before writing anything.

Initial hypothesis from the notebook: that unemployment among educated youth drives emigration, and that this is a "low return on education" problem. Marked it as a hypothesis to be tested, not a finding to be supported.

Set up a folder structure and copied the original uploads verbatim into `00_Source_Documents_As_Received/` so that nothing I later change can overwrite what I was given.

**Open at this point:** whether the school wants a literature review or an original study; how much statistics a Grade 11 project is expected to contain.

---

## 7–9 December 2026 — First search round, and the first surprise

Worked through National Statistics Office, World Bank, ILO and Department of Foreign Employment publications. The NLSS IV 2022/23 statistical report was the single most useful document: it is a national probability sample, its methodology is published, and it contains employment status by age, sex, education and province.

**The surprise:** NLSS IV shows unemployment *falling* with education — 18.1 per cent for those with basic schooling against 6.3 per cent for bachelor's degree holders. My starting hypothesis predicted the opposite.

The widely quoted figure of 26.1 per cent graduate unemployment turned out to come from an ILO study of youth aged 15–29 using data from before 2018. Different period, different age band, different instrument.

**Noted for later:** this means the notebook's framing needs to be revised, not just supplemented. I decided not to quietly drop the hypothesis — the correction is now a headline finding and is written up as a correction in the audit.

---

## 10–12 December 2026 — Choosing what to measure, and admitting what cannot be measured

Spent two sessions on the causal question: does unemployment cause migration?

Read the Department of Foreign Employment's published description of what it collects. It records age, sex, district, destination, occupation and salary. It does not record whether the applicant was working before applying, and there is no other dataset that links the two.

**Decision:** declare the causal question unanswerable with existing data, and say so in the paper rather than approximate an answer. This was uncomfortable — the assignment wants a research question answered — but an honest "this cannot be answered, here is what would be needed" is a stronger result than a fabricated causal claim.

From this point the paper's question became: *what is the relationship, and what does the pattern of association tell us about the mechanism?*

---

## 13–15 December 2026 — Building the statistics register

Started `Verified_Statistics.csv`. Rule adopted: **no number enters any document without a row in the register.** Each row records the figure, the source, the publication year, the data reference period, the exact table or page where available, the URL, and a verification status.

Three statuses were defined because binary "verified/unverified" turned out to be too crude:

- `verified_primary_text` — read in the issuing institution's own publication.
- `verified_secondary` — a figure reported by a credible outlet from a primary source I could not open directly.
- `pending_primary_check` — plausible, sourced, but not confirmed in the primary table.

78 statistics logged. Roughly a fifth are `pending_primary_check`, and the four most consequential of those are flagged in the limitations.

---

## 16–17 December 2026 — The remittance discrepancy

Found three different values for remittances as a share of GDP: 25.3 per cent (NRB, 2023/24), 28.2 per cent (NRB, 2024/25) and 35.8 per cent (a World Bank tracker figure cited in secondary reporting).

The 35.8 per cent figure is not consistent with the central bank's own series and is close to implausibly high. Investigated rather than picked: the likely causes are GDP vintage differences after the national-accounts revision, gross workers' remittances versus net secondary income, and fiscal-versus-calendar-year reporting.

**Decision:** use the NRB series only; record the 35.8 per cent figure in the register as unused and unexplained. It appears nowhere in the paper.

---

## 18–19 December 2026 — Charts

Wrote `make_charts.py` so every figure in the paper is regenerated from the CSV by one command. Six charts, navy and crimson, 200 dpi.

Two problems: a dimension mismatch at figure 5 (a plot call given an x-array of length 3 and a y-array of length 2 — the years array was being reused by mistake), and a twin-axis annotation that collided with the plotted line. Fixed both, then re-read the output images and corrected a misleading subtitle on figure 3, which implied a plateau where the underlying series is a decline followed by a rise in renewals.

**Learning recorded:** the charts are only as honest as their subtitles. A caption can misrepresent a series that the data plots correctly.

---

## 20 December 2026 — Writing the paper

Drafted the 23-section paper, then went back through it against the statistics register line by line. Three figures had drifted from their register entries and were corrected.

Then read the paper a second time asking a single question of each paragraph: *does this claim have a citation, and does the citation actually say this?* This found the problem in A03 — the youth unemployment rate was quoted four times without the participation rate beside it, which materially changes what the number means.

---

## 20 December 2026 (later) — Building the management layer

Created the Notion workspace: a dashboard with ten sections, one per part of the project — overview, objectives, literature, sources, progress, journal, decisions and corrections, data collection, pending tasks, and the final checklist.

Rule set for Notion: it is a *management* layer. Files and datasets stay in GitHub; the presentation stays in Google Slides. Notion records status and points to the other two, so there is one copy of every document and no risk of two versions of the truth.

**What I deliberately did not do:** I did not tick anything in the checklist that was not done, and I did not write journal entries for work I did not do. The primary research section of the dashboard says "designed, not conducted" in every place it appears.

---

## Standing unresolved questions

1. Has the 45–64 unemployment rate been reported as 7.5 or 8.0 per cent? One of the two readings is wrong.
2. Are the education and quintile gradients reproducible from NLSS IV's own tables, or only from secondary analyses of it?
3. Will the school approve the exploratory survey? If not, the project is unaffected — the survey was never part of the evidence base.
4. Where did the 35.8 per cent remittance figure originate?
5. Does DoFE record prior employment status anywhere, even if unpublished?

---

## What I would do differently

- **Read the primary tables before writing any prose.** The first draft was written from secondary reporting and had to be re-verified afterwards. Reading NLSS IV first would have saved a full revision cycle.
- **Keep the register from day one.** It was started on day ten. Reconstructing the provenance of figures already used was slow and error-prone, and it is how A05 survived as long as it did.
- **Test the hypothesis against the strongest contrary evidence earlier.** The education finding was available in the first search round; I noticed it on day four because I was looking for confirmation of the notebook's claim rather than testing it.
