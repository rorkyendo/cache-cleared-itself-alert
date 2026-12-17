"""Three-word production outage alert with a parenthetical reason."""
import os

# Exactly three words before the parenthesis; the reason names the real
# production pain (a cold cache stampeding the database) as the punchline.
TEXT = "Cache Cleared Itself (now the database is doing cardio)"


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert len(TEXT.split("(")[0].split()) == 3
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"wrote {len(TEXT)} chars to {out}")


if __name__ == "__main__":
    main()
