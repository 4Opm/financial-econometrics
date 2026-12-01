# 📈 Financial Econometrics – University Projects

Econometrics and quantitative finance projects from my **Computer Science & Econometrics** studies at the Warsaw University of Life Sciences (SGGW).
Each project uses real data (Warsaw Stock Exchange, Eurostat), estimates econometric models and tests hypotheses statistically.

| # | Project | Methods | Key result |
|---|---|---|---|
| 01 | [**Event study: "Bezpieczny Kredyt 2%" and housing developers**](01-event-study-safe-loan-2pct/) | Market model (OLS), abnormal returns, CAR, significance tests | Dom Development showed significant abnormal returns on the day the bill was adopted (+5.2%), but CAR was not significant at 5% |
| 02 | [**Arbitrage Pricing Theory (APT)**](02-apt-arbitrage/) | Single-index model (OLS), APT line, replicating portfolio | Creotech lies 1.73 pp/week above the APT line → long/short arbitrage strategy |
| 03 | [**What drives remote work in the EU?**](03-remote-work-eu-regression/) | Multiple regression (OLS), backward stepwise selection, VIF, leverage/DFFITS, tests of OLS assumptions | Digital skills, eID usage and subjective poverty explain 75% of the variation in remote work across EU-27 |

## What each folder contains

```
├── README.md            ← summary: question, data, method, results
├── paper.pdf            ← full paper (in Polish)
├── calculations.xlsx    ← all calculations (regression, statistical tests)
├── data/                ← data used in the analysis (sources: stooq.pl, Eurostat)
└── img/                 ← charts
```

## Tools
- **Excel** – data preparation, OLS regression (Data Analysis ToolPak), statistical tests
- **gretl** – diagnostic tests (Shapiro-Wilk, Durbin-Watson, leverage)
- **Python** (pandas, matplotlib) – charts in this repository ([`make_charts.py`](make_charts.py))

## Authors
- **Jan Woźnica** · [LinkedIn](https://www.linkedin.com/in/jan-wo%C5%BAnica-61b312238/)
- **Miłosz Świadkowski** – projects 01–02 (*Investment Strategies*, SGGW, 2026)
- **Kacper Wilkowicz** – project 03 (*Econometrics*, SGGW, 2026) · [GitHub](https://github.com/KWilkowicz)
