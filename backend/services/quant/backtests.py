import pandas as pd
import vectorbt as vbt


def run_signal_backtest(
    price: pd.Series,
    entries: pd.Series,
    exits: pd.Series,
    init_cash: float = 100_000.0,
):
    return vbt.Portfolio.from_signals(
        close=price,
        entries=entries,
        exits=exits,
        init_cash=init_cash,
    )


def summarize_portfolio(portfolio) -> dict:
    stats = portfolio.stats()
    return {
        "total_return": stats.get("Total Return [%]"),
        "max_drawdown": stats.get("Max Drawdown [%]"),
        "sharpe_ratio": stats.get("Sharpe Ratio"),
    }

