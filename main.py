import os

ENTRY = (
    "1) 00/08/16UTC Python/APScheduler: Helius whale transfers, "
    "Birdeye/Jupiter DEX vol+liquidity, Pyth SOL, Drift funding/OI, "
    "LunarCrush sentiment. 2) Score 0-100=30 whale netflow z+25 DEX "
    "vol/7d median+20 funding/OI extreme+15 momentum/ATR+10 sentiment "
    "delta; clip 0-1, stale>15m=0+flag. 3) <55 SQLite digest; 55-69 "
    "Telegram watch; 70-84 Telegram+Discord w/drivers; >=85, or "
    "whale>$2m & vol>3x, PagerDuty repeat 15m till ack. 4) Dedupe "
    "hash(signal,level), 6h cooldown, -8 hysteresis. Retry 3x "
    "rate-limit backoff, cache last-good, missing source renormalizes "
    "weights; 2+ down: fail-loud alert, no score."
)


def main():
    assert 1 <= len(ENTRY) <= 600
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
