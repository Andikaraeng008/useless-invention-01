import os

LINE = "Investors, the CrumbCounter 3000 counts all 1,847 crumbs on your table, then emails you a weekly report titled Why You Eat Alone."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
