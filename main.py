import os

LINE = (
    "For nine months you've answered every raise with 'let's circle back' "
    "— the circle's complete: I'm the part that won't be here Monday."
)


def main():
    output = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if output.endswith(".txt"):
        path = output
        directory = os.path.dirname(path)
    else:
        directory = output
        path = os.path.join(directory, "entry.txt")
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
