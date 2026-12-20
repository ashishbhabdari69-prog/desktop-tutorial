# Project Summary and Repository Guide

**Everything this project contains, everything it found, and how to show it to somebody else.**

Prepared 20 December 2026. Read this if you want to understand the work in one sitting, or if you have ten minutes before an interview and need to be able to speak about it confidently.

---

## 1. What the project is, in one paragraph

A Grade 11 economics research project asking what the relationship is between youth unemployment and foreign labour migration in Nepal. It uses published government and institutional data — no fieldwork — and finds that the relationship is real but runs differently from the popular story. Youth unemployment is high (22.7%) but sits on a small labour force (about 26.5% participation). Unemployment *falls* as education and income rise, which contradicts the widely quoted claim that graduates are the worst affected. And the provinces with the weakest labour markets are not the ones sending the most migrants. The conclusion is that migration is driven less by joblessness than by the wage gap, the cost and networks that make leaving possible, and a labour market that fails to create jobs for anyone — employed or not.

---

## 2. What has actually been built

| Deliverable | Location | Size / state |
|---|---|---|
| Research paper | `05_Research_Paper/Complete_Research_Paper.md` | 23 sections, ~13,400 words, 6 embedded figures, 21 APA references, Appendices A–E |
| Statistics register | `03_Data_and_Statistics/Verified_Statistics.csv` | 78 rows, each with indicator, value, unit, period, geography, source, definition note, verification status |
| Source register | `08_References/Source_Register.csv` | 20 sources with URL, data period, type, tier, status, access date |
| Data dictionary | `03_Data_and_Statistics/Data_Dictionary.md` | Field-by-field definitions, the three verification statuses, 8 comparability traps, derived-figure arithmetic |
| Charts | `03_Data_and_Statistics/Charts/fig1–fig6` + `make_charts.py` | Six figures, regenerated from the CSV by one command |
| Proposal and objectives | `01_Research_Proposal/` | Proposal v2 (revised after the data contradicted the hypothesis) + objectives O1–O9 with completion tests |
| Literature review | `02_Literature_Review/` | Six themes with critiques, per-source strengths and limits, five open gaps |
| Methodology | `04_Methodology/` | Method chapter, 16-question survey, two interview guides, consent script, six recording templates, analysis plan |
| Findings and analysis | `06_Analysis/` | Ten findings graded A–D by evidential strength, critical analysis, eight recommendations |
| References | `08_References/References.md` | 21 APA 7th entries, checked in both directions against the text |
| Audit | `09_Research_Audit/` | 15 corrections (A01–A15), 19 limitations (L1–L19), QC report |
| Journal | `10_Research_Journal/` | Dated progress log, 12 decisions (D01–D12) with alternatives rejected |
| Presentation | Google Slides | 18 slides, 16:9, speaker notes in `07_Presentation/` |
| Dashboard | Notion | 10 sections: overview, objectives, literature, sources, progress, journal, decisions, data, tasks, checklist |
| Status reports | `README.md`, `COMPLETION_REPORT.md`, this file | |

---

## 3. The argument, in six steps

**Step 1 — Measure the problem properly.**
Nepal's youth unemployment rate is 22.7% (ages 15–24, NLSS IV 2022/23) against 12.6% for all ages 15+. But a rate is a fraction, and the denominator matters: only about 26.5% of 15–24-year-olds are in the labour force at all, against roughly 37% nationally. So the correct reading is *"a small labour force with a high share out of work"*, not *"a third of young people are unemployed"*. Most young Nepalis are studying, caring for family, or outside the labour force for other reasons.

**Step 2 — Test who is actually affected.**
The popular claim is that education raises unemployment. The data says the opposite: 18.1% for people with basic schooling, 6.3% for bachelor's degree holders. Income works the same way: 17.2% in the poorest consumption quintile, 8.5% in the richest. What the educated do have is a *withdrawal* problem — 52% of secondary-educated and 28% of tertiary-educated young people are outside the labour force entirely. Their problem is not that they are jobless and looking; it is that many have stopped looking, are studying further, or have left the country.

**Step 3 — Look at where the labour market fails.**
The structural story: agriculture is 61% of employment and 25% of GDP, so productivity per worker is low. Informality is 62.2% on the enterprise measure (NLFS 2017/18) and 84.6% on the worker measure (2024) — different measures, not a trend. About 95% of firms have fewer than ten workers, and small firms do not hire graduates or train them. The formal sector has hovered near 1.2 million jobs for a decade while the working-age population grows.

**Step 4 — Look at the state's machinery and find it broken.**
The Right to Employment Act 2018 guarantees 100 days of work (cut to 30 in practice). 63% of Employment Service Centres register no vacancies; 51% have no IT-based registration system. The Prime Minister's Employment Programme registered 797,725 people in FY 2081/82 and put 55,151 into work — 6.9% — for an average of 71.78 days each. So the institution exists, is funded, and does not perform job matching.

**Step 5 — Turn to migration and find it is not an unemployment response.**
Labour permits: 771,319 (2022/23), 741,297 (2023/24), 839,266 (2024/25), 792,187 (2025/26) — roughly 2,300 a day at the peak, with renewals rising from 35.9% to 48.7% of the total. That rising renewal share is the key: migration is becoming *circular*, people going, returning and going again. Over 85% of permits go to the GCC and Malaysia. If unemployment drove this, the province with the worst labour outcomes — Sudurpashchim — would send the most people. It sends among the fewest. Leaving costs money (recruitment fees, often debt-financed) and requires a network, so the people who can afford to leave are generally not the ones with no work at all.

**Step 6 — Price the consequences.**
Remittances are Rs 1,723.27 billion, 28.2% of GDP (up from 25.3%), and reach about 76.8% of households. That supports consumption and keeps the current account afloat, but it also pressures the tradable sector (Dutch disease), sustains a consumption-led economy, and makes the state dependent on the very outflow it should be reducing. Meanwhile the wage gap explains the decision: Nepal's minimum wage is NPR 19,550/month; Malaysia's is RM 1,700 (≈ NPR 53,000) and Qatar's QAR 1,000 (≈ NPR 34,000). Roughly 2.7 times the wage for the same labour is not a mystery — it is an incentive.

---

## 4. The numbers that matter

Everything below is in `03_Data_and_Statistics/Verified_Statistics.csv` with an ID (ST01–ST78), a source, a period and a verification status.

### Unemployment and participation (NLSS IV 2022/23)

| Indicator | Value | What it means | Caveat |
|---|---|---|---|
| Youth unemployment (15–24) | 22.7% | Share of the youth *labour force* without work and looking | Denominator is small — see next row |
| Overall unemployment (15+) | 12.6% | National rate | Not comparable to the 11.4% NLFS 2017/18 figure |
| Youth labour-force participation | ~26.5% | Share of all 15–24-year-olds in the labour force | **Pending table check** |
| National participation | ~37% | All ages 15+ | ILO modelled estimate is 39.75% — different method |
| Female participation | 24.4% | Against 53.7% for men | Gap is participation, not job-seeking |
| Madhesh female participation | 16.5% | Lowest in the country | Male LFPR there is 54.9% |
| Unemployed, ages 25–44 / 45–64 | 11.5% / 7.5% | Risk falls with age | 45–64 recorded elsewhere as 8.0% — unresolved |
| Poorest / richest consumption quintile | 17.2% / 8.5% | Unemployment falls with income | **Pending table check** |
| Basic schooling / bachelor's or above | 18.1% / 6.3% | Unemployment falls with education | **Pending table check** — carries the paper's main correction |
| Out of labour force, secondary / tertiary educated | 52% / 28% | The educated withdraw rather than queue | World Bank brief, verified secondary |
| Kathmandu Valley | 7.6% | Opportunity is spatially concentrated | — |

### Migration (DoFE / MoLESS)

| Indicator | Value | Note |
|---|---|---|
| Permits 2022/23 → 2025/26 | 771,319 → 741,297 → 839,266 → 792,187 | Peak in 2024/25 |
| Renewals as share of permits | 35.9% → 37.9% → 39.7% → 48.7% | Rising = migration becoming circular |
| Five-year total | 3,516,965 | — |
| Permits per day (peak year) | ~2,300 | ~800,000 a year ÷ 365 |
| Sex split (2024/25) | 744,811 men / 94,455 women | Women ~11% — and rising |
| Destination concentration | GCC + Malaysia > 85% | Narrow exposure to one region's demand |
| Student departures (2025/26) | Japan 81,219; UK 36,339; Australia 34,183 | A separate system — not added to labour permits |
| Returnees | >500,000 in each of 2022/23 and 2023/24 | Reintegration policy is thin |
| Worker deaths abroad | 1,217 (Jul 2024–Apr 2025) | **Flagged** — secondary source only |

### Macroeconomy (NRB 2025, 2026)

| Indicator | Value | Note |
|---|---|---|
| Remittances 2024/25 | Rs 1,723.27bn (+19.2%), USD 12.64bn | — |
| Remittances as share of GDP | 28.2% (from 25.3%) | A 35.8% figure circulates; irreconcilable, unused |
| GDP | Rs 6,107.2bn, growth 4.61% | — |
| Sector shares | Agriculture 25.16% / industry 12.83% / services 62.01% | Of GDP |
| Trade deficit | 25.0% of GDP | Remittances roughly offset it |

### Labour market and policy

| Indicator | Value | Note |
|---|---|---|
| Informality, enterprise-based | 62.2% | NLFS 2017/18 |
| Informality, worker-based | 84.6% | 2024 — includes agricultural self-employment |
| Firms with <10 workers | ~95% | Small firms do not hire graduates |
| ESCs registering no vacancies | 63% | ILO assessment 2025 |
| ESCs with no IT registration | 51% | Same |
| PMEP registrations → jobs | 797,725 → 55,151 (6.9%) | Average 71.78 days of work |
| NEET rate | ~35% | No consistent Nepali series exists |
| Jobs needed by 2030 | 3.3 million | World Bank CEM — pending check |
| Minimum wage | NPR 19,550/month (from 17 Jul 2025) | Basic 12,170 + dearness 7,380 |
| Malaysia / Qatar minimum wage | RM 1,700 (≈NPR 53,000) / QAR 1,000 (≈NPR 34,000) | ≈2.7× and ≈1.7× Nepal's |
| Arable land abandoned | ~37% | Land left idle as labour leaves |

---

## 5. What changed during the research (the honest part)

Four things the project got wrong and corrected. This section is why the work is credible.

**1. The starting hypothesis was wrong.** The project began from the notebook's claim that educated youth face the highest unemployment, supported by a widely quoted 26.1% graduate rate. NLSS IV shows 18.1% for basic schooling and 6.3% for bachelor's degrees. Resolution: the 26.1% comes from an ILO study of 15–29-year-olds using pre-2018 data — different period, age band and instrument. It is a correction, not a contradiction. The hypothesis stays in the paper, rejected, with the evidence that rejected it.

**2. The causal question was withdrawn.** The original question was "does unemployment cause migration?" No Nepali dataset links a person's employment status before migration to the decision to migrate, so the honest answer is "cannot be determined". Instead of inferring a cause from provincial aggregates, the paper says what would be needed to answer it — and makes that the first recommendation.

**3. "1.51 million approvals" was misleading.** It is a two-year total, presented as if annual. Corrected to a per-year series, with the two-year sum only ever labelled as such.

**4. The remittance ratio had three values.** 25.3%, 28.2% (central bank) and 35.8% (a tracker figure). The central bank series is used; the 35.8% figure appears nowhere and is recorded as unexplained.

---

## 6. Concepts you should be able to explain

If you can define these in one sentence each, you can hold your own in any conversation about this project.

- **Labour force** — people aged 15+ who are either working or actively looking for work. Studying, caring for family, or subsistence farming for own use is *outside* it.
- **Unemployment rate** — unemployed ÷ labour force. It says nothing about how many people are outside the labour force.
- **Labour-force participation rate (LFPR)** — labour force ÷ population. Nepal's low rate is why its unemployment rate can be high while most people are not "unemployed".
- **NEET** — not in employment, education or training. A broader measure than unemployment; Nepal has no consistent series.
- **19th ICLS framework** — the international standard (ILO, 2013) Nepal uses. Its key rule: own-use production of goods counts as work but sits outside the labour force for unemployment measurement. This single convention explains much of Nepal's strange-looking statistics.
- **Informal employment** — work without formal contract or social protection. Two incompatible measures circulate: *enterprise-based* (is the business informal? → 62.2%) and *worker-based* (is the job informal? → 84.6%). Never compare them as a trend.
- **Dutch disease** — a large inflow of foreign currency (here, remittances) raises the exchange rate and pulls resources into non-tradables, making exports and import-competing production less competitive.
- **Circular migration** — repeated departure and return rather than permanent emigration. Visible in Nepal's rising renewal share (48.7%).
- **Ecological fallacy** — inferring something about individuals from aggregate patterns. The provincial comparison in this project is an aggregate inference and is labelled as one.
- **Correlation vs causation** — two things moving together is not one causing the other. The project explains four candidate mechanisms rather than asserting one.
- **Primary vs secondary research** — data you collect yourself versus data someone else collected. This project is secondary; its survey exists only as a design.
- **Purposive sampling** — choosing respondents for a reason rather than at random. Honest for 25 people, because it does not pretend to represent a population.
- **Falsifiability** — stating in advance what evidence would prove you wrong. Slide 16 and §18.3 of the paper do this explicitly.

---

## 7. What is strong, and what is weak

**Strong.** Every number is traceable. The headline NLSS IV figures were read in the issuing institution's report. The definitional traps are handled explicitly rather than smoothed over. The hypothesis correction is documented. The policy analysis uses outcome data (6.9% conversion) rather than intentions. The charts regenerate from a script, so any reader can check them.

**Weak.** Four load-bearing figures — the education gradient, the quintile gradient and youth participation — come through secondary reporting and are still pending a table-level check. The causal question is unanswered. There is no primary data. There is no employer survey. The recommendations are uncosted. And no one except the author has read any of it.

That list is in `09_Research_Audit/Research_Limitations.md` at greater length, on purpose. A reader who finds a limitation you have already named trusts the rest more, not less.

---

## 8. What is still to do

| ID | Task | Why it matters |
|---|---|---|
| P01–P03 | Confirm the education gradient, quintile gradient and youth LFPR in NLSS IV Tables 13.8 / 13.13 | Removes the project's largest vulnerability — about half a day's work |
| P04 | Resolve 7.5% vs 8.0% (ages 45–64) | Small, but an unexplained conflict looks careless |
| P05 | Ask DoFE whether prior employment status is recorded | Decides whether recommendation R1 is a reform or just a publication |
| P06 | Trace the 35.8% remittance figure or drop the source | Integrity of the register |
| P07 | Ask the teacher to approve the survey | Nothing primary can happen without it |
| P09 | Have a teacher read the methods chapter | There is no external review at all |
| P13 | Check the four new slides in a browser | Their text is verified; their layout has not been seen |

---

## 9. Your GitHub repository — the honest answer

**Short answer: right now, nobody else can see it.** Two separate problems, and both need fixing before an interview.

### Problem 1 — the repository is private

`ashishbhabdari69-prog/desktop-tutorial` is set to **private**. A private repo is invisible to everyone except you and anyone you explicitly invite. It does not appear in Google, in GitHub search, or to an interviewer who types the URL.

### Problem 2 — even if it were public, the front page is empty

Your work is on the branch `arena/d8e8a0ea-desktop-tutorial`. The repository's **default branch is `main`**, and `main` still contains exactly one file: the GitHub Desktop tutorial README ("Welcome to GitHub Desktop!"). So a visitor who opened the repo today would find a tutorial, not a research project. The full project is one branch away — which is what pull request #1 is for.

### Problem 3 — the name and description say "tutorial"

The repo is called `desktop-tutorial` and its description reads "GitHub Desktop tutorial repository". That is the name GitHub Desktop gives every new repo. At an interview it reads as a test repository, not as work.

### What to do, in order

1. **Merge pull request #1** — that puts all 13 folders and both reports onto `main`, so the README renders on the repository's front page.
2. **Make it public** — Settings → General → Danger Zone → *Change repository visibility* → Public. (Only you can do this, and only if you are comfortable with the contents being public: your name is on it, and that is the point.)
3. **Rename it** — Settings → Repository name → something like `nepal-youth-unemployment-migration`. GitHub redirects the old URL, so nothing breaks.
4. **Rewrite the description and add topics** — e.g. *"Grade 11 economics research: youth unemployment and foreign labour migration in Nepal — 78 sourced statistics, reproducible charts, full audit trail"*, with topics `economics`, `nepal`, `labour-economics`, `migration`, `research`, `data-analysis`.
5. **Pin it** — on your GitHub profile, *Customize your pins*, and pin this repository so it is the first thing on `github.com/ashishbhabdari69-prog`.

After that, anyone with the link sees a README that explains the project in two minutes, and can click into any folder.

### How someone else checks it

- **By URL:** `https://github.com/ashishbhabdari69-prog/<repo-name>` — once public, no login needed.
- **By search:** Google and GitHub code search index only public repositories. Once public, searching `"youth unemployment" Nepal github` or your username will surface it. While private, neither will.
- **By collaborator invite:** Settings → Collaborators → add their username. They see a private repo without it ever becoming public. Useful for a teacher or a supervisor.
- **Commit history:** a visitor can open *Commits* and see the work was built over time, in steps, with messages. That is a credibility signal — it is hard to fake 38 files and a real audit trail.

### What to show, in what order (a 3-minute tour)

1. **README** — the question, the three findings, the folder map. Thirty seconds.
2. **`05_Research_Paper/Complete_Research_Paper.md`** — scroll the section headings, do not read it aloud. "23 sections, 13,400 words."
3. **`03_Data_and_Statistics/Verified_Statistics.csv`** — open the raw file. "Every number in the paper is one row here: source, year, data period, and a verification status."
4. **`09_Research_Audit/Mistakes_and_Corrections.md`** — this is the slide that wins interviews. "Here are fifteen things I got wrong and how I fixed them."
5. **The deck** — the 18-slide Google Slides link. Four findings slides.

Then stop. Let them ask.

### The three questions you will be asked, and the answers

**"Is this your own work?"** — "The research question, the decision to reject my own hypothesis, and the decision to withdraw the causal question are mine. I used AI as a research assistant and editor, and I kept a log of every decision. What I can defend is every number: I traced each one to a named source, and four failed verification and are flagged as pending."

**"What did you actually find?"** — "That migration is not mainly an unemployment response. The province with the worst labour market sends among the fewest migrants, because leaving costs money and needs a network. The binding constraint is the wage gap and the structure of the labour market, not joblessness."

**"What would you do differently?"** — "I wrote the first draft from secondary reporting and had to re-verify everything afterwards. I would read the primary tables first. And I would test my hypothesis against contrary evidence on day one instead of day four — the education finding was available in my first search round and I nearly missed it because I was looking for confirmation."

---

## 10. If you have 20 minutes to learn this

Read, in this order:

1. `README.md` — 3 minutes, the whole argument in brief.
2. Section 13 of the paper (unemployment levels and definitions) — 5 minutes.
3. `06_Analysis/Findings.md` — 5 minutes, the ten findings and how strongly each is supported.
4. `COMPLETION_REPORT.md`, §5 "How to defend the work in a viva" — 3 minutes.
5. Slide 14–17 of the deck — 4 minutes, the four findings slides.

Then say the argument out loud once, from memory, without the paper. If you can do that, you understand it.

---

## 11. One thing to keep in mind

The project's value is not that it found surprising answers. It is that every claim in it can be checked, the things that could not be checked are labelled, and the places where the evidence contradicted the author are written down. That is what research looks like before it is finished. Being able to say *"here is what I could not establish, and here is exactly what it would take"* is a stronger position in an interview than having a confident answer you cannot source.
