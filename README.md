# Fundamentals vs technicals: 12 US equity strategies, 2000–2026

How did fundamental stock picks, technical stock picks and classic trading rules on the S&P 500 perform from January 2000 to September 2026, and do the results hold up when the sample is split in half?

![Results](charts/strategies_2000_2026_wide.png)

## Main findings (after trading costs)

1. **Over the full period, the fundamental picks finished on top by return:** value $1 → $18.5, earnings yield $17.9, against $8.1 for the S&P 500. None of the full-period return gaps is statistically significant (all |t| < 2).
2. **Split the sample and most winners change.** In 2000–2012 the S&P 500 earned 1.5% a year; earnings yield, low investment and value beat it significantly (t = 2.1–2.9) and the trend rules avoided both crashes. In 2013–2026 the S&P 500 earned 14.8% a year, nothing beat it significantly, and the trend rules lagged it.
3. **Risk is where the full-period differences are clearest.** The 12-month trend and golden cross rules had a worst fall of about 19–20%, against 51% for the S&P 500, and the best Sharpe ratios over the full period. But their advantage came almost entirely from 2000–2012.
4. **What held in both halves:** MACD was the weakest trading rule, short-term reversal was the weakest stock pick, and low volatility always had a smaller worst fall than the market.

## Strategies

| Type | Strategy | Rule |
|---|---|---|
| Fundamental | Value (book-to-market) | Top 20% by book-to-market, rebalanced each June |
| Fundamental | Earnings yield | Top 20% by earnings / price, rebalanced each June |
| Fundamental | Profitability | Top 20% by operating profitability, rebalanced each June |
| Fundamental | Low investment | Bottom 20% by asset growth, rebalanced each June |
| Technical pick | Momentum (12-month) | Top 20% by return from month −12 to −2, monthly |
| Technical pick | Low volatility | Bottom 20% by variance of daily returns over the last 60 days, monthly |
| Technical pick | Short-term reversal | Bottom 20% by last month's return, monthly |
| Trading rule | 200-day moving average | Hold SPY when its price is above the 200-day average (184 switches) |
| Trading rule | Golden cross (50/200) | Hold SPY when the 50-day average is above the 200-day (26 switches) |
| Trading rule | MACD (12/26/9) | Hold SPY when the MACD line is above its signal line (564 switches) |
| Trading rule | 12-month trend | Hold SPY when its 12-month return beats T-bills, checked monthly (17 switches) |
| Benchmark | S&P 500 (buy & hold) | SPY, always invested |

## Method

- **Stock picks:** monthly value-weighted returns of the Fama-French sorted portfolios (Kenneth French data library). Universe: NYSE, AMEX and NASDAQ common stocks with NYSE breakpoints; delisting returns included, so there is no survivorship bias. Momentum and reversal combine the two extreme deciles (equal mix ≈ 20%).
- **Trading rules:** daily SPY total-return prices (Yahoo Finance). The signal is read at one day's close and applied from the next day. When a rule is off, the money earns the one-month T-bill rate (Fama-French daily risk-free rate).
- **Costs (base case):** trading rules 5 bp per switch in or out; stock picks 20 bp per unit of one-way turnover with assumed turnover of 40% a year (fundamentals), 150% (momentum), 100% (low volatility) and 1,000% (reversal); S&P 500 after a 0.09% fund fee. `results/robustness.csv` also has gross results and a high-cost case (10 bp / 40 bp).
- **Statistics:** return p.a. is compound; Sharpe ratio uses returns above T-bills; worst fall is the maximum drawdown on month-end values; t-statistic tests the mean monthly return gap to the S&P 500.

## Results, full period (Jan 2000 – Sep 2026, after costs)

| # | Strategy | Type | $1 grew to | Return p.a. | Worst fall | Sharpe | t vs S&P 500 |
|---|---|---|---|---|---|---|---|
| 1 | 12-month trend | Trading rule | $10.05 | 9.0% | -19.5% | 0.66 | +0.13 |
| 2 | Golden cross (50/200) | Trading rule | $9.09 | 8.6% | -19.5% | 0.66 | -0.08 |
| 3 | Low volatility | Technical pick | $11.20 | 9.5% | -36.7% | 0.65 | +0.50 |
| 4 | Earnings yield | Fundamental | $17.86 | 11.4% | -51.5% | 0.58 | +1.88 |
| 5 | Profitability | Fundamental | $11.72 | 9.6% | -42.6% | 0.57 | +1.66 |
| 6 | Low investment | Fundamental | $14.66 | 10.6% | -53.6% | 0.56 | +1.80 |
| 7 | Value (book-to-market) | Fundamental | $18.51 | 11.5% | -58.3% | 0.53 | +1.82 |
| 8 | Momentum (12-month) | Technical pick | $10.87 | 9.3% | -51.0% | 0.48 | +0.81 |
| 9 | 200-day moving average | Trading rule | $5.84 | 6.8% | -18.9% | 0.48 | -0.81 |
| 10 | S&P 500 (buy & hold) | Benchmark | $8.11 | 8.1% | -50.8% | 0.47 | – |
| 11 | MACD (12/26/9) | Trading rule | $2.96 | 4.1% | -21.1% | 0.26 | -1.98 |
| 12 | Short-term reversal | Technical pick | $3.66 | 5.0% | -75.6% | 0.24 | -0.31 |

## Results, 2000–2012

| # | Strategy | Type | $1 grew to | Return p.a. | Worst fall | Sharpe | t vs S&P 500 |
|---|---|---|---|---|---|---|---|
| 1 | Earnings yield | Fundamental | $2.96 | 8.7% | -51.5% | 0.43 | +2.84 |
| 2 | Value (book-to-market) | Fundamental | $2.43 | 7.1% | -58.3% | 0.33 | +2.13 |
| 3 | Low investment | Fundamental | $2.43 | 7.1% | -53.6% | 0.35 | +2.94 |
| 4 | 12-month trend | Trading rule | $2.39 | 6.9% | -16.2% | 0.52 | +1.28 |
| 5 | Golden cross (50/200) | Trading rule | $2.27 | 6.5% | -12.7% | 0.51 | +1.09 |
| 6 | Low volatility | Technical pick | $1.90 | 5.0% | -36.7% | 0.31 | +1.07 |
| 7 | Profitability | Fundamental | $1.60 | 3.7% | -42.6% | 0.18 | +1.51 |
| 8 | Momentum (12-month) | Technical pick | $1.52 | 3.3% | -51.0% | 0.15 | +0.71 |
| 9 | 200-day moving average | Trading rule | $1.26 | 1.8% | -18.9% | 0.03 | -0.10 |
| 10 | S&P 500 (buy & hold) | Benchmark | $1.21 | 1.5% | -50.8% | 0.04 | – |
| 11 | MACD (12/26/9) | Trading rule | $1.14 | 1.0% | -21.1% | -0.05 | -0.35 |
| 12 | Short-term reversal | Technical pick | $0.89 | -0.9% | -75.6% | 0.03 | +0.05 |

## Results, 2013–2026

| # | Strategy | Type | $1 grew to | Return p.a. | Worst fall | Sharpe | t vs S&P 500 |
|---|---|---|---|---|---|---|---|
| 1 | Value (book-to-market) | Fundamental | $7.61 | 15.9% | -41.8% | 0.71 | +0.65 |
| 2 | Profitability | Fundamental | $7.34 | 15.6% | -23.7% | 0.95 | +0.77 |
| 3 | Momentum (12-month) | Technical pick | $7.17 | 15.4% | -28.0% | 0.82 | +0.41 |
| 4 | S&P 500 (buy & hold) | Benchmark | $6.68 | 14.8% | -24.0% | 0.92 | – |
| 5 | Low investment | Fundamental | $6.04 | 14.0% | -20.6% | 0.80 | -0.27 |
| 6 | Earnings yield | Fundamental | $6.03 | 14.0% | -39.0% | 0.71 | -0.01 |
| 7 | Low volatility | Technical pick | $5.90 | 13.8% | -17.7% | 0.97 | -0.69 |
| 8 | 200-day moving average | Trading rule | $4.63 | 11.8% | -15.3% | 0.91 | -1.37 |
| 9 | 12-month trend | Trading rule | $4.20 | 11.0% | -19.5% | 0.78 | -1.74 |
| 10 | Short-term reversal | Technical pick | $4.11 | 10.8% | -40.3% | 0.48 | -0.51 |
| 11 | Golden cross (50/200) | Trading rule | $4.00 | 10.6% | -19.5% | 0.77 | -1.77 |
| 12 | MACD (12/26/9) | Trading rule | $2.61 | 7.2% | -16.6% | 0.58 | -2.65 |

## Limitations

- The Fama-French portfolios are paper portfolios; real funds tracking them have trailed them after fees and trading costs. Turnover for the stock picks is assumed, not measured.
- Stock picks are always fully invested, while the trading rules sit in T-bills part of the time, so the comparison mixes stock selection with market timing.
- One historical sample. Drawdowns measured on month-end values understate intra-month losses.
- Not investment advice.

## Reproduce

```bash
pip install -r requirements.txt
python src/download_data.py      # Fama-French files and SPY prices into data/raw/
python src/robustness.py         # builds the strategies and writes results/
```

The results in this repo use data downloaded in December 2026 and cover January 2000 to September 2026. The Kenneth French library revises its files and Yahoo Finance adjusts past prices for dividends, so a fresh download adds newer months and can shift past figures slightly (by up to about 0.4 percentage points a year in a re-run check).

`charts/` holds the images and the bar-chart-race video; `web/strategy_race.html` is the interactive version (open in a browser). `web/render/` has the HTML templates and Playwright scripts used to draw them.

## Data sources

- Kenneth R. French Data Library, Tuck School of Business, Dartmouth College.
- SPY daily prices from Yahoo Finance (downloaded by the script, not redistributed here).
