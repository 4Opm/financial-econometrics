# What Drives Remote Work in the EU? – Multiple Regression Model

**Question:** Why does the share of employees working remotely range from 3.6% in Romania to 48.5% in the Netherlands? Which factors explain these differences across the 27 EU member states?

📄 [Full paper (PDF, in Polish)](paper.pdf) · 📊 [Excel calculations](calculations.xlsx) · 📁 [Data](data/eu_2025.csv)

## Data
- **Cross-section:** 27 EU member states, year 2025 (source: [Eurostat](https://ec.europa.eu/eurostat/data/database))
- **Dependent variable (Y):** share of employees working remotely [%]
- **7 candidate regressors:** firms using e-commerce, people using electronic ID (eID), household internet access, STEM graduates per 1,000 inhabitants, people with basic digital skills, subjective poverty rate, population aged 65+

## Method
1. **Variable selection:** removed quasi-constant variables (coefficient of variation ≤ 10% → internet access dropped), then **backward stepwise regression** (α = 0.05)
2. **OLS estimation** of the final model
3. **Outlier analysis:** leverage (h) and DFFITS
4. **Multicollinearity:** variance inflation factors (VIF)
5. **Significance:** t-tests and F-test
6. **OLS assumptions:** runs test (randomness), Shapiro-Wilk (normality), Durbin-Watson (autocorrelation), Goldfeld-Quandt (homoscedasticity)

## Results

**Ŷ = −10.39 + 0.144·eID + 0.508·DigitalSkills − 0.328·SubjectivePoverty**

| Variable | Coefficient | p-value | Interpretation (ceteris paribus) |
|---|---|---|---|
| Digital skills (X5) | +0.508 | 0.003 | +1 pp of people with basic digital skills → +0.51 pp remote work |
| eID usage (X2) | +0.144 | 0.036 | +1 pp of people using eID → +0.14 pp remote work |
| Subjective poverty (X6) | −0.328 | 0.024 | +1 pp of subjective poverty → −0.33 pp remote work |

- **R² = 0.747** – the model explains ~75% of the variation in remote work across the EU; F = 22.59 (p < 0.001)
- **All OLS assumptions hold:** random residuals, normal distribution (p = 0.135), no autocorrelation (DW = 1.66), homoscedasticity (F = 1.54 < 3.18), no multicollinearity (all VIF < 2.1)
- **Greece** is a leverage and influential observation (very high subjective poverty) – kept in the sample as a genuine data point

![Actual vs fitted](img/actual_vs_fitted.png)

![Leverage](img/leverage.png)

**Key takeaway:** in 2025, differences in remote work across the EU are no longer about internet access (which is near-universal) but about **digital skills, digitalised public services and living standards**.

**Limitations:** small sample (n = 27), a single year, and correlation rather than proven causality.

---
Authors: Kacper Wilkowicz, Jan Woźnica · SGGW, *Econometrics*, 2026
