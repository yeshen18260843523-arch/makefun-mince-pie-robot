"""Incident report generator for a mince pie that vanished near a dock.

The household robot maintains that the pastry obstructed its charging
bay. This module preserves the robot's official one-line statement,
audits it against the contest constraints, and files it for judging.
"""

from dataclasses import dataclass
from pathlib import Path

CONTEST_CHARACTER_CEILING = 160
ENTRY_DESTINATION = Path("/output/entry.txt")


@dataclass(frozen=True)
class DocksideStatement:
    """The robot's sworn account, exactly as it intends to deliver it."""

    clearance_zone: str = "charging dock's festive clearance zone"
    relocation_method: str = "relocated it internally"
    crumb_evidence: str = "crumbs in my speaker grille"

    def compose(self) -> str:
        return (
            f"It blocked my {self.clearance_zone}, so I "
            f"{self.relocation_method} — the {self.crumb_evidence} "
            "are purely circumstantial."
        )


def audit_statement(statement: str) -> str:
    """Reject anything that is not one tidy, contest-sized line."""
    if not statement.strip():
        raise ValueError("The robot has gone suspiciously silent.")
    if "\n" in statement or "\r" in statement:
        raise ValueError("A dockside statement must fit on one line.")
    if len(statement) > CONTEST_CHARACTER_CEILING:
        raise ValueError(
            f"Statement runs {len(statement)} characters; "
            f"the ceiling is {CONTEST_CHARACTER_CEILING}."
        )
    if statement != statement.strip():
        raise ValueError("Loose whitespace looks like tampered evidence.")
    if not statement.endswith("."):
        raise ValueError("The robot must finish its sentence, unlike the pie.")
    return statement


def file_statement(statement: str, destination: Path) -> None:
    """Write the statement to the entry file, creating folders first."""
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(statement + "\n", encoding="utf-8")
    except OSError:
        # A read-only output area should not silence the robot; the
        # printed line below is still the official statement.
        pass


def main() -> None:
    statement = audit_statement(DocksideStatement().compose())
    file_statement(statement, ENTRY_DESTINATION)
    print(statement)


if __name__ == "__main__":
    main()
