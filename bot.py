
import pandas as pd
from strategy import generate_signal

def run_bot():
    try:
        candles = pd.read_csv("candles.csv")

        signal = generate_signal(candles)

        print("POCKET OPTION SIGNAL BOT")
        print("------------------------")
        print("Strategy: EMA 9/21 + RSI 14")
        print("Expiry target: 5 minutes")
        print("Signal:", signal)

    except FileNotFoundError:
        print("Waiting for market data: candles.csv not found.")

    except Exception as error:
        print("Bot error:", error)


if __name__ == "__main__":
    run_bot()
