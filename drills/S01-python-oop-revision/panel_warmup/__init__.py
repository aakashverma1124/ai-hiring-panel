"""panel_warmup — an OOP warm-up that sketches The Panel's persona model.

Introduced: S01 (Python & OOP quick revision I).

This is a *throwaway drill*: no LLM, no network, just plain Python. It rehearses the
object-oriented ideas — classes, an abstract base class, inheritance, dataclasses, enums,
properties, and type hints — that the flagship later grows into real AI agents (S39/S46).

Public API:
    Candidate, Evaluation, Verdict, Recommendation
    Interviewer (ABC), DSAInterviewer, SystemDesignInterviewer, BehavioralInterviewer
    HiringCommittee
    run_panel
"""

from panel_warmup.panel import HiringCommittee, run_panel
from panel_warmup.personas import (
    BehavioralInterviewer,
    Candidate,
    DSAInterviewer,
    Evaluation,
    Interviewer,
    Recommendation,
    SystemDesignInterviewer,
    Verdict,
)

__all__ = [
    "Candidate",
    "Evaluation",
    "Verdict",
    "Recommendation",
    "Interviewer",
    "DSAInterviewer",
    "SystemDesignInterviewer",
    "BehavioralInterviewer",
    "HiringCommittee",
    "run_panel",
]
