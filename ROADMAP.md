# Roadmap

Where Ticker Academy goes from the clickable prototype in this repo. Phases are ordered; timings are indicative.

## Phase 0: Prototype (done)

- [x] Four courses, 12 modules and 36 quiz questions with explanations
- [x] Four interactive labs: supply and demand, compounding, analyst desk, portfolio simulator
- [x] Eight chart exercises on real Apple and S&P 500 data
- [x] XP, five levels, streaks, ten badges, daily challenge
- [x] Pilot cohort leaderboard and completion view (sample data)
- [x] Light and dark themes, reduced motion, keyboard and touch support
- [x] Progress saved in the browser

## Phase 1: Pilot readiness (next 4 to 6 weeks)

Goal: run a real cohort of 25 to 50 learners and measure completion.

- [ ] Accounts and sign-in (email link), with progress synced to a backend instead of `localStorage`
- [ ] Real cohorts: invite codes, a live leaderboard, an instructor view of who is stuck where
- [ ] Event analytics: module started and passed, quiz answers, lab and exercise completion, drop-off per step
- [ ] Content review by a qualified educator; plain-language and accessibility audit (WCAG 2.2 AA)
- [ ] Privacy policy and terms; first names and initials only on shared boards
- [ ] Pilot success metrics: per-course completion against the sample baseline (78 / 61 / 44 / 29%), 7-day retention, quiz accuracy before and after

## Phase 2: Learning depth (months 2 to 4)

- [ ] Spaced review: missed questions come back in later daily challenges
- [ ] A larger question bank per module, so retakes are not identical
- [ ] Course 5, Personal finance in practice: budgets, emergency funds, debt, retirement accounts
- [ ] Course 6, Global markets: currencies, commodities, emerging markets
- [ ] More chart exercises: earnings gaps, sector rotation, bond-yield curves, volatility spikes
- [ ] A glossary with linked terms throughout modules
- [ ] Certificates on course completion

## Phase 3: Engagement and reach (months 4 to 6)

- [ ] Mobile-first PWA: installable, offline modules, streak reminders (opt in)
- [ ] Weekly cohort leagues and team challenges
- [ ] Teacher and employer dashboards with exportable progress reports
- [ ] Localisation: currency-neutral examples, then a first translated language
- [ ] A content pipeline: lessons as Markdown or JSON, so educators can edit without touching code

## Phase 4: Sustainability (6 months on)

- [ ] Choose a model: free for individuals, paid for institutions (schools, employers, credit unions)
- [ ] LMS integrations (LTI, Google Classroom)
- [ ] Partnerships for data and content review
- [ ] An independent learning-outcomes study

## Technical track (runs alongside)

| Now | Next |
| --- | --- |
| One `index.html` | Split into modules; component framework if needed |
| `localStorage` | API and database for users, progress, cohorts and events |
| Static data file | Versioned data pipeline (`scripts/build-market-data.py` → CI) |
| Manual checks | Playwright smoke tests for every course step, and accessibility checks in CI |
| GitHub Pages | Keep Pages for the static front end; add a hosted backend |

## Guardrails

- Education only: no trading, no product recommendations, no tips.
- Every chart carries "past patterns do not predict future prices".
- Simulations state their assumptions and are labelled "not a forecast".
