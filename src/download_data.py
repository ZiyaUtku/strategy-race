"""Download the public inputs: Fama-French portfolio files and SPY daily prices (Yahoo Finance chart endpoint)."""
import io, os, zipfile, time, requests
RAW = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
FRENCH = 'https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/{}_CSV.zip'
FILES = ['Portfolios_Formed_on_BE-ME', 'Portfolios_Formed_on_OP', 'Portfolios_Formed_on_INV', 'Portfolios_Formed_on_E-P',
         '10_Portfolios_Prior_12_2', '10_Portfolios_Prior_1_0', 'Portfolios_Formed_on_VAR', 'F-F_Research_Data_Factors_daily']
os.makedirs(RAW, exist_ok=True)
for f in FILES:
    r = requests.get(FRENCH.format(f), timeout=60); r.raise_for_status()
    zipfile.ZipFile(io.BytesIO(r.content)).extractall(RAW); print('ok', f)
url = 'https://query1.finance.yahoo.com/v8/finance/chart/SPY'
r = requests.get(url, params={'period1': 915148800, 'period2': int(time.time()), 'interval': '1d', 'events': 'div,split'},
                 headers={'User-Agent': 'Mozilla/5.0'}, timeout=60); r.raise_for_status()
open(os.path.join(RAW, 'spy.json'), 'w').write(r.text); print('ok SPY')
