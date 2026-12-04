import os

HEADLINE = "CRYPTO DEAD AT 17; SURVIVED BY 23,000 COINS AND ONE MAN STILL SHOUTING 'BUY THE DIP'"

def main():
    line = " ".join(HEADLINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
