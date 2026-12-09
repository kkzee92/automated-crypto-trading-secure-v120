# Automated Cryptocurrency Trading Information System v120

Secure, modular, paper-only automated crypto trading information and strategy system with emphasis on cyber and data security architecture and adaptive strategies per asset class.

**Version**: v120 (enhanced multi-factor adaptive strategies, advanced anomaly detection, strengthened zero-trust security). Research and educational use only. No live order execution by default. Builds on prior versions and AI agent harness patterns from zeekiankok92.

## Features

- Multi-asset class trading strategies (Spot, Futures/Perpetuals, DeFi/Yield, Mid-Alt, High-Vol) with multi-factor adaptive signals (RSI, MACD proxies, Bollinger %B, ADX-style, volume-weighted, regime-aware, multi-horizon)
- Refined indicators and adaptive thresholds based on volatility and regime
- Advanced risk management, position sizing, volatility targeting, regime awareness, multi-stat anomaly vetoes
- Strengthened zero-trust cyber/data security: encrypted vault, HMAC-signed immutable audit logs, anomaly detection (price, volume, entropy), least privilege, circuit breakers, rate limiting, secret redaction
- Data security: AES-256-GCM at rest (Fernet), TLS in transit, input validation
- Extensible strategy framework with mandatory pre-trade risk/security gates
- Paper trading / simulation mode by default; live mode requires explicit security review
- Synthetic data for safe testing and CI

## Architecture Overview

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for full cyber and data security design, threat model, and asset-class considerations.

## Quick Start

```bash
pip install -r requirements.txt
PYTHONPATH=src python -m crypto_trading demo
```

**Warning**: Educational and research purposes only. Never use real API keys without proper security review and vault setup. Trading involves substantial risk of loss. This system does not place real orders.

## Security Principles

- Zero hard-coded secrets; environment + vault
- All sensitive data encrypted at rest and in transit
- Immutable signed audit logs
- Rate limiting, anomaly detection, circuit breakers
- Sandboxed strategy execution
- Principle of least privilege
- Secret redaction in logs

## Contributing

PRs welcome for security hardening and additional adaptive strategies.

## License

MIT
