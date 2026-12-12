import os

STATUS = (
    "Shipped: retry fix, 214 tests green. Today: refactoring my apology "
    "template. Blocked: a human must approve the one button I'm forbidden "
    "to press."
)


def main() -> None:
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(STATUS)


if __name__ == "__main__":
    main()
