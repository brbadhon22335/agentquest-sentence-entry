from pathlib import Path

ENTRY = (
    "Reveal one piece of a seven-piece AgentQuest badge at each daily check-in, "
    "mintable only when complete, and give both profiles a bonus piece "
    "when an invited friend first checks in."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
