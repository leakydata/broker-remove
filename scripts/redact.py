#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Redaction helpers + a scanner for personal data in tracked files.

The repository is public. Everything committed is permanent and indexable, so
personal data must never reach a tracked file — not in a playbook, not in a
generated note, not in a commit message.

The subtle failure this exists to prevent: tooling that *copies* text from a
gitignored source (tracker notes, profile) into a tracked destination
(brokers/<id>.md). The source is protected; the destination is not; the copy
launders the data straight into git.

Used by scaffold_playbook.py (to redact before writing) and validate.py (to
fail a commit that would leak).
"""

import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
from paths import state, outbox  # noqa: E402
PROFILE = state("profile.json")


def _terms():
    """Every literal string from the profile that must not appear in a tracked
    file. Derived from the profile itself so it stays correct as it grows."""
    if not PROFILE.exists():
        return []
    p = json.loads(PROFILE.read_text())
    out = []

    def add(v):
        if isinstance(v, str) and len(v.strip()) > 3:
            out.append(v.strip())
        elif isinstance(v, list):
            for x in v:
                add(x)
        elif isinstance(v, dict):
            for x in v.values():
                add(x)

    # Underscored keys are prose notes to the reader -- except the ones that are
    # not. _late_addresses and _late_phones are identifier LISTS that happen to be
    # named with a leading underscore, and skipping them meant a prior address
    # could be published while this scanner reported a clean run. It did: see
    # _SILENT_FAILURES 360.
    DATA_UNDERSCORED = {"_late_addresses", "_late_phones", "_late_identifiers"}
    for k, v in p.items():
        if k.startswith("_") and k not in DATA_UNDERSCORED:
            continue
        add(v)

    # Digit-only and punctuated forms of every phone number.
    for n in list(out):
        d = re.sub(r"\D", "", n)
        if len(d) == 10:
            x, y, z = d[:3], d[3:6], d[6:]
            out += [d, f"({x}) {y}-{z}", f"{x}.{y}.{z}", f"{x} {y} {z}",
                    f"{x}-{y}-{z}", f"({x}){y}-{z}", f"({x}) {y} {z}",
                    f"{x} {y}-{z}", f"{x}-{y} {z}"]

    # Local-parts of emails leak on their own ("jsmith42", "abc123").
    for e in list(out):
        if "@" in e:
            out.append(e.split("@")[0])

    # Street name without the number, city names, and the surname alone are all
    # identifying in combination.
    if p.get("address"):
        out.append(re.sub(r"^\d+\s+", "", p["address"]))

    # An address is almost never quoted the way the profile stores it. The profile
    # holds each address as ONE string -- number, street, town, state and ZIP
    # together. What gets written into a note, and from there into a public
    # playbook, is the street line alone, with the town factored out into a
    # shared suffix. Matching only the full literal meant
    # thirteen prior street addresses were published under a PASSING scan. So
    # index the street line on its own -- the part before the first comma -- for
    # every address-shaped string the profile holds.
    for t in list(out):
        head = t.split(",")[0].strip()
        if head != t and re.match(r"^\d+[A-Za-z]?\s+\S", head) and len(head) > 6:
            out.append(head)

    out += _derived_terms(p)
    return sorted({t for t in out if len(t) > 3}, key=len, reverse=True)


def _derived_terms(p):
    """Identifying strings implied by the profile but never written in it.

    A playbook names the town without the street, the school by its mail domain,
    or a birth month and year. A second agent working for the same person has
    these profile fields even when it lacks the hand-written sensitive_terms.
    """
    out = []
    for addr in p.get("prior_addresses") or []:
        parts = [x.strip() for x in str(addr).split(",")]
        m = re.match(r"^([A-Z]{2})\b", parts[-1]) if len(parts) > 2 else None
        if not m:
            continue
        town, st = parts[-2], m.group(1)
        # A short name is often an ordinary word ("Mobile"): only with its state.
        out += [town] if len(town) > 6 else [f"{town}, {st}", f"{town} {st}"]
    for e in p.get("all_emails") or []:
        if str(e).lower().endswith(".edu"):
            out.append(str(e).split("@")[1])
    try:
        born = datetime.date.fromisoformat(str(p.get("date_of_birth"))[:10])
        out.append(born.strftime("%B %Y"))
    except ValueError:
        pass
    return out


_STATES = dict(zip(
    "AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO "
    "MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split(),
    "Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|"
    "Florida|Georgia|Hawaii|Idaho|Illinois|Indiana|Iowa|Kansas|Kentucky|"
    "Louisiana|Maine|Maryland|Massachusetts|Michigan|Minnesota|Mississippi|"
    "Missouri|Montana|Nebraska|Nevada|New Hampshire|New Jersey|New Mexico|"
    "New York|North Carolina|North Dakota|Ohio|Oklahoma|Oregon|Pennsylvania|"
    "Rhode Island|South Carolina|South Dakota|Tennessee|Texas|Utah|Vermont|"
    "Virginia|Washington|West Virginia|Wisconsin|Wyoming".split("|")))
_STATE_PATTERNS = None


def _state_patterns():
    """Patterns for the home state, or [] unless the profile asks for it.

    Off by default: a Californian's playbooks have to say "California" on every
    line about the CCPA. With "mask_state": true, "a <state> resident" and "the
    form omits <state>" become [STATE], because hundreds of such asides add up
    to where the person lives.
    """
    global _STATE_PATTERNS
    if _STATE_PATTERNS is None:
        _STATE_PATTERNS = []
        p = json.loads(PROFILE.read_text()) if PROFILE.exists() else {}
        name = _STATES.get(str(p.get("state") or "").strip().upper())
        abbr = str(p.get("state") or "").strip().upper()
        if p.get("mask_state") and name:
            _STATE_PATTERNS = [
                re.compile(rf"(?<!University of )\b{name}(?:ns?)?\b"
                           rf"(?!,? *\d{{5}}| (?:Ave|State))"),
                # Not "City, XX": that is a company's address.
                re.compile(rf"(?<![A-Za-z.], )(?<![\w@.]){abbr}\b(?!,? *\d{{5}}|[/@]|\.\w)"),
            ]
    return _STATE_PATTERNS


def mask_state(line):
    """Mask the home state in one line of prose; leave company addresses alone."""
    if "Registered address" in line:
        return line
    for pat in _state_patterns():
        line = pat.sub("[STATE]", line)
    return line


def redact(text: str) -> str:
    """Replace every profile-derived literal with a typed placeholder."""
    if not text:
        return text
    text = "\n".join(mask_state(x) for x in text.split("\n"))
    for t in _terms():
        if not t:
            continue
        kind = ("EMAIL" if "@" in t else
                "PHONE" if re.fullmatch(r"[\d().\- ]{7,}", t) else
                "PERSONAL")
        text = re.sub(re.escape(t), f"[{kind}]", text, flags=re.I)
    # Bare 4-digit years that match the birth year.
    p = json.loads(PROFILE.read_text()) if PROFILE.exists() else {}
    dob = (p.get("date_of_birth") or "")[:4]
    if dob.isdigit():
        text = re.sub(rf"\b{dob}\b", "[YEAR]", text)
    return text


def _allowlist():
    """{term: {paths}} -- values that are permitted in named files only.

    This exists for exactly one situation: a value that is already public by the
    owner's own choice and that a file cannot do its job without. Publishing the
    project as a plugin means the marketplace manifest has to name the owner, and
    the owner's GitHub handle is the local-part of their email, so the scanner
    flags a string that is already the repository's own URL.

    Deliberately per-file and per-value, with no wildcard. A blanket exemption
    would silently cover every future file, which is how an allowlist stops being
    a decision and becomes a hole. Blocking the full email address is unaffected:
    only the exact literal listed is exempted, and only where it is listed."""
    f = ROOT / "data" / "redaction_allowlist.json"
    if not f.exists():
        return {}
    try:
        d = json.loads(f.read_text())
    except Exception:
        return {}
    return {e["value"].lower(): set(e.get("files", []))
            for e in d.get("allow", []) if e.get("value")}



# ---------------------------------------------------------------------------
# Other people's addresses.
#
# Everything above protects the person running this. This protects everyone
# else. State data-broker registries name an individual as the contact for
# roughly one company in six, and a writeup that quotes one -- or a playbook
# scaffolded from the recorded route -- republishes a real person's work address
# in a public repo about deleting personal data. It has happened three times: a
# table of seven registry contacts in _SILENT_FAILURES.md, and two playbooks
# scaffolded automatically the moment a letter was recorded.
#
# Two deliberate narrowings, because the first attempt at this flagged 747
# addresses and would have been switched off within a day.
#
# SCOPE: prose only -- markdown. The registry JSON and the vendor exports hold
# registry contacts because that is what they are for; the data files are the
# protected source, and stripping them would break the routes. The leak happens
# when an address is *quoted into an argument*, and arguments live in markdown.
#
# TEST: person-shaped, not "unrecognised". is_role_address() is a whitelist
# built to choose a good route, and as a publication filter it condemns every
# role mailbox nobody thought of -- notice@, research@, removals@, intelligence@
# were all flagged. So this asks the opposite question: does the local part look
# like a human name? Under-blocking is the right error here. This is a backstop;
# the primary control is the ROLE rule in discover_contacts.py.

EMAIL = re.compile(r"\b[A-Za-z0-9][A-Za-z0-9._%+-]*@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")

# first.last / f.last / flast-with-a-known-first-name are what registry contacts
# actually look like. A bare word is only person-shaped if it is not a role word,
# so the role list still does useful work -- as an exemption, not as the rule.
_PERSON = re.compile(r"""^(
      [a-z]+\.[a-z]+          # first.last
    | [a-z]\.[a-z]{2,}        # f.last
    | [a-z]+_[a-z]+           # first_last
)[0-9]*$""", re.X)

# A bare first name -- `richard@`, `chirag@` -- is the other common registry
# shape, and this rule does NOT catch it. Widening to bare words flags 196
# addresses in markdown alone, nearly all of them role mailboxes nobody thought
# to list: accounting@, removals@, notice@, leads@, safety@, requests@. A gate
# that noisy gets switched off, so it is worth less than the narrow one.
#
# The bare-name case is handled where it actually originates instead:
# scaffold_playbook.py masks a non-role contact at the moment it writes the
# file, which needs no heuristic at all because the provenance is known.


def _is_role(addr):
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from verify_emails import is_role_address
    except Exception:
        return True          # cannot judge -> do not block a commit on a guess
    return is_role_address(addr)


def _person_shaped(addr):
    local = addr.split("@")[0].lower()
    if _is_role(local + "@x.com"):
        return False
    return bool(_PERSON.match(local))


def _people_allowlist():
    f = ROOT / "data" / "people_allowlist.json"
    if not f.exists():
        return set()
    try:
        return {a.lower() for a in json.loads(f.read_text())}
    except Exception:
        return set()


def scan_people(files, skip):
    """Return [(path, lineno, addr)] for named individuals' addresses in prose."""
    allowed = _people_allowlist()
    hits = []
    for f in files:
        if f in skip or not f.endswith(".md"):
            continue
        try:
            content = (ROOT / f).read_text(errors="replace")
        except Exception:
            continue
        for i, line in enumerate(content.splitlines(), 1):
            for addr in EMAIL.findall(line):
                a = addr.lower()
                if a in allowed or not _person_shaped(a):
                    continue
                hits.append((f, i, addr))
    return hits


def _own_lines():
    """{path: {line numbers}} this clone added since it left its upstream.

    None means "check everything". The shipped repository is full of company
    addresses and contact names, so for anyone but the maintainer a whole-tree
    scan flags their own surname or city in files they never touched, and a gate
    that always fails gets skipped. Only for a profile with shared_ledger false;
    the maintainer's history is in those files, so theirs are all scanned.
    Untracked files are absent here and are always scanned whole.
    """
    try:
        if json.loads(PROFILE.read_text()).get("shared_ledger", True) is not False:
            return None
    except (OSError, ValueError):
        return None

    def git(*args):
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True,
                              text=True, errors="replace", check=True).stdout

    for upstream in ("@{upstream}", "origin/HEAD"):
        try:
            base = git("merge-base", "HEAD", upstream).strip()
            diff = git("-c", "core.quotepath=off", "diff", "-U0",
                       "--no-renames", "--no-ext-diff", "--src-prefix=a/",
                       "--dst-prefix=b/", base)
        except Exception:
            continue
        added, path = {}, None
        for line in diff.splitlines():
            if line.startswith("+++ "):
                path = line[6:].rstrip("\t") if line.startswith("+++ b/") else None
            elif line.startswith("@@") and path:
                m = re.search(r"\+(\d+)(?:,(\d+))?", line)
                start, n = int(m.group(1)), int(m.group(2) or 1)
                added.setdefault(path, set()).update(range(start, start + n))
        return added
    return None


def _wrapped_hits(f, content, pats, mine, allowed):
    """Hits for a multi-word term that a line break splits in two.

    The main scan reads one line at a time, so a town or street name wrapped
    across two lines of a playbook passed the gate.
    """
    out = []
    flat = re.sub(r"\s+(?:>\s*)*", " ", content.lower())
    for t, t_l, _ in pats:
        if " " not in t_l or t_l not in flat:
            continue
        if f in allowed.get(t_l, ()):
            continue
        gap = r"\s+(?:>\s*)*"
        pat = r"(?<![A-Za-z])" + gap.join(map(re.escape, t.split()))
        for m in re.finditer(pat, content, re.I):
            first = content.count("\n", 0, m.start()) + 1
            last = first + m.group(0).count("\n")
            if last > first and (mine is None
                                 or any(n in mine for n in range(first, last + 1))):
                out.append((f, first, t))
    return out


def scan_tracked():
    """Return [(path, lineno, term)] for personal data in files git will publish.

    That means tracked files AND untracked files git is not ignoring -- a
    distinction that cost us a real leak. `git ls-files` alone lists only what is
    already tracked, so a brand-new playbook is invisible to this scan right up
    until the commit that publishes it. The check ran, reported zero, and the
    file went public in the same breath: the one moment a new file most needs
    scanning is the one moment ls-files cannot see it.

    Gitignored paths stay out of scope. They are where personal data is supposed
    to live."""
    terms = _terms()
    try:
        tracked = subprocess.run(["git", "ls-files"], cwd=ROOT,
                                 capture_output=True, text=True,
                                 check=True).stdout.split()
        # -o lists untracked, --exclude-standard respects .gitignore, so this is
        # exactly "files that would be published if you committed everything".
        untracked = subprocess.run(
            ["git", "ls-files", "-o", "--exclude-standard"], cwd=ROOT,
            capture_output=True, text=True, check=True).stdout.split()
        files = tracked + untracked
    except Exception:
        return [], []
    # The profile template and this scanner legitimately mention field names.
    # scripts/redact.py used to be skipped outright. That is the blanket exemption
    # _allowlist()'s own docstring argues against, three lines further up -- and it
    # cost a real leak: a prior street address sat in a comment in this very file,
    # committed, unscannable by the scanner it was written into. See 368. The four
    # name and local-part fragments this file legitimately quotes are now allowlist
    # entries scoped to it, so a NEW value appearing here is caught.
    #
    # redaction_allowlist.json stays skipped because it lists exempted values by
    # definition. profile.example.json used to be skipped too, as "a template of
    # field names" -- and one of its notes carried the maintainer's full name in a
    # public commit for months. A template is a file like any other.
    skip = {"data/redaction_allowlist.json"}
    allowed = _allowlist()
    hits = []
    # Compile once, and only run a term's regex on files and lines that contain
    # the term at all. Building the pattern inside the line loop cost ~47M
    # re.escape/compile-cache lookups per run (over four minutes). A
    # case-insensitive match always contains the lowercased term as a substring,
    # so the substring test can only skip lines the regex would also have skipped.
    pats = [(t, t.lower(), re.compile(r"(?<![A-Za-z])" + re.escape(t), re.I))
            for t in terms if len(t) > 4]
    own = _own_lines() if terms else None
    new_files = set(untracked)
    for f in files if terms else []:
        if f in skip:
            continue
        mine = None if own is None or f in new_files else own.get(f, set())
        if mine is not None and not mine:
            continue
        fp = ROOT / f
        try:
            content = fp.read_text(errors="replace")
        except Exception:
            continue
        low = content.lower()
        cand = [x for x in pats if x[1] in low]
        for i, line in enumerate(content.splitlines(), 1):
            if mine is not None and i not in mine:
                continue
            # The repository's own URL necessarily contains the owner's handle.
            # That is public by construction and not a leak we can fix here.
            if "github.com/" in line:
                continue
            line_l = line.lower()
            for t, t_l, pat in cand:
                if t_l not in line_l:
                    continue
                # (?<![A-Za-z]) -- the term must not be the tail of a longer word.
                # Without it "DANIEL" matches inside "McDaniel", and the gate fired
                # on a broker contact's own first name. A gate that cries wolf is a
                # gate that eventually gets overridden, which is the failure mode
                # 179 exists to prevent.
                #
                # Only the LEADING side is bounded, deliberately. A trailing bound
                # would miss "danielsmith@..." and concatenated forms, and a miss
                # here is far worse than a false positive.
                if pat.search(line):
                    if f in allowed.get(t.lower(), ()):
                        continue
                    hits.append((f, i, t))
                    break
        hits += _wrapped_hits(f, content, pats, mine, allowed)
    if _state_patterns():
        for f in files:
            if not (f.startswith("brokers/") and f.endswith(".md")):
                continue
            mine = None if own is None or f in new_files else own.get(f, set())
            for i, line in enumerate(
                    (ROOT / f).read_text(errors="replace").splitlines(), 1):
                if (mine is None or i in mine) and mask_state(line) != line:
                    hits.append((f, i, "home state"))
    return hits, scan_people(files, skip)


if __name__ == "__main__":
    hits, people = scan_tracked()
    for f, i, t in hits:
        print(f"  {f}:{i}  contains profile value: {t[:28]!r}")
    print(f"\n{len(hits)} personal-data occurrence(s) in files git would publish")
    if people:
        print()
        for f, i, a in people:
            print(f"  {f}:{i}  third party's address: {a}")
        print(f"\n{len(people)} named individual's address(es) in files git would "
              f"publish")
        print(
            "\nThese belong to other people -- usually a registry contact. Mask the\n"
            "local part ([named individual]@company.com) or use the company's role\n"
            "address instead. The point of a writeup is never the person's name.\n"
            "\n"
            "If an address really is a role mailbox this rule misreads, add it to\n"
            "data/people_allowlist.json."
        )
    if hits:
        # Every catch so far has had the same cause: quoting a real value while
        # writing up a finding, to make the evidence concrete. The finding has
        # never actually needed the value -- a placeholder carries the same
        # point. Say so here rather than only refusing, because the person
        # reading this is mid-writeup and about to reach for a workaround.
        print(
            "\nThis is almost always a quoted value in a writeup. Replace it with a\n"
            "placeholder -- [name], [current address], 'one of the twelve email\n"
            "addresses' -- rather than trimming the sentence. The argument reads the\n"
            "same without the value, and the value is the only part that cannot be\n"
            "unpublished.\n"
            "\n"
            "If a specific value genuinely IS the finding, add it to\n"
            "data/redaction_allowlist.json for that one file. Do not widen the\n"
            "allowlist to make a commit pass."
        )
    sys.exit(1 if (hits or people) else 0)
