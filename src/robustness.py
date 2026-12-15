"""Robustness: trading costs and sub-periods for the 12 strategies."""
import io, os, contextlib, pandas as pd, numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_strategies.py')).read())      # gives M, R (daily returns, positions), rfd, A
SW_BP = {'base': 5, 'high': 10}            # cost per switch in/out of SPY (bp of portfolio)
TURN = {'Value (book-to-market)': .4, 'Earnings yield': .4, 'Profitability': .4, 'Low investment': .4,   # assumed one-way turnover per year
        'Momentum (12-month)': 1.5, 'Low volatility': 1.0, 'Short-term reversal': 10.0}
PICK_BP = {'base': 20, 'high': 40}         # cost per unit of turnover for stock picks (bp)
rfm = (1 + rfd).groupby(rfd.index.to_period('M')).prod() - 1; rfm.index = rfm.index.to_timestamp('M')
def net(scn):
    out = {}
    for k in A.columns:
        if k in R and k != 'S&P 500 (buy & hold)':
            r, pos = R[k]; sw = pos.diff().abs().fillna(0)
            d = r - sw * SW_BP[scn] / 1e4
            m = (1 + d).groupby(d.index.to_period('M')).prod() - 1; m.index = m.index.to_timestamp('M'); out[k] = m
        elif k in TURN: out[k] = A[k] - TURN[k] * PICK_BP[scn] / 1e4 / 12
        else: out[k] = A[k] - 0.0009 / 12                          # SPY expense ratio 0.09%
    return pd.DataFrame(out).reindex(A.index)
G = {'gross': A, 'net': net('base'), 'net_high': net('high')}
sw_total = {k: int(R[k][1]['2000':'2026-09'].diff().abs().sum()) for k in R}
def stats(X, per):
    X = X.loc[per]; W = (1 + X).cumprod(); y = len(X) / 12; ex = X.sub(rfm.reindex(X.index), axis=0); b = X['S&P 500 (buy & hold)']
    d = X.sub(b, axis=0)
    return pd.DataFrame({'final': W.iloc[-1], 'cagr': W.iloc[-1] ** (1 / y) - 1, 'vol': X.std() * 12 ** .5, 'maxdd': (W / W.cummax() - 1).min(),
                         'sharpe': ex.mean() / ex.std() * 12 ** .5, 't_vs_spx': d.mean() / d.std() * np.sqrt(len(d))})
PER = {'2000-2026': slice('2000-01', '2026-09'), '2000-2012': slice('2000-01', '2012-12'), '2013-2026': slice('2013-01', '2026-09')}
rows = []
for g, X in G.items():
    for p, s in PER.items():
        S = stats(X, s); S['scenario'] = g; S['period'] = p; rows.append(S.reset_index().rename(columns={'index': 'strategy'}))
T = pd.concat(rows); T['switches'] = T.strategy.map(sw_total); T.to_csv('results/robustness.csv', index=False)
pd.set_option('display.width', 220)
for g in ['gross', 'net', 'net_high']:
    print('\n=====', g); x = T[(T.scenario == g) & (T.period == '2000-2026')].sort_values('sharpe', ascending=False)
    print(x[['strategy', 'final', 'cagr', 'maxdd', 'sharpe', 't_vs_spx']].round(3).to_string(index=False))
print('\nRULES by period (net base):')
x = T[(T.scenario == 'net') & T.strategy.isin(['12-month trend', 'Golden cross (50/200)', '200-day moving average', 'MACD (12/26/9)', 'S&P 500 (buy & hold)'])]
print(x.pivot_table(index='strategy', columns='period', values=['cagr', 'sharpe', 'maxdd']).round(3).to_string())
print('\nswitches by period'); 
for p, s in PER.items(): print(p, {k[:12]: int(R[k][1][s.start:s.stop].diff().abs().sum()) for k in R})
print('\nRANK by sharpe per period (net):')
for p in PER: print(p, list(T[(T.scenario == 'net') & (T.period == p)].sort_values('sharpe', ascending=False).strategy.str[:14]))
print('\nRANK by final per period (net):')
for p in PER: print(p, list(T[(T.scenario == 'net') & (T.period == p)].sort_values('final', ascending=False).strategy.str[:14]))
for g in G: G[g].to_csv(f'results/monthly_returns_{g}.csv')
