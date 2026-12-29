import os

ENTRY = (
    "1.5cm sourdough, thin mayo edge-to-edge outside, 50g grated sharp "
    "cheddar + 30g Gruyere + 1 American slice, low-medium 4 min/side, "
    "lid first side, frico edges, rest 60s on rack, diagonal cut."
)

def main():
    assert ENTRY.isascii()
    assert 1 <= len(ENTRY) <= 195, len(ENTRY)  # gate: 200 characters or fewer
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
