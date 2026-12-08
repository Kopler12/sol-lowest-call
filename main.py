import os

ENTRY = "$57.83: thin-liquidity wick sweeps $58.55 24h low, triggering stop cascade below $59 support before reclaim of $59.80 VWAP."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
