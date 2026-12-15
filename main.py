import os

LINE = (
    "Morning! It's 5 a.m., your bed has filed a restraining order, "
    "and I, your alarm clock, volunteered to serve it."
)

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
