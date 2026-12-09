"""
Spot Asset Class Strategies (Enhanced v120)
Multi-factor adaptive: mean reversion (z-score + RSI + MACD proxy), momentum with vol filter.
"""
from src.base_strategy import BaseStrategy
from typing import Dict, Optional
import pandas as pd
import numpy as np

class SpotMeanReversion(BaseStrategy):
    def generate_signal(self, market_data: Dict) -> Optional[Dict]:
        df = pd.DataFrame(market_data.get('ohlcv', []))
        if len(df) < 30:
            return None
        close = df['close']
        ma = close.rolling(20).mean()
        std = close.rolling(20).std()
        zscore = (close.iloc[-1] - ma.iloc[-1]) / (std.iloc[-1] + 1e-8)
        # RSI
        delta = close.diff()
        gain = delta.where(delta > 0, 0).rolling(14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
        rs = gain.iloc[-1] / (loss.iloc[-1] + 1e-8)
        rsi = 100 - (100 / (1 + rs))
        # MACD proxy
        ema12 = close.ewm(span=12).mean()
        ema26 = close.ewm(span=26).mean()
        macd = ema12.iloc[-1] - ema26.iloc[-1]
        signal_line = macd  # simplified
        if zscore < -2.0 and rsi < 30 and macd < 0:
            return {"side": "buy", "symbol": market_data.get('symbol', 'BTC/USDT'), "type": "spot", "reason": "mean_reversion_oversold_rsi_macd", "zscore": float(zscore), "rsi": float(rsi)}
        elif zscore > 2.0 and rsi > 70 and macd > 0:
            return {"side": "sell", "symbol": market_data.get('symbol', 'BTC/USDT'), "type": "spot", "reason": "mean_reversion_overbought_rsi_macd", "zscore": float(zscore), "rsi": float(rsi)}
        return None

class SpotMomentum(BaseStrategy):
    def generate_signal(self, market_data: Dict) -> Optional[Dict]:
        df = pd.DataFrame(market_data.get('ohlcv', []))
        if len(df) < 50:
            return None
        returns = df['close'].pct_change().iloc[-10:].mean()
        vol = df['close'].pct_change().iloc[-20:].std()
        # Adaptive threshold
        thresh = 0.005 + vol * 0.5
        if returns > thresh and vol < 0.05:
            return {"side": "buy", "symbol": market_data.get('symbol', 'BTC/USDT'), "type": "spot", "reason": "momentum_breakout_lowvol_adaptive", "returns": float(returns)}
        return None
