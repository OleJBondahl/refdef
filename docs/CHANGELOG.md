# Changelog

This file holds one section per release of refdef, newest first.
Every change to the public surface gets a line under Unreleased until the release is cut.

## Unreleased

## 0.6.0 (2026-12-23)

- Added: `NOT_IN_LABEL`, the frozenset of characters a `Level` label may not hold. Requires no change in callers.

## 0.5.2 (2026-12-21)

- RULES.md F7 now allows citing an IEC Electropedia entry by its IEV number as a number only, never its definition text; the family section text changed, so the family hash test has a new value. Requires no change in callers.

## 0.5.1 (2026-12-17)

- `FREE_LABEL` issue messages now name the action that fixes the label: remove the space, add a number after the letters, or use only letters then a number.

## 0.5.0 (2026-12-15)

- `Terminal.pins` is now `Terminal.markings`, and `IssueCode.EMPTY_PIN` is now `EMPTY_MARKING` (value `empty_marking`); the printed form `of:marking:marking` is unchanged.

## 0.4.0 (unreleased)

- `NaturalKey`: the type `natural_key` returns (a tuple of the run keys and the raw text) instead of `tuple[Any, ...]`; keys compare and sort exactly as before.
- `Scheme.sign_characters()`: the signs of the aspects that are on, joined in aspect order (`=-+` for `STANDARD`).
- `render(..., sign=)`: a given string replaces every sign between levels and drops the leading one, so `=A1+C1-K1` prints `A1-C1-K1` with `sign="-"`. It must be non-empty, without whitespace or a path separator.
- `LetterRule.reserved` and `Scheme.extend(reserved=)`: letters a code should not start with. `check` reports one as the new advisory `IssueCode.RESERVED_LETTER`, which never refuses a designation; `STANDARD` reserves none.

## 0.3.1 (2026-10-26)

- Class A (items with two or more purposes, such as assemblies and controllers) is in the standard table.
- Class table version 2: adds class A; the table source is `scripts/classes.csv`.

## 0.3.0 (2026-10-24)

- Export `LetterRule` and `ClassTable` from `refdef`.

## 0.2.0 (2026-10-23)

- Add `lowest_free(taken, reserved=(), *, first=1)`: the lowest free number over plain ints.
- `Scheme.extend` takes `never`: letters barred in addition to the scheme's own, as any iterable of A-Z letters (a bare `str` is a `TypeError`).

## 0.1.0 (2026-10-22)

- Add `Aspect`, `Level`, `Designation`, `Terminal`, `Signal`, `Issue`, `IssueCode`, `Parsed` and `render`.
- Add `parse`.
- Add `within`, `relative_to` and `common` on `Designation`, and `relative_to` on `Terminal` and `Signal`.
- Add `allocate`, `number_group`, `natural_key` and `sort_key`.
- Add the door `refdef.plc`: `Memory`, `Size`, `Address`, `ChannelTag` and `parse_address`.
- Add `Scheme`, `ClassEntry`, `STANDARD` and `check`.
- Add class table version 1: 17 main letters and 166 two-letter codes (first version, no moved code).
- First release: the package scaffold with the family rule gates, standard library only.
