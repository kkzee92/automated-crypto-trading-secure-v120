"""
Main entrypoint for the automated crypto trading information system v120.
Supports paper mode by default.
"""
import argparse
import logging
from strategies.spot import SpotMeanReversion
from security.vault import AuditLogger, SecureVault

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", default="paper", choices=["paper", "live"])
    parser.add_argument("--strategy", default="spot_mean_reversion")
    args = parser.parse_args()

    if args.mode == "live":
        logger.warning("Live mode requires full security review and real keys via vault. Aborting for safety.")
        return

    audit = AuditLogger()
    vault = SecureVault()
    audit.log_event("system_start", {"mode": args.mode, "strategy": args.strategy})

    # Demo market data
    demo_data = {
        "symbol": "BTC/USDT",
        "ohlcv": [{"close": 60000 + i*10} for i in range(40)]  # simplified trending
    }

    class DummyRM:
        def check_position_size(self, s): return True
        def check_drawdown(self): return True

    if args.strategy == "spot_mean_reversion":
        strat = SpotMeanReversion({}, risk_manager=DummyRM())
        signal = strat.execute(demo_data)
        if signal:
            logger.info(f"Paper signal: {signal}")
            audit.log_event("paper_signal", signal)
        else:
            logger.info("No signal generated")

    logger.info("System cycle complete (paper mode)")

if __name__ == "__main__":
    main()
