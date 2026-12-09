"""
DeFi Asset Class Strategies (Enhanced)
Yield and IL filters, oracle risk awareness.
"""
from src.base_strategy import BaseStrategy
from typing import Dict, Optional

class DeFiYield(BaseStrategy):
    def generate_signal(self, market_data: Dict) -> Optional[Dict]:
        apy = market_data.get('apy', 0)
        il_risk = market_data.get('impermanent_loss_est', 0)
        if apy > 0.05 and il_risk < 0.02:
            return {"side": "enter", "symbol": market_data.get('pool', 'ETH-USDC'), "type": "defi", "reason": "high_yield_low_il", "apy": apy}
        return None
