from pathlib import Path

PREMISE = "AI coding agents did not make bad code cheaper to write"
CONSEQUENCE = (
    "they made it cheaper to ship, and the industry is about to spend a "
    "decade paying interest on a million codebases nobody has ever read."
)
TEXT = " — ".join((PREMISE, CONSEQUENCE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
