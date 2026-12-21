# Ticker Academy

A gamified learning hub that teaches **market literacy**: how markets set prices, how money, inflation and interest rates work, how to read a company, and how to manage risk. Learners read short modules, take quizzes, play interactive labs and practise on **real historical stock charts**, earning XP, levels, streaks and badges along the way.

> Ticker Academy is a working name for this prototype. Educational content only, not financial advice.

## Run it

It is a static site with no build step and no dependencies. Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
```

Then visit http://localhost:8000. Progress is saved in the browser's `localStorage` (key `ticker-academy-v1`).

## Publish

Pushes to `main` deploy to GitHub Pages through `.github/workflows/pages.yml`. In the repository's **Settings → Pages**, set **Source** to **GitHub Actions** once.

## What's inside

| Path | What it is |
| --- | --- |
| `index.html` | The whole prototype: styles, course content, labs, chart engine and game logic |
| `market-data.js` | Real historical prices used by the chart exercises (`window.MD`) |
| `scripts/build-market-data.py` | Rebuilds `market-data.js` from the public source CSVs |
| `docs/CONCEPT.md` | Product concept: audience, learning design, gamification, visual language |
| `docs/CURRICULUM.md` | Every course, module, lab and chart exercise, with goals and rewards |
| `docs/ROADMAP.md` | Phased plan from prototype to pilot to launch |

## Data sources

- Apple daily OHLCV, Feb 2015 to Feb 2017: [plotly/datasets `finance-charts-apple.csv`](https://github.com/plotly/datasets)
- S&P 500 daily closes, 2007 to 2013: [plotly/datasets `stockdata.csv`](https://github.com/plotly/datasets)
- S&P 500 monthly price, inflation-adjusted price and 10-year Treasury yield since 1950: Robert Shiller via [datasets/s-and-p-500](https://github.com/datasets/s-and-p-500)

To rebuild the data file:

```bash
mkdir -p /tmp/src
curl -sSfo /tmp/src/apple.csv https://raw.githubusercontent.com/plotly/datasets/master/finance-charts-apple.csv
curl -sSfo /tmp/src/stock.csv https://raw.githubusercontent.com/plotly/datasets/master/stockdata.csv
curl -sSfo /tmp/src/spm.csv https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv
python3 scripts/build-market-data.py /tmp/src > market-data.js
```

Cohort names and scores on the Cohort page are sample data. Lab figures are illustrative assumptions, not forecasts.
