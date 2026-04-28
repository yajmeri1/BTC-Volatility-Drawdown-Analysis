# Import All Packages
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf
import pandas as pd

# Download Data
btc = yf.download (
    "BTC-USD",
    start= "2025-01-01",
    end= "2025-12-31",
    interval= "1h"

)

btc.columns = btc.columns.get_level_values(0)
btc.index = btc.index.tz_localize(None)

# Calculate Returns
btc['returns'] = btc['Close'].pct_change()
btc.dropna(inplace=True)

# Rolling Volatility Week and Month

window_7d = 24 * 7
window_30d = 24 * 30

btc['vol_7d'] = btc['returns'].rolling(window_7d).std()
btc['vol_30d'] = btc['returns'].rolling(window_30d).std()

# Graph Volatility of Week vs Month Compared with BTC Price Over Time
fig, ax1 = plt.subplots(figsize=(15,6))


# BTC Price
ax1.plot(btc.index,btc['Close'],label='BTC Price',color='red')
ax1.set_xlabel =('Date')
ax1.set_ylabel = ('Price/Volatility')
ax1.tick_params(axis='y',color='red')
ax1.grid('True',linestyle = '--', alpha =0.5)


# Volatility on Graph
ax2 = ax1.twinx()
ax2.plot(btc.index,btc['vol_7d'],label='Volatility Over 7 Days',color='green')
ax2.plot(btc.index,btc['vol_30d'],label='Voaltility Over 30 Days',color='blue')
ax2.set_ylabel('Volatility of Returns(Standard Deviation)',color='green')
ax2.tick_params(axis='y',color='green')

# Title and Legend
fig.suptitle('Bitcoin Price and Rolling Volatility')
ax1.legend('Upper left')
ax2.legend('Upper right')


fig.tight_layout()
plt.show()

# Drawdown

btc['cum_max'] = btc['Close'].cummax()
btc['Drawdown'] = (btc['Close'] - btc['cum_max']) / btc['cum_max']


# Find Max Drawdown and Print as %
max_drawdown = btc['Drawdown'].min()
print (f"Maximum Drawdown: {max_drawdown:.2%}")


# ATR
btc['prev_close'] = btc['Close'].shift(1)

tr1= btc['High'] - btc['Low']
tr2 = btc['High'] - btc['prev_close']
tr3 = btc['Low'] - btc['prev_close'] 

btc['true_range'] = pd.concat([tr1,tr2,tr3], axis=1).max(axis=1)
btc['ATR_14']= btc['true_range'].rolling(14 * 24).mean()

# Price vs ATR Plot
plt.figure(figsize=(12,6))

plt.plot(btc.index,btc['Close'],label='BTC Price')

# Create Second Axis
plt.twinx()

# Plot ATR
plt.plot(btc.index,btc['ATR_14'], linestyle='--',label= 'ATR (14)')
plt.title("Price vs ATR")
plt.xlabel("Date")
plt.ylabel("Price / ATR")
plt.legend()
plt.show()

# Liquidation
def find_liquidations(drawdown_series, leverage):
    threshold = -1 / leverage
    liquidations = drawdown_series[drawdown_series <= threshold]
    return liquidations

leverages = [2, 5, 10, 20]
liq_results = {}

for lev in leverages:
    liq_points = find_liquidations(btc['Drawdown'], lev)  # ONLY column name here
    first_date = liq_points.index[0] if not liq_points.empty else "None"  # Use index for datetime
    total_count = len(liq_points)
    liq_results[lev] = {"first_date": first_date, "total_count": total_count}

print("=== Liquidation Summary ===")
for lev, summary in liq_results.items():
    print(f"{lev}x leverage: first liquidation = {summary['first_date']}, total = {summary['total_count']}")

plt.figure(figsize=(12,6))

plt.plot(btc.index,btc['Drawdown'],label='Drawdown')

plt.axhline(-1/5, linestyle ='--', label = '5x liquidation')
plt.axhline( -1/10, linestyle ='--', label ='10x liquidation')
plt.axhline(-1/20,linestyle ='--', label='20x ;liquidation')

plt.legend()
plt.title('BTC Drawdown with Liquidation Levels')
plt.show()

# Export to Excel
btc.to_excel(r"C:\Users\yasir\OneDrive\Desktop\Bitcoin Project\Excel\btc_risk_output.xlsx")


