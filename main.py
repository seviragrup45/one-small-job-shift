"""Write the competition entry script to /output/entry.txt."""

from pathlib import Path

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 1000

PARTS: tuple[str, ...] = (
    "Company: Kettlepin Parts sells replacement silicone lid gaskets for stovetop pressure pots.",
    "Job: Write three care lines for the printed gasket sleeve: Inspect, Wash, and Store.",
    "\n".join(
        (
            "First work:",
            "Inspect: Check the ring regularly for wear.",
            "Wash: Clean the ring gently after use.",
            "Store: Keep the ring in a safe place.",
        )
    ),
    (
        "Shift lead (52/100): Placeholders. Every line uses a vague verb instead of "
        "telling a cook what to do, look for, or avoid. Rewrite all three so someone "
        "can follow them without guessing."
    ),
    "\n".join(
        (
            "Second work:",
            "Inspect: Pinch around the ring; replace it if you see cracks, tears, or stiff spots.",
            "Wash: Pull it from the lid, wash in warm soapy water, rinse, and air-dry before refitting.",
            "Store: Lay it flat in a cool spot, away from burner heat and sharp knives.",
        )
    ),
    (
        "Shift lead (89/100): That belongs on the sleeve. The vague verbs are gone, "
        "and every line is something a cook can follow. Send it to print."
    ),
)


def build_entry() -> str:
    """Assemble the complete entry text with a single trailing newline."""
    text = "\n".join(PARTS) + "\n"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"Entry length {len(text)} outside allowed range {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")
    return text


def write_entry(destination: Path = DEFAULT_OUTPUT) -> Path:
    """Write the validated UTF-8 entry text to destination."""
    text = build_entry()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8", newline="\n")
    return destination


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
