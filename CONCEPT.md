# Ticker Academy: product concept

## The idea

Most people meet markets through headlines ("the market fell 2%"), apps that make trading feel like a game, and advice that assumes knowledge they never got. Ticker Academy teaches the reasoning underneath: what a price is telling you, why rates move everything, how to read a company, and how to keep your own instincts from costing you money.

The model is a habit-forming learning app in the spirit of Duolingo or Khan Academy, aimed at finance. Short reads, instant feedback, hands-on labs and practice on real charts, held together by XP, levels, streaks and badges.

**One-line pitch:** a learning hub that takes someone from "the market was up today" to market fluent, in four short courses.

## Who it is for

- **Adult beginners** with a first job, a first savings account or a workplace pension, who want to understand what they own.
- **Students** in economics, business or personal-finance classes, studying in a cohort.
- **Cohort programmes** such as schools, employers and community finance programmes, which want a shared leaderboard and completion data. The prototype's Cohort page models this "pilot cohort".

## Learning design

Every course follows the same shape: **3 modules, then 1 interactive lab, then 2 chart exercises on real data.**

| Step | Format | Reward |
| --- | --- | --- |
| Module | A 6 to 8 minute read with a "So what" takeaway and a 3-question quiz. Pass with 2 of 3. | 100 XP to pass, +50 for 3/3 |
| Lab | An interactive model with sliders and presets, plus a challenge goal | 150 XP |
| Chart exercise | A task on real historical prices, checked automatically | 100 XP |
| Daily challenge | One question a day from across the courses, one attempt | 25 XP |

Principles:

1. **Explain, then let them touch it.** Each concept is read about, tested, then manipulated in a lab, then found on a real chart.
2. **Feedback that teaches.** Every quiz answer, right or wrong, shows why. Chart exercises explain what the learner found ("a 56.8% drawdown: $100,000 became about $43,000…").
3. **Real data and honest framing.** Exercises use real Apple and S&P 500 prices and Shiller's long-run data. Every chart says that past patterns do not predict future prices.
4. **No product pushing.** No brokers, tickers to buy or tips. Educational content only.

## The four courses

1. **How markets work** (Foundations): prices as signals, supply and demand, exchanges and the order book.
2. **Money, rates and inflation** (Macro): compounding, real versus nominal returns, central banks and bonds.
3. **Reading companies and markets** (Analysis): the three statements, margins and valuation, what an index measures.
4. **Risk, portfolios and behaviour** (Investing): risk and return, diversification, behavioural biases.

Full detail is in [CURRICULUM.md](CURRICULUM.md).

## Gamification

- **XP and levels:** Observer (0) → Analyst (400) → Associate (1,100) → Strategist (2,000) → Market fluent (3,200).
- **Streaks:** consecutive days with any learning activity.
- **Ten badges:** First step, Clean sheet, Equilibrium, Compounder, Analyst desk, Diversifier, Daily habit, On a roll, Chart reader, Graduate.
- **Moments of delight:** toasts, a confetti burst on level-ups and badges, an animated progress ring. All motion respects `prefers-reduced-motion`.
- **Cohort leaderboard:** ranked by XP and showing first names and initials only, plus course-completion rates for the cohort.

## Experience map

- **Hub:** a progress ring with XP and level, a "Continue" button to the next unfinished item, course strips with progress bars, a ticker tape of key concepts, the daily challenge and the badge wall.
- **Course page:** a header with the course's outcome ("You will be able to…"), a step list (modules → lab → chart exercises), and the active step's panel.
- **Cohort:** leaderboard and course-completion bars.

## Visual language

A steel-and-black **trading control room**: near-black slabs (`#0b0d0f`), steel panels (`#d5dbe0`), one signal red (`#e8251a`). Inter Tight for headings, Inter for text. Light and dark themes via `light-dark()`. Candles are ink for up days and red for down days. Line icons per course: crossing curves for supply and demand, a compounding curve, rising bars, a distribution curve.

## Technical shape (prototype)

- One static `index.html` with no framework and no build step, plus `market-data.js`.
- Hand-written SVG charting: a line and lab plotter, and a candlestick chart with volume, moving averages, log scale, secondary axis, hover crosshair and click-to-pick.
- Hash routing (`#hub`, `#markets`, `#money`, `#reading`, `#risk`, `#cohort`).
- State in `localStorage`. Accessible: focus rings, ARIA roles on charts, live-region toasts, 44px touch targets, responsive tables.

## What is sample or illustrative

- The Cohort page's names, XP and completion rates are sample data.
- The labs are teaching models: the portfolio simulator assumes stocks at 8% ± 16% and bonds at 4% ± 6%, and Northwind Coffee Co. is fictional.
