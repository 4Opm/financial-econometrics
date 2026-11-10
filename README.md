# 📈 Financial Econometrics – University Projects

Quantitative finance projects from my **Computer Science & Econometrics** studies at the Warsaw University of Life Sciences (SGGW).
Each project uses real data from the Warsaw Stock Exchange (GPW), estimates econometric models and tests hypotheses statistically.

| # | Project | Methods | Key result |
|---|---|---|---|
| 01 | [**Event study: "Bezpieczny Kredyt 2%" and housing developers**](01-event-study-safe-loan-2pct/) | Market model (OLS), abnormal returns, CAR, significance tests | Dom Development showed significant abnormal returns on the day the bill was adopted (+5.2%), but CAR was not significant at 5% |
| 02 | [**Arbitrage Pricing Theory (APT)**](02-apt-arbitrage/) | Single-index model (OLS), APT line, replicating portfolio | Creotech lies 1.73 pp/week above the APT line → long/short arbitrage strategy |

## What each folder contains

```
├── README.md            ← summary: question, data, method, results
├── paper.pdf            ← full paper (in Polish)
├── calculations.xlsx    ← all calculations in Excel (returns, regression, tests)
├── data/prices.csv      ← price data used in the analysis (source: stooq.pl)
└── img/                 ← charts
```

## Tools
- **Excel** – data preparation, OLS regression (Data Analysis ToolPak), statistical tests
- **Python** (pandas, matplotlib) – charts in this repository ([`make_charts.py`](make_charts.py))

## Authors
- **Jan Woźnica** · [LinkedIn](https://www.linkedin.com/in/jan-wo%C5%BAnica-61b312238/)
- **Miłosz Świadkowski**

Course: *Investment Strategies* (Strategie Inwestycyjne), SGGW, 2026.
