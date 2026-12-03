#!/usr/bin/env python3
"""Validate the living architecture dossier against the skill's hard rules.

Usage:
    python scripts/validate_dossier.py [DOSSIER_DIR]

DOSSIER_DIR defaults to project-workspace/architecture. Standard library only.
Exit code 0 = no errors (warnings allowed), 1 = errors found, 2 = bad usage.

Checks
  STATUS      decision status is exactly one allowed value (register + ADR files)
  BLANK       decision register has no blank user-selection field
  CHOICE      a selected/authorised ADR records the user's selection
  STRATEGY    once the strategy is approved, every selected/authorised ADR cites a goal (G-NN)
              in its 'Strategy fit' section, or is marked 'Pre-strategy'
  DELEGATION  a decision Claude made under a standing delegation (SD-NN) is a two-way door,
              not Foundational, made after the strategy was approved, under a delegation
              recorded as Active in project-state.md
  DRIFT       an ADR file and the register disagree on status
  REF         ADR/FR/NFR/QAS/G IDs referenced anywhere are defined somewhere
  BASELINE    project is not "Approved by user" while a foundational decision is open
  ARTEFACT    "Overall status" is one allowed artefact status
  COST        every money amount in capacity-cost/ carries one of the four cost labels
  DIAGRAM     every rendered diagram has an editable source with the same name
  SECRET      no credentials, private keys or card numbers in the dossier
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

DECISION_STATUSES = [
    "Not presented",
    "Awaiting user choice",
    "Selected by user",
    "User-authorised recommendation",
    "Deferred by user",
    "Rejected by user",
    "Superseded",
]
DECIDED = {"Selected by user", "User-authorised recommendation"}
CLOSED = DECIDED | {"Rejected by user", "Superseded"}
ARTEFACT_STATUSES = ["Draft", "Provisional", "Approved by user", "Under review", "Superseded"]
COST_LABELS = ["Provider quote", "Public list-price estimate", "Modelled estimate", "Unverified placeholder"]

ID_RE = re.compile(r"\b(ADR|FR|NFR|QAS|G)-(\d+)\b")
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
GOAL_RE = re.compile(r"\bG-\d+\b")
SD_RE = re.compile(r"\bSD-\d+\b")
MONEY_RE = re.compile(r"(?:[£$€]\s?\d|\b(?:GBP|USD|EUR)\s?\d|\d\s?(?:GBP|USD|EUR)\b)")
SECRET_PATTERNS = [
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key block"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key ID"),
    (re.compile(r"\b(?:sk|pk|rk)_live_[0-9A-Za-z]{10,}"), "live payment API key"),
    (re.compile(r"(?i)\b(?:password|passwd|secret|api[_-]?key|token)\s*[:=]\s*['\"]?[^\s'\"<>`]{8,}"), "credential assignment"),
]
CARD_RE = re.compile(r"\b(?:\d[ -]?){13,19}\b")
DIAGRAM_RENDER_EXT = {".png", ".svg", ".pdf", ".jpg", ".jpeg"}


class Report:
    def __init__(self, root: Path):
        self.root = root
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def _loc(self, path: Path, line: int | None) -> str:
        rel = path.relative_to(self.root).as_posix() if path.is_relative_to(self.root) else path.as_posix()
        return f"{rel}:{line}" if line else rel

    def error(self, code: str, path: Path, line: int | None, msg: str) -> None:
        self.errors.append(f"ERROR   [{code}] {self._loc(path, line)}  {msg}")

    def warn(self, code: str, path: Path, line: int | None, msg: str) -> None:
        self.warnings.append(f"WARNING [{code}] {self._loc(path, line)}  {msg}")


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8", errors="replace").splitlines()


def parse_tables(lines: list[str]):
    """Yield (header_cells, [(line_no, cells), ...]) for each markdown table."""
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            header = split_row(lines[i])
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append((j + 1, split_row(lines[j])))
                j += 1
            yield header, rows
            i = j
        else:
            i += 1


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def col(header: list[str], *needles: str) -> int | None:
    for idx, name in enumerate(header):
        low = name.lower()
        if all(n in low for n in needles):
            return idx
    return None


def norm_status(value: str) -> str:
    return value.strip().strip("`*_ ").rstrip(".")


def lint_status(value: str) -> str | None:
    v = norm_status(value)
    if not v:
        return "status is blank"
    if v in DECISION_STATUSES:
        return None
    if "/" in v and sum(s in v for s in DECISION_STATUSES) > 1:
        return f"status still holds the template's option list ({v!r}); pick exactly one value"
    return f"status {v!r} is not allowed; use one of: {', '.join(DECISION_STATUSES)}"


def luhn_ok(digits: str) -> bool:
    total, alt = 0, False
    for ch in reversed(digits):
        d = int(ch)
        if alt:
            d = d * 2 - 9 if d > 4 else d * 2
        total += d
        alt = not alt
    return total % 10 == 0


def main(argv: list[str]) -> int:
    if len(argv) > 2 or (len(argv) == 2 and argv[1] in {"-h", "--help"}):
        print(__doc__)
        return 2
    root = Path(argv[1] if len(argv) == 2 else "project-workspace/architecture").resolve()
    if not root.is_dir():
        print(f"Dossier directory not found: {root}\nPass the path explicitly, e.g. "
              f"python scripts/validate_dossier.py project-workspace/architecture")
        return 2

    sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to cp1252
    rep = Report(root)
    md_files = sorted(p for p in root.rglob("*.md") if p.is_file())
    defined: dict[str, set[str]] = {"ADR": set(), "FR": set(), "NFR": set(), "QAS": set(), "G": set()}
    charter = root / "architecture-charter.md"
    strategy_approved = charter.exists() and bool(re.search(
        r"Strategy status\s*:\s*Approved by user\s*$",
        charter.read_text(encoding="utf-8", errors="replace"), re.M))
    state_file = root / "project-state.md"
    active_sd: set[str] = set()
    if state_file.exists():
        for line in read_lines(state_file):
            if line.lstrip().startswith("|") and re.search(r"\|\s*Active\s*\|", line):
                active_sd.update(SD_RE.findall(line))
    register_status: dict[str, tuple[str, int]] = {}
    foundational_open: list[str] = []

    # --- Decision register -------------------------------------------------
    register = root / "decision-register.md"
    if register.exists():
        lines = read_lines(register)
        for header, rows in parse_tables(lines):
            c_id, c_status = col(header, "id"), col(header, "status")
            if c_id is None or c_status is None:
                continue
            c_sel = col(header, "selection")
            c_level = col(header, "level")
            for ln, cells in rows:
                if not any(cells):
                    continue
                did = cells[c_id] if c_id < len(cells) else ""
                status = cells[c_status] if c_status < len(cells) else ""
                if m := ID_RE.search(did):
                    defined[m.group(1)].add(m.group(0))
                    register_status[m.group(0)] = (norm_status(status), ln)
                if problem := lint_status(status):
                    rep.error("STATUS", register, ln, f"{did or 'row'}: {problem}")
                if c_sel is not None and (c_sel >= len(cells) or not cells[c_sel]):
                    rep.error("BLANK", register, ln, f"{did or 'row'}: user selection/authorisation is blank; "
                              "write 'Not yet known' or 'Awaiting user choice' instead")
                if c_level is not None and c_level < len(cells) and "foundational" in cells[c_level].lower() \
                        and norm_status(status) not in CLOSED:
                    foundational_open.append(did or f"line {ln}")
    else:
        rep.warn("STATUS", root, None, "decision-register.md not found; decision checks skipped")

    # --- ADR files -----------------------------------------------------------
    for adr in md_files:
        name_id = ID_RE.search(adr.stem.upper())
        if not (name_id and name_id.group(1) == "ADR") and "adrs" not in adr.parts:
            continue
        lines = read_lines(adr)
        adr_id = name_id.group(0) if name_id else None
        if not adr_id and lines and (m := ID_RE.search(lines[0])):
            adr_id = m.group(0)
        if adr_id:
            defined["ADR"].add(adr_id)
        status_line = next(((i + 1, l) for i, l in enumerate(lines) if re.match(r"^\s*-?\s*\**Status\**\s*:", l)), None)
        if not status_line:
            rep.error("STATUS", adr, None, "ADR has no 'Status:' line")
            continue
        ln, text = status_line
        value = text.split(":", 1)[1]
        if problem := lint_status(value):
            rep.error("STATUS", adr, ln, problem)
        status = norm_status(value)
        if status in DECIDED:
            body = "\n".join(lines)
            sect = re.search(r"##\s*User's explicit selection or authorisation\s*\n(.*?)(?=\n##\s|\Z)", body, re.S)
            if not sect or not sect.group(1).strip():
                rep.error("CHOICE", adr, ln, f"status is {status!r} but the 'User's explicit selection or "
                          "authorisation' section is empty; record what the user actually said")
            sel_text = COMMENT_RE.sub("", sect.group(1)) if sect else ""
            sds = SD_RE.findall(sel_text)
            if sds or "decided by claude" in sel_text.lower():
                head = COMMENT_RE.sub("", body.split("\n## ", 1)[0]).lower()
                level = re.search(r"decision level\s*:\s*(.*)", head)
                rev = re.search(r"reversibility\s*:\s*(.*)", head)
                if level and "foundational" in level.group(1):
                    rep.error("DELEGATION", adr, ln, "a Foundational decision was decided by Claude; "
                              "one-way doors must be chosen by the user")
                if rev and "one-way" in rev.group(1) and "two-way" not in rev.group(1):
                    rep.error("DELEGATION", adr, ln, "a one-way-door decision was decided by Claude; ask the user")
                elif not rev or "two-way" not in rev.group(1):
                    rep.error("DELEGATION", adr, ln, "decided by Claude, so the ADR must say "
                              "'Reversibility: Two-way door'")
                if not sds:
                    rep.error("DELEGATION", adr, ln, "decided by Claude without citing a standing delegation (SD-NN)")
                for sd in sds:
                    if sd not in active_sd:
                        rep.error("DELEGATION", adr, ln, f"{sd} is not recorded as Active under "
                                  "'Standing delegations' in project-state.md")
                if not strategy_approved:
                    rep.error("DELEGATION", adr, ln, "decided by Claude before the strategy was approved; "
                              "delegated decisions are chosen by the approved strategy")
            if strategy_approved:
                fit = re.search(r"##\s*Strategy fit\s*\n(.*?)(?=\n##\s|\Z)", body, re.S)
                fit_text = COMMENT_RE.sub("", fit.group(1)) if fit else ""
                if "pre-strategy" not in fit_text.lower() and not GOAL_RE.search(fit_text):
                    rep.error("STRATEGY", adr, ln, "the strategy is approved but this decision's 'Strategy fit' "
                              "section cites no goal (G-NN). Show which goals and priorities it serves, or mark "
                              "it 'Pre-strategy' if it was decided before the strategy was approved")
        if adr_id and adr_id in register_status and register_status[adr_id][0] in DECISION_STATUSES                 and register_status[adr_id][0] != status:
            rep.error("DRIFT", adr, ln, f"{adr_id} status {status!r} differs from decision-register.md "
                      f"line {register_status[adr_id][1]} ({register_status[adr_id][0]!r})")

    # --- Requirement / QAS definitions -------------------------------------
    for path in md_files:
        lines = read_lines(path)
        if path.name in {"requirements-register.md", "architecture-charter.md"}:
            for header, rows in parse_tables(lines):
                if col(header, "id") == 0:
                    for _, cells in rows:
                        if cells and (m := ID_RE.search(cells[0])):
                            defined[m.group(1)].add(m.group(0))
        for l in lines:
            if m := re.match(r"^\s*(?:#+\s*.*?|-\s*ID\s*:\s*)\b((?:QAS|FR|NFR)-\d+)\b", l):
                defined[m.group(1).split("-")[0]].add(m.group(1))

    # --- Dangling references, secrets --------------------------------------
    for path in md_files:
        raw = path.read_text(encoding="utf-8", errors="replace")
        # IDs inside HTML comments are template guidance, not references; keep line numbers aligned.
        no_comments = COMMENT_RE.sub(lambda m: "\n" * m.group(0).count("\n"), raw).splitlines()
        for i, l in enumerate(raw.splitlines(), 1):
            for m in ID_RE.finditer(no_comments[i - 1] if i <= len(no_comments) else ""):
                kind, ident = m.group(1), m.group(0)
                if ident not in defined[kind]:
                    where = {"ADR": "decision-register.md or adrs/", "FR": "requirements-register.md",
                             "NFR": "requirements-register.md", "QAS": "quality-scenarios/",
                             "G": "the goals table in architecture-charter.md"}[kind]
                    rep.error("REF", path, i, f"{ident} is referenced but not defined in {where}")
            for pat, label in SECRET_PATTERNS:
                if pat.search(l):
                    rep.error("SECRET", path, i, f"looks like a {label}; remove it (rule 15)")
            for cm in CARD_RE.finditer(l):
                digits = re.sub(r"\D", "", cm.group(0))
                if 13 <= len(digits) <= 19 and luhn_ok(digits) and not re.search(r"\d{4}-\d{2}-\d{2}", cm.group(0)):
                    rep.error("SECRET", path, i, "contains a Luhn-valid card-like number; remove it (rule 15)")

    # --- Baseline and artefact status --------------------------------------
    state = root / "project-state.md"
    if state.exists():
        for i, l in enumerate(read_lines(state), 1):
            if m := re.match(r"^\s*-?\s*\**Overall status\**\s*:(.*)$", l):
                v = norm_status(m.group(1))
                if v not in ARTEFACT_STATUSES and not v.startswith("Provisional"):
                    rep.error("ARTEFACT", state, i, f"overall status {v!r} must be one of: {', '.join(ARTEFACT_STATUSES)}")
                if v == "Approved by user" and foundational_open:
                    rep.error("BASELINE", state, i, "project is 'Approved by user' but foundational decisions are "
                              f"still open: {', '.join(foundational_open)}. Label it "
                              "'Provisional — decisions outstanding'")
    elif foundational_open:
        rep.warn("BASELINE", root, None, "project-state.md not found; cannot confirm the provisional label")

    # --- Cost labels --------------------------------------------------------
    cost_dir = root / "capacity-cost"
    if cost_dir.is_dir():
        for path in sorted(cost_dir.rglob("*.md")):
            for i, l in enumerate(read_lines(path), 1):
                if MONEY_RE.search(l) and not any(lbl.lower() in l.lower() for lbl in COST_LABELS):
                    rep.error("COST", path, i, "money amount without a cost label; add one of: " + ", ".join(COST_LABELS))

    # --- Diagram sources ----------------------------------------------------
    rendered, source = root / "diagrams" / "rendered", root / "diagrams" / "source"
    if rendered.is_dir():
        stems = {p.stem for p in source.rglob("*") if p.is_file()} if source.is_dir() else set()
        for p in sorted(rendered.rglob("*")):
            if p.is_file() and p.suffix.lower() in DIAGRAM_RENDER_EXT and p.stem not in stems:
                rep.warn("DIAGRAM", p, None, f"no editable source named '{p.stem}.*' in diagrams/source/")

    for line in rep.errors + rep.warnings:
        print(line)
    print(f"\n{len(rep.errors)} error(s), {len(rep.warnings)} warning(s) in {len(md_files)} markdown file(s) under {root}")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
