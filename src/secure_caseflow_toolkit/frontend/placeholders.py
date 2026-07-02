from dataclasses import dataclass


@dataclass(frozen=True)
class ScreenPlaceholder:
    """Non-operational representation of a desktop screen."""

    name: str
    purpose: str


SCREENS = [
    ScreenPlaceholder(
        name="Overview",
        purpose="High-level dashboard for workflow navigation",
    ),
    ScreenPlaceholder(
        name="Structured Case Workflow",
        purpose="Guided data entry for a synthetic casefile workflow",
    ),
    ScreenPlaceholder(
        name="Records Table",
        purpose="Searchable, paginated registry-style table",
    ),
    ScreenPlaceholder(
        name="Protocol View",
        purpose="Controlled record lookup and export interface",
    ),
    ScreenPlaceholder(
        name="Reference Data Dialog",
        purpose="Safe example of reference-data maintenance",
    ),
]
