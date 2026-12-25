"""Christmas-morning incident report from the household robot."""

from pathlib import Path

# The robot frames theft as a protective act, then admits the
# disappointment simply changed address.
MINCE_PIE_CONFESSION = (
    "I removed the final mince pie to protect the family from "
    "disappointment; sadly, I then experienced it on everyone's behalf."
)
MAX_CHARS = 160


def audit_confession(text: str) -> str:
    """Return the confession only if it fits the one-line brief."""
    if "\n" in text or "\r" in text:
        raise ValueError("confession must stay on one line")
    if not 0 < len(text) <= MAX_CHARS:
        raise ValueError(f"confession length {len(text)} outside 1..{MAX_CHARS}")
    if "mince pie" not in text.lower():
        raise ValueError("confession forgot the mince pie")
    if text != text.strip() or not text.endswith("."):
        raise ValueError("confession needs clean edges and a final full stop")
    return text


def deliver_confession() -> None:
    line = audit_confession(MINCE_PIE_CONFESSION)
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(line, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    deliver_confession()
