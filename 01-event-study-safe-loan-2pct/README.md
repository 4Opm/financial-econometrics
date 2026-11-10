# Event Study: Impact of the "Bezpieczny Kredyt 2%" Bill on Housing Developers

**Question:** Did the adoption of the government bill introducing the *Bezpieczny Kredyt 2%* mortgage subsidy (14 March 2023) cause abnormal returns for Polish housing developers listed on the Warsaw Stock Exchange?

📄 [Full paper (PDF, in Polish)](paper.pdf) · 📊 [Excel calculations](calculations.xlsx) · 📁 [Data](data/prices.csv)

## Data
- **Stocks:** Dom Development S.A. (DOM), Atal S.A. (ATAL)
- **Market index:** WIG20
- **Frequency:** daily closing prices, 15.09.2022 – 31.03.2023 (source: [stooq.pl](https://stooq.pl))

## Method
1. **Market model** estimated with OLS on the estimation window (113–118 sessions before the event):
   `r_t = α + β · r_WIG20,t + ε_t`
2. **Abnormal returns:** `AR_t = r_t − (α̂ + β̂ · r_WIG20,t)`
3. **Significance test** of each AR: `U = AR_t / σ_ε`, rejecting H₀ when |U| ≥ 1.96 (α = 0.05)
4. **Cumulative abnormal return** `CAR = Σ AR_t`, tested with `U = CAR / √(L₂ · σ²_ε)`
5. Two event windows: **±5 sessions** (07.03–21.03.2023) and **±10 sessions** (28.02–28.03.2023)

## Results

![Cumulative abnormal returns](img/car.png)

![Daily abnormal returns](img/abnormal_returns.png)

| | Dom Development (±5) | Dom Development (±10) | Atal (±5) | Atal (±10) |
|---|---|---|---|---|
| β | 0.448 | 0.435 | 0.406 | 0.393 |
| CAR | 3.06% | 16.73% | 7.06% | 11.46% |
| \|U(CAR)\| | 0.48 | 1.88 | 1.11 | 1.31 |
| Significant at 5%? | No | No (close) | No | No |

**Key findings**
- **Dom Development** had a significant abnormal return of **+5.2% on the event day** (14.03.2023), and further significant days on 17.03, 20.03 and 27.03.
- **Atal** showed only one significant day (27.03.2023, +4.9%), and only in the wider window.
- **CAR was not significant** for either company or window, so we cannot reject H₀ of no cumulative effect. For Dom Development in the wider window (|U| = 1.88) the result is close to the critical value.
- Both stocks have β ≈ 0.4, i.e. they are defensive relative to WIG20.

**Limitations:** relatively short estimation window (118 sessions), a turbulent macro environment in 2022–2023 (high inflation, interest rate changes), and the fact that the program was partly anticipated by the market before the event day.

---
Authors: Jan Woźnica, Miłosz Świadkowski · SGGW, *Investment Strategies*, 2026
