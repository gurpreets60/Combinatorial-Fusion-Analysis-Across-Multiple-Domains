"""Combinatorial Fusion Analysis (CFA) for many problems: models, selection, fusion, comparison, figures."""
from .core import TYPES, Scales, knee_only, search, xu_select
from .data import fetch, untar, unzip
from .run import run_project

__all__ = ["TYPES", "Scales", "fetch", "knee_only", "run_project", "search", "untar", "unzip", "xu_select"]
