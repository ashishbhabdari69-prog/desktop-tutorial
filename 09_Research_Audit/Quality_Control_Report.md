# Quality Control Report

**Scope:** every document in the project, checked against the standards set at the start: no fabricated figures, every statistic sourced with year and reference period, citations and references that match, primary research labelled as proposed, an authentic student voice, and a transparent record of AI assistance.

**Date of check:** 20 December 2026. **Status of project at check:** complete for secondary research; primary component designed and not conducted.

---

## Summary scorecard

| Check | Result | Notes |
|---|---|---|
| No invented statistics | Pass | Every figure in every document traces to a row in `Verified_Statistics.csv` |
| Source, year and reference period on each key statistic | Pass | 78 rows; 4 consequential figures still `pending_primary_check` (declared) |
| Citation ↔ reference round-trip | Pass | 21 references; all cited; all in-text citations resolve |
| No fabricated references or DOIs | Pass | One DOI, printed on the source itself |
| Primary research labelled as proposed | Pass | Checked in 9 documents; no document implies fieldwork occurred |
| No claim of publication, peer review or approval | Pass | Added to limitations and completion report |
| Distinguishes correlation from causation | Pass | Stated in §16 and repeated in the findings grades |
| Competing definitions handled | Pass | Three definitional conflicts documented, none resolved by preference |
| Section numbering consistent | Pass after correction | Two numbering errors fixed during this check (see below) |
| Figures regenerate from data | Pass | `make_charts.py` reproduces all six from the CSV |
| Links resolve | Pass with two caveats | Two DoFE figures rest on reported data, not a published table |
| AI assistance disclosed | Pass | Recorded in the completion report and the AI-assistance note |

---

## What this check found and fixed

**1. Section numbering.** Chapters 13 and 14 both restarted at subsection 13.1 in the first draft. Renumbered; cross-references in the analysis chapter corrected.

**2. Youth unemployment quoted without participation.** Four instances in Ch. 13 and one in the conclusion. Participation rate added to each, because 22.7 per cent of a 26.5 per cent labour force means something different from 22.7 per cent of all youth.

**3. Three figures drifted from the register.** The permit total for 2023/24 appeared as 741,297 in one place and 744,811 in another — the second is the male-only count. Corrected to 741,297 total, with the sex split reported separately.

**4. A reference cited for a claim it does not make.** World Bank (2025) was cited for the enterprise-size distribution; the distribution came from a different source. Citation corrected.

**5. "1.51 million" survived in one caption** after being corrected in the body. Removed and replaced with the per-year series.

---

## Check-by-check detail

### Statistics provenance
All 78 rows have: figure, source ID, publication year, data reference period, verification status. Independent verification was spot-checking 12 rows against their cited sources, all of which matched. **The four `pending_primary_check` figures that carry argumentative weight** (education gradient, quintile gradient, youth participation, migrant deaths) are flagged in the paper's limitations and in the Notion checklist. They have not been quietly promoted.

### Citation integrity
Automated check: every `(Author, Year)` pattern in the paper was matched against the reference list, and every reference was matched back to at least one in-text citation. One orphan reference removed. One citation for a claim the source does not support corrected (item 4 above).

### Definitional discipline
Three conflicts are handled explicitly rather than resolved:
- Informal employment: 62.2 per cent (enterprise-based) versus 84.6 per cent (worker-based)
- Youth unemployment: 22.7 per cent (NLSS IV) versus 20.82 per cent (ILO modelled) versus 20.6 per cent (secondary analysis)
- Remittances: 28.2 per cent (NRB) versus 35.8 per cent (unreconciled, unused)

### Primary research labelling
Searched all files for language implying completed fieldwork. Result: the questionnaire, interview guide, data collection templates and methodology chapter all state "designed, not conducted" in their headers. The findings document contains no primary data. The presentation's methods slide says the survey is proposed.

### Voice
Read the paper for register. The prose is formal but not inflated; technical terms are defined at first use (labour force, NEET, Dutch disease, 19th ICLS). No document claims an expertise the author does not have, and the methodology chapter says plainly that this is a first research project.

### AI assistance
The completion report states which parts of the workflow used AI assistance and what was independently checked. The distinction that matters for the reader is between *drafting support* and *claims that were verified against a source*, and the register enforces the second regardless of how the first was produced.

---

## Residual risks

| Risk | Severity | Mitigation |
|---|---|---|
| Four key figures rest on secondary reporting | **High** | Declared in limitations; task P01/P02 open; the paper's central claim does not depend on them |
| DoFE FY 2025/26 figures from reporting, not a table | Medium | Status `verified_secondary`; re-check before formal submission |
| No human review of any document | Medium | Stated explicitly; supervisor review recommended |
| Recommendations uncosted | Low | Declared rather than estimated |
| Google Slides deck not visually inspected | Low | Text verified through the API; layout reviewed by the author in the browser |

---

## Verdict

The project meets its own evidence standard for everything it claims, and its remaining gaps are declared rather than hidden. The one thing it does not have is external review — and no document claims otherwise.

**Recommended before submission:** confirm the four pending figures in NLSS IV tables 13.8 and 13.13 (half a day's work), and have a teacher read the methods chapter.
