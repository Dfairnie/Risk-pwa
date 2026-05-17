import pandas as pd
import numpy as np

def simulate_bitcoin_prices(days=60, initial_price=50000.0, volatility=0.08, drift=0.005, seed=20):
    np.random.seed(seed)
    prices = [initial_price]
    for _ in range(1, days):
        shock = np.random.normal(0, 1)
        price = prices[-1] * np.exp((drift - 0.5 * volatility**2) + volatility * shock)
        prices.append(price)

    return prices

def main():
    days = 60
    initial_price = 50000.0

    prices = simulate_bitcoin_prices(days, initial_price, seed=20)

    df = pd.DataFrame({
        'Day': range(1, days + 1),
        'Price': prices
    })

    df['MA7'] = df['Price'].rolling(window=7).mean()
    df['MA30'] = df['Price'].rolling(window=30).mean()

    usd_balance = 100000.0
    btc_balance = 0.0
    initial_portfolio_value = usd_balance

    print("--- Daily Ledger ---")

    for i in range(1, days):
        day = df.loc[i, 'Day']
        price = df.loc[i, 'Price']
        ma7 = df.loc[i, 'MA7']
        ma30 = df.loc[i, 'MA30']

        prev_ma7 = df.loc[i-1, 'MA7']
        prev_ma30 = df.loc[i-1, 'MA30']

        if pd.isna(ma30) or pd.isna(prev_ma30):
            continue

        if prev_ma7 <= prev_ma30 and ma7 > ma30:
            if usd_balance > 0:
                btc_bought = usd_balance / price
                print(f"Day {day:02d}: BUY  {btc_bought:.4f} BTC at ${price:.2f} (Total USD Spent: ${usd_balance:.2f})")
                btc_balance += btc_bought
                usd_balance = 0.0

        elif prev_ma7 >= prev_ma30 and ma7 < ma30:
            if btc_balance > 0:
                usd_received = btc_balance * price
                print(f"Day {day:02d}: SELL {btc_balance:.4f} BTC at ${price:.2f} (Total USD Received: ${usd_received:.2f})")
                usd_balance += usd_received
                btc_balance = 0.0

    final_price = df['Price'].iloc[-1]
    final_portfolio_value = usd_balance + (btc_balance * final_price)

    print("\n--- Final Portfolio Performance ---")
    print(f"Initial Portfolio Value: ${initial_portfolio_value:.2f}")
    print(f"Final Portfolio Value:   ${final_portfolio_value:.2f}")
    print(f"Total Return:            {((final_portfolio_value - initial_portfolio_value) / initial_portfolio_value) * 100:.2f}%")
    print(f"Final USD Balance:       ${usd_balance:.2f}")
    print(f"Final BTC Balance:       {btc_balance:.4f} BTC (Value: ${btc_balance * final_price:.2f})")

if __name__ == "__main__":
    main()
