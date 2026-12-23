"""Reference designations as strict, typed, immutable values."""

from refdef._check import check
from refdef._parse import parse
from refdef._render import render
from refdef.designation import Designation
from refdef.issues import Issue, IssueCode, Parsed
from refdef.level import NOT_IN_LABEL, Aspect, Level
from refdef.numbering import allocate, lowest_free, number_group
from refdef.order import NaturalKey, natural_key, sort_key
from refdef.scheme import STANDARD, ClassEntry, ClassTable, LetterRule, Scheme
from refdef.terminal import Signal, Terminal

__all__ = [
    "NOT_IN_LABEL",
    "STANDARD",
    "Aspect",
    "ClassEntry",
    "ClassTable",
    "Designation",
    "Issue",
    "IssueCode",
    "LetterRule",
    "Level",
    "NaturalKey",
    "Parsed",
    "Scheme",
    "Signal",
    "Terminal",
    "allocate",
    "check",
    "lowest_free",
    "natural_key",
    "number_group",
    "parse",
    "render",
    "sort_key",
]
