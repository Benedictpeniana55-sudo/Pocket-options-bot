
import pandas as pd


def generate_signal(candles):
    """
    EMA 9/21 + RSI 14 signal strategy.
    Uses completed candle data only.
    """

    if len(candles) < 50:
        return "WAIT"

    df = candles.copy()

    df["EMA9"] = df["close"].ewm(
        span=9, adjust=False
    ).mean()

    df["EMA21"] = df["close"].ewm(
        span=21, adjust=False
    ).mean()

    delta = df["close"].diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(
        alpha=1/14, adjust=False
    ).mean()

    avg_loss = loss.ewm(
        alpha=1/14, adjust=False
    ).mean()

    rs = avg_gain / avg_loss.replace(0, float("nan"))
    df["RSI"] = 100 - (100 / (1 + rs))

    previous = df.iloc[-2]
    current = df.iloc[-1]

    if pd.isna(current["RSI"]):
        return "WAIT"

    # CALL condition
    if (
        previous["EMA9"] <= previous["EMA21"]
        and current["EMA9"] > current["EMA21"]
        and 50 < current["RSI"] < 70
    ):
        return "CALL"

    # PUT condition
    if (
        previous["EMA9"] >= previous["EMA21"]
        and current["EMA9"] < current["EMA21"]
        and 30 < current["RSI"] < 50
    ):
        return "PUT"

    return "WAIT"
