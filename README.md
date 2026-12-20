# Did a gold allocation improve a $500,000 portfolio?
**Maria Camila Fernández Giraldo · Historical simulation in R · 2022–2025**

The portfolio returned **37.18% cumulatively** versus **29.94%** for a 60/40 benchmark. The most revealing result was how the advantage changed over time. Holding fewer stocks and bonds helped in 2022, while gold drove the widening gap in 2025.

![Year-end account values for three allocations and interpretation](figures/Portfolio.png)

## Investment question

A hypothetical investor wants to keep 10% liquid at each annual reset. How did a portfolio with that reserve and a 10% gold allocation perform relative to a fully invested benchmark? To isolate gold's role, the third scenario holds the equity and bond weights constant and moves the gold allocation into cash.

| Strategy | US equities | US bonds | Gold | Cash | Ending USD |
|---|---:|---:|---:|---:|---:|
| Proposed | 50% | 30% | 10% | 10% | 685,887 |
| Benchmark | 60% | 40% | 0% | 0% | 649,711 |
| Gold replaced with cash | 50% | 30% | 0% | 20% | 626,575 |

## Where the difference came from

| Year | Proposed | Benchmark | Difference (percentage points) |
|---|---:|---:|---:|
| 2022 | −13.05% | −16.10% | +3.05 |
| 2023 | 16.18% | 18.02% | −1.84 |
| 2024 | 15.55% | 15.56% | −0.01 |
| 2025 | 17.52% | 13.56% | +3.96 |

In 2022 gold itself lost 0.7%. Lower equity and bond weights accounted for +1.81 and +1.31 points of relative performance, while gold subtracted 0.07 points. In 2025 gold added 6.46 points, offsetting 2.50 points lost to lower stock and bond exposure. These are annual contributions. Adding them across years would ignore compounding.

## Data and calculation

[Input CSV](data/returns.csv) uses calendar-year USD total returns from BlackRock iShares, rounded to one decimal place as displayed in the calendar-year tables. Sources are [IVV · S&P 500](https://www.ishares.com/uk/professionals/en/products/239726/), [AGG · US Aggregate Bond](https://www.ishares.com/uk/professionals/en/products/239458/agg) and [IAU · Gold Trust](https://www.ishares.com/ch/professionals/en/products/239561/ishares-gold-trust-iau). Cash earns 0% by assumption.

Reset weights at the start of each year. Multiply each weight by its annual return and sum. Multiply opening wealth by one plus that portfolio return. For example, 2022 ends at 500,000 × (1 − 0.1305) = 434,750 USD. No withdrawals or contributions occur.

Four annual observations cannot measure intrayear drawdowns or establish a durable advantage. The weights were chosen retrospectively. Interest on cash would improve the cash-heavy scenario. Taxes and trading costs are excluded. These are illustrative results, not client returns.

## Reproduce

From the repository root, run `Rscript analysis.R` with base R. The script checks inputs, weights and annual attribution. It writes [returns](results/annual_pct.csv), [balances](results/wealth_usd.csv) and [contributions](results/active_pp.csv). The original run used R through webR. To rebuild the figure, run `python plot.py` with Python 3 and Matplotlib 3.8+. Its annotations describe the original sample and must be updated if inputs change.

AI assisted with code, calculations and editing. The data snapshot and scripts are included for review.
