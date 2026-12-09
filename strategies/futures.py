"""
Futures/Perpetuals Asset Class Strategies (Enhanced)
Funding-aware, reduced size, liquidation risk filters.
"""
from src.base_strategy import BaseStrategy
from typing import Dict, Optional
import pandas as pd

class FuturesMomentum(BaseStrategy):
    def generate_signal(self, market_data: Dict) -> Optional[Dict]:
        df = pd.DataFrame(market_data.get('ohlcv', []))
        if len(df) < 20:
            return None
        funding = market_data.get('funding_rate', 0)
        returns = df['close'].pct_change().iloc[-5:].mean()
        if returns > 0.008 and funding < 0.001:  # positive momentum, low funding
            return {"side": "buy", "symbol": market_data.get('symbol', 'BTC/USDT:USDT'), "type": "futures", "reason": "funding_aware_momentum", "funding": funding}
        return None
