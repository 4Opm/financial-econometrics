# Arbitrage Pricing Theory (APT): Finding a Mispriced Stock

**Question:** Using a single-factor APT model, is any of three Polish tech stocks mispriced relative to the other two, and what arbitrage strategy follows from it?

📄 [Full paper (PDF, in Polish)](paper.pdf) · 📊 [Excel calculations](calculations.xlsx) · 📁 [Data](data/prices.csv)

## Data
- **Stocks:** Creotech Instruments, Scanway, XTPL (Warsaw Stock Exchange)
- **Market factor:** WIG20
- **Frequency:** weekly closing prices, 05.01.2025 – 31.05.2026, i.e. 73 weekly returns (source: [stooq.pl](https://stooq.pl))

## Method
1. **Weekly returns:** `r_t = (c_t − c_{t−1}) / c_{t−1}`
2. **Single-index model** for each stock (OLS): `r_t = α + β · r_WIG20,t + ε_t`
3. **APT line** through two stocks (XTPL and Scanway): solve `r̄ = r_f + β · λ` for the risk-free rate `r_f` and risk premium `λ`
4. Compare the third stock (Creotech) with its APT-implied return
5. Build a **replicating portfolio** of XTPL + Scanway with the same β as Creotech and compute the arbitrage profit

## Results

![APT line](img/apt_line.png)

| Stock | Mean weekly return | α | β |
|---|---|---|---|
| Creotech | 3.13% | 2.53% | 0.839 |
| Scanway | 3.28% | 2.39% | 1.243 |
| XTPL | −0.94% | −1.19% | 0.336 |

- **APT line:** `E(r) = −2.51% + 4.66% · β`
- **Creotech** should return 1.40% per week given its β, but actually returned **3.13%**, so it lies **above the line → undervalued**.
- **Replicating portfolio:** 44.55% XTPL + 55.45% Scanway (β = 0.839, same as Creotech)
- **Strategy:** long Creotech, short the replicating portfolio. Systematic risk cancels out, and with 100,000 PLN of capital the model profit is **1,729.58 PLN (1.73%) per week**.

**Limitations:** this is arbitrage *in the model*, based on historical averages. In practice it would face transaction costs, short-selling constraints, liquidity risk, and past returns may not reflect future expectations.

---
Authors: Jan Woźnica, Miłosz Świadkowski · SGGW, *Investment Strategies*, 2026
