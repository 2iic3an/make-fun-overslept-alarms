# The Funniest Excuse You Overslept With
# Five alarms, one union, two extra hours. Solidarity wins.
import os

ENTRY = "I set five alarms and they unionized \u2014 collective bargaining won me two extra hours."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
