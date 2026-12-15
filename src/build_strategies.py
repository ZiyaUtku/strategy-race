"""Build monthly returns for the 12 strategies (gross of costs), January 2000 to the latest common month."""
import pandas as pd, numpy as np, json, sys
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
RAW = 'data/raw/'
def french(fn, cols_wanted):
    lines = open(RAW + fn, encoding='latin-1').read().splitlines(); hdr = None; rows = []
    for l in lines:
        p = [x.strip() for x in l.split(',')]
        if hdr is None:
            if len(p) > 3 and p[0] == '' and any(c in p for c in cols_wanted): hdr = p
            continue
        if len(p) == len(hdr) and p[0].isdigit() and len(p[0]) == 6: rows.append(p)
        elif rows: break                                    # first block = value-weighted monthly returns
    d = pd.DataFrame(rows, columns=['ym'] + hdr[1:]); d.index = pd.to_datetime(d.ym, format='%Y%m') + pd.offsets.MonthEnd(0)
    return d[cols_wanted].astype(float) / 100
M = {}
M['Value (book-to-market)'] = french('Portfolios_Formed_on_BE-ME.csv', ['Hi 20'])['Hi 20']
M['Profitability'] = french('Portfolios_Formed_on_OP.csv', ['Hi 20'])['Hi 20']
M['Low investment'] = french('Portfolios_Formed_on_INV.csv', ['Lo 20'])['Lo 20']
M['Earnings yield'] = french('Portfolios_Formed_on_E-P.csv', ['Hi 20'])['Hi 20']
m = french('10_Portfolios_Prior_12_2.csv', ['PRIOR 9', 'Hi PRIOR']); M['Momentum (12-month)'] = m.mean(axis=1)
r = french('10_Portfolios_Prior_1_0.csv', ['Lo PRIOR', 'PRIOR 2']); M['Short-term reversal'] = r.mean(axis=1)
M['Low volatility'] = french('Portfolios_Formed_on_VAR.csv', ['Lo 20'])['Lo 20']
M = pd.DataFrame(M)
# daily risk-free
rf = []
for l in open(RAW + 'F-F_Research_Data_Factors_daily.csv', encoding='latin-1').read().splitlines():
    p = [x.strip() for x in l.split(',')]
    if len(p) == 5 and p[0].isdigit() and len(p[0]) == 8: rf.append((pd.Timestamp(p[0]), float(p[4]) / 100))
rf = pd.Series(dict(rf))
# SPY total return, daily
d = json.load(open(RAW + 'spy.json'))['chart']['result'][0]
px = pd.Series(d['indicators']['adjclose'][0]['adjclose'], index=pd.to_datetime(d['timestamp'], unit='s').normalize()).dropna()
ret = px.pct_change().fillna(0); rfd = rf.reindex(px.index).ffill().fillna(0)
def rule(inpos):                                            # position decided at close t, earned on day t+1; cash earns T-bill
    pos = inpos.shift(1).fillna(0).astype(float); return pos * ret + (1 - pos) * rfd, pos
ma = lambda n: px.rolling(n).mean()
ema = lambda s, n: s.ewm(span=n, adjust=False).mean()
macd = ema(px, 12) - ema(px, 26)
R = {'S&P 500 (buy & hold)': (ret, pd.Series(1.0, index=px.index)),
     '200-day moving average': rule(px > ma(200)),
     'Golden cross (50/200)': rule(ma(50) > ma(200)),
     'MACD (12/26/9)': rule(macd > ema(macd, 9))}
# 12-month trend: at each month end, hold SPY next month if 12m return beats 12m T-bill
me = px.groupby(px.index.to_period('M')).tail(1)
cum_rf = (1 + rfd).cumprod().reindex(me.index)
sig = ((me / me.shift(12)) > (cum_rf / cum_rf.shift(12))).astype(float)
sig.index = sig.index.to_period('M')
pos_d = pd.Series(px.index.to_period('M'), index=px.index).map(sig.shift(1)).fillna(0)
R['12-month trend'] = (pos_d * ret + (1 - pos_d) * rfd, pos_d)
Dm = pd.DataFrame({k: (1 + v[0]).groupby(px.index.to_period('M')).prod() - 1 for k, v in R.items()}); Dm.index = Dm.index.to_timestamp('M')
tim = pd.Series({k: v[1]['2000':].mean() for k, v in R.items()}); trades = pd.Series({k: v[1]['2000':].diff().abs().sum() for k, v in R.items()})
A = M.join(Dm, how='inner')['2000-01':]
last = A.dropna().index.max(); A = A[:last]
print('period', A.index.min().date(), last.date(), len(A))
W = (1 + A).cumprod(); yrs = len(A) / 12
st = pd.DataFrame({'final': W.iloc[-1], 'cagr': W.iloc[-1] ** (1 / yrs) - 1, 'vol': A.std() * 12 ** .5, 'maxdd': (W / W.cummax() - 1).min()}).sort_values('final', ascending=False)
print(st.round(3)); print('time in market', tim.round(2).to_dict()); print('switches', trades.to_dict())
lead = W.idxmax(axis=1); print(lead[lead != lead.shift()].to_string())
for y in range(2000, last.year + 1):
    x = W.loc[str(y)].iloc[-1].sort_values(ascending=False); print(y, ' > '.join(f'{k[:12]} {v:.2f}' for k, v in x.head(4).items()), '| S&P', round(x['S&P 500 (buy & hold)'], 2))
A.to_csv('results/monthly_returns_gross.csv'); st.to_csv('results/summary_gross.csv')
