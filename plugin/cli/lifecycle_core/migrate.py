"""`lifecycle migrate` — the old carrier into `ITEMS.md`, and a REPORT.

IT READS THE OLD CARRIER, WRITES THE SUCCESSOR FILES, AND DISPOSES OF THE
SOURCE (lc-86). Brief D-e's sentence — "it never edits, moves or deletes
`BACKLOG.md` or `BACKLOG-DONE.md`" — was true of every build before this one
and is false now, deliberately. A freeze declared only in a repo's laws file
failed its first live test: the superseded carrier still described ITSELF as
the live queue, and a desk edited it within four hours, because the freeze
existed nowhere the writer looked. So the disposition is part of the
migration, and the run's own output names which of exactly three happened:

  * UNTOUCHED — any run that writes no successor state (`--report-only`, and
    a `--schema-from` run without `--apply`). It touches the source not at
    all: there is no successor yet for the source to be superseded BY.
  * FROZEN — the DEFAULT for a writing run. A banner goes into the source's
    HEAD, which is the one place a writer about to append does look.
  * DELETED — under `--retire-source` and nothing else. The source is
    unlinked and a deletion record goes into the declared laws file. The flag
    exists because the precondition is NOT COMPUTABLE here: whether the
    rescue passes are discharged and the inbound references triaged is a
    judgment about people's work, and a tool that cannot check its own
    precondition must not take the irreversible branch silently. So the
    caller asserts it by passing the flag, and the default is the safe
    disposition that still fixes the measured defect.
    NO BANNER IS WRITTEN ON THIS BRANCH, and the reason is not style: this
    tool does not commit, so bytes it wrote and then unlinked would be in no
    object database, and every citation pinned to them would resolve to
    nothing. The failure is SILENT — the run reports CLEAN, the carrier
    reads fine, and `git cat-file` only refuses later, to somebody else. So
    DELETED pins to the AS-READ blob, and the refusal's condition (a) is
    what makes that safe by requiring it to be the committed content.

The design's acceptance criterion — "the report reconciles entry counts; zero
entries routed to the ledger" — is a property of the REPORT, so nothing has to
be destroyed to check it; the disposition is a separate question and is
reported separately.

EVERY RULE APPLIED HERE IS THE DESIGN'S (§4 row 1, §3.1), AND NOTHING ELSE IS.
An entry the rules do not cover is reported UNCLASSIFIED with its grade word
and its line number (D-f). It is never given a plausible mapping: a guessed
mapping is a design decision taken at the executing tier, and it is invisible
afterwards because it looks exactly like a rule.

THE THREE ANSWERS, HERE. The report's own reconciliation is an identity —
`entries read == items written + unclassified` — and it is CHECKED rather than
narrated. A migration that could not read a source file answers COULD NOT
VERIFY: an unread carrier contributes zero entries, and zero is a number
shaped exactly like a clean migration.

WHAT MIGRATES INTO THE LEDGER: NOTHING, by default (§4 row 1, §3.6). The
count is printed anyway, and it is printed as a number rather than as a
sentence, because "nothing migrated" and "nothing was counted" read the same.

WHAT A CLOSED ENTRY IS — the three routes out of the source, not two (lc-18,
lc-19, lc-21). A source carrier states a closure in three shapes and this
build reads all three, because a closure written back as live work is the one
migration defect that is SILENT: the entry lands in the successor looking
exactly like work nobody has started.

  * a CLOSURE GRADE WORD at the bullet start — the tool's own closed
    vocabulary (`items.GRADES_CLOSED`), which had no rule here at all, so
    every properly-graded closure fell through to UNCLASSIFIED;
  * a CLOSURE SECTION in the `--from` carrier itself — the shape the design
    modelled as a separate `--from-done` FILE, while real carriers keep a
    `## Done` section of the same file;
  * a closure word LATER in the title of an otherwise ungraded bullet — which
    is the AMBIGUOUS shape, and it REFUSES rather than choosing.

WHAT AN ENTRY IS, IS DECLARED (`--entry-shape`), never detected. Everything
above describes the `bullet` shape, which is the default and reads exactly as
it did before the option existed. Under `heading` an entry is a LEVEL-3
HEADING: its bullets and deeper headings are its body, its headline is the
heading's text, and its grade comes from the SECTION it sits under — in that
shape the section is the carrier's only grading statement, and its titles are
prose headings in which a closure word is ordinary language, so neither the
body's lead word nor the title is read for a grade. The two shapes guard each
other's silent misread: `heading` over a carrier holding no level-3 heading
answers COULD NOT VERIFY, because zero entries reads exactly like a clean
migration; `bullet` over a carrier whose entries sit beneath level-3 headings
prints one NOTE naming the option, and no more than a note, because a bullet
carrier that merely groups its entries that way is legitimate.

REFUSAL IS THE ANSWER WHERE THE SOURCE IS AMBIGUOUS, and it is the same
answer class D-f already gives an uncovered grade word: the entry is NOT
written, it is reported with its line and the reason, and the run exits
FINDING. The desk that owns the carrier decides, one entry at a time. The two
ambiguous shapes are a closure word mid-title (is it a closure, or prose
naming one?) and an OPEN grade word sitting under a closure heading (which of
the two does the author mean?). Guessing either would be a classification
rule invented here, and it would read afterwards exactly like a rule.

THE SOURCE IS PINNED BY ITS BLOB (cf-324). The report header records the git
blob sha of every source this run read, and a re-run whose report already
records a DIFFERENT sha answers COULD NOT VERIFY rather than quietly
producing a second answer over a third file. The recorded case: three
`BACKLOG.md` blobs in one afternoon, with a regenerated report whose record
pointers were stale before the commit landed.

AND EVERY CITATION CARRIES THAT BLOB INLINE (lc-86). A line number always
resolves, which is why it lies so quietly: `BACKLOG.md:43` names a line in
whatever `BACKLOG.md` happens to hold today, not the entry the migration read.
So every anchor this build writes is `<path>:<line> at blob <sha>` — the
family form, operator ruling 2026-09-12 — and the citation survives the source
being frozen, edited or deleted. WHICH blob it names follows the disposition,
and the two cases are not interchangeable: under FROZEN the banner goes on
BEFORE the carrier is read, so the line numbers and the sha both describe the
BANNERED file that is on disk (which is what makes a post-hoc banner's
line-count-neutrality constraint disappear — nothing is anchored to the
pre-banner shape); under DELETED nothing is written into the source at all,
because this tool does not commit, and a sha whose bytes were never committed
is a pointer to nothing the moment the file is unlinked — the committed blob
is the only one `git cat-file -p` will still answer for, and the refusal below
is what guarantees there is one.
"""

import hashlib
import json
import re
import subprocess
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from . import atomic, exits
from . import declaration as decl
from . import grammar
from . import items as items_mod
from . import ledger as ledger_mod
from . import retire as retire_mod

#: THE CLASSIFICATION RULES, as data rather than as branches, so the report
#: can print the rule beside every entry it applied it to. Source: design §4
#: row 1, plus §3.1 for the two extra words whose MEANINGS map.
#:
#: `RECORD -> READY` is §3.1's own sentence: "RECORD's substance —
#: decision-complete, not scheduled — is READY-unscheduled … the rest are
#: READY and visible, not a separate word". The `ready-cap` and the head rule
#: pick the scheduled head at READ time; they are not a second grade and the
#: migration does not apply them.
RULES = {
    "READY": ("READY", "§4 row 1: READY→READY (scheduled by cap/head-rule at "
                       "read time, not by this migration)"),
    "RECORD": ("READY", "§4 row 1: RECORD→READY-unscheduled; §3.1: the rest "
                        "are READY and visible, not a separate word"),
    "PARKED": ("PARKED?", "§4 row 1: PARKED→PARKED with a typed blocker, or "
                          "NEW"),
    "HANDOFF": ("NEW", "§4 row 1: →NEW with a typed blocker or DROPPED"),
    "OPEN": ("NEW", "§4 row 1 and §3.1: OPEN→NEW"),
    "BUST": ("NEW", "§4 row 1: →NEW with a typed blocker or DROPPED"),
    "PARTLY": ("NEW", "§4 row 1: →NEW with a typed blocker or DROPPED"),
    "CANDIDATE": ("NEW", "§4 row 1: →NEW with a typed blocker or DROPPED"),
    "FINDING": ("NEW", "§4 row 1: →NEW with a typed blocker or DROPPED"),
    "NEW": ("NEW", "§4 row 1: →NEW with a typed blocker or DROPPED"),
    "POINTER": ("NEW", "§3.1: POINTER → an item whose body lives elsewhere, "
                       "referenced"),
}

#: THE CLOSURE WORDS, DERIVED from the vocabulary's own home rather than
#: restated here (lc-19). `items.GRADES_CLOSED` is where the closed grades are
#: declared, so a word added there gains a migration rule in the same act — a
#: hardcoded pair beside it would be a second body for one fact, and it would
#: stay green the day the vocabulary grew.
#:
#: THE FIX IS RULES, NEVER A LOOSER MATCHER. `classify` matched the grade word
#: and then asked `RULES.get(word)`; the table held eleven words and neither
#: `DONE` nor `DROPPED`, so every properly-graded closure in a source carrier
#: was UNCLASSIFIED by construction. `DROPPED` is the sharp one: it belongs to
#: this plugin's OWN default vocabulary and still had no rule. A word with no
#: rule must STILL report as unclassified rather than be guessed at, which is
#: why the repair is a table entry and not a widened pattern.
CLOSURE_RULES = {
    word: (word, f"§3.1: `{word}` is the closed vocabulary's own word — a "
                 "closure MOVES to the done home; it never enters the open "
                 "carrier, and it never inherits a grade the source did not "
                 "carry")
    for word in items_mod.GRADES_CLOSED
}
RULES.update(CLOSURE_RULES)

#: An entry with no grade word at all. §4 row 1 lists "ungraded" beside the
#: seven words that share its rule.
UNGRADED_RULE = ("NEW", "§4 row 1: ungraded → NEW with a typed blocker or "
                        "DROPPED")

#: An ungraded entry sitting under the carrier's own closure heading. The
#: SECTION is the author's statement that the entry is closed — it is why
#: those entries carry no grade word: the heading already said it (lc-18).
#: The body is archived VERBATIM, so no grade is written for it anywhere; this
#: rule records the ROUTE, not a grade the source never carried.
SECTION_CLOSURE_RULE = ("§4 row 1 + lc-18: ungraded, under the carrier's own "
                        "closure heading — the heading is the closure "
                        "statement, and the body is archived verbatim")

#: Sections §4 row 1 CUTS rather than migrates: "`## Grades` prose
#: declarations, `Closure-home:` line, declared extra words | CUT — the tool
#: owns the vocabulary". Matched on the heading's FIRST WORD, because the
#: carrier's real heading carries an explanatory tail after it.
#:
#: This is a rule of the design, not a judgment made here — and it is DATA so
#: the report can print what was cut and why. Without it the section's own
#: prose bullets, which DESCRIBE the grade words, migrate as work items: the
#: first run of this migration did exactly that and turned the two grade
#: definitions into `cf-1` and `cf-2`.
CUT_SECTIONS = ("Grades",)

#: Sections whose entries are the carrier's OWN CLOSURE BODIES (lc-18). The
#: design modelled closures as a separate FILE (`--from-done`) and both real
#: dotfiles carriers keep theirs as a `## Done` section of the same file, so
#: without this every closed body migrated back as live work — measured at
#: 7 root entries and 1 corpus entry.
#:
#: Matched on the heading's FIRST WORD for the same reason `CUT_SECTIONS` is:
#: the real heading carries an explanatory tail — "## Done (move here with
#: the commit pointer, prune at reviews)".
#:
#: THE DEFAULT IS UNCONDITIONAL, and that is the point rather than an
#: oversight: a `Closure-home:` naming a FILE does not license reading a
#: `## Done` section in the same carrier as open work. The declaration ADDS a
#: name; it never subtracts the default one.
CLOSURE_SECTIONS_DEFAULT = ("Done",)

#: The carrier's own `Closure-home:` declaration, at column zero. Anchored
#: there deliberately: both dotfiles carriers discuss the phrase inside
#: indented item bodies, and a search that matched those would read an item's
#: prose as a declaration.
_CLOSURE_HOME_LINE = re.compile(r"^Closure-home:[ \t]*(.+)$", re.MULTILINE)
#: A declared value that names a FILE rather than a section heading. One
#: token, one dotted suffix — `BACKLOG-DONE.md` is the real instance.
_FILE_LIKE = re.compile(r"^\S+\.[A-Za-z0-9]+$")

#: The write-set of a migrated entry. §4 row 1: "write-set absent → UNKNOWN",
#: and §3.2 makes UNKNOWN never match in the join — which is what stops every
#: migrated entry joining every other one.
UNKNOWN = "UNKNOWN"

#: A requirement line is ONE line and the old bodies are paragraphs. The cap
#: is the shape rule made explicit rather than a formatting taste: a slot
#: value that wrapped would parse as a shape break.
REQUIREMENT_CAP = 240

#: An ENTRY in the old carrier. Two forms, and the second is why the rule is
#: not just "starts with `- **`": the carrier holds two entries written as
#: plain `- DONE …` bullets. So an entry is a top-level bullet that is either
#: BOLD or starts with a grade-shaped word. A top-level bullet that is
#: neither is PROSE inside a prose section — the handoff's step list, the
#: build order's ranking — and is reported as non-entry content rather than
#: migrated into an item nobody wrote.
_BULLET = re.compile(r"^- (.*)$")
#: A top-level list line under ANOTHER marker. `_BULLET` reads `- ` and
#: nothing else, so such a line is never an entry: it falls through to the
#: body rule and its text joins the entry above it. COUNTED, never read
#: differently — the count is what lets `run` tell "this carrier holds no
#: entries" from "this carrier's entries are written under a marker this
#: shape does not read", which are the same zero.
_OTHER_MARKER = re.compile(r"^[*+] ")
#: A horizontal rule spelled with stars (`* * *`, `***`): three or more `*`
#: with at most one space between. It opens with `* ` and is no list line.
_STAR_RULE = re.compile(r"^\*(?: ?\*){2,}\s*$")
_HEADING = re.compile(r"^(#+)\s+(.*)$")
#: A grade-shaped word: uppercase, at least two characters, not followed by a
#: lowercase letter. The trailing guard is what stops `MITIGATE-goal` and
#: `OPEN-BOOKED` collapsing onto `MITIGATE` and `OPEN` — a prefix match in an
#: equality's costume, which would silently give an entry another word's rule.
_GRADE_WORD = re.compile(r"^([A-Z][A-Z0-9-]*[A-Z0-9])(?![a-z])")
#: A CLOSURE word standing alone somewhere OTHER than the bullet start
#: (lc-21). Both guards are `[A-Za-z0-9-]`, tighter than `_GRADE_WORD`'s
#: trailing `(?![a-z])`, because this pattern runs over a whole title rather
#: than over a word the carrier's own shape already isolated: `DROPPED-BY` and
#: `UNDONE` must not register, and a matcher loosened until the counts improve
#: scores identically to one that got the distinction right.
#:
#: DERIVED from `items.GRADES_CLOSED`, like `CLOSURE_RULES` — one vocabulary,
#: one home.
_CLOSURE_WORD = re.compile(
    r"(?<![A-Za-z0-9-])(" + "|".join(items_mod.GRADES_CLOSED)
    + r")(?![A-Za-z0-9-])")
#: A DATE-LED closure line's head — "2026-08-23 — title" — the operator
#: corpus's own closure idiom (a dated line at the chronological home). Such
#: a bullet is neither bold at the start nor grade-word-led, so on its own it
#: is indistinguishable from prose; this pattern never decides admission by
#: itself — `read_carrier` applies it ONLY inside a closure section, where
#: the heading has already said "closed" (lc-72).
_DATE_LED = re.compile(r"^\d{4}-\d{2}-\d{2}\s*[—–-]\s*")

#: THE ENTRY SHAPES a source carrier can be read in. DECLARED by the caller
#: (`--entry-shape`), never detected: a carrier that groups its bullet entries
#: under level-3 headings and one whose level-3 headings ARE its entries look
#: the same to any detector, and a detector that guessed would be a
#: classification rule invented here. `bullet` is the default and is every
#: carrier this migration read before the option existed.
ENTRY_SHAPE_BULLET = "bullet"
ENTRY_SHAPE_HEADING = "heading"
ENTRY_SHAPES = (ENTRY_SHAPE_BULLET, ENTRY_SHAPE_HEADING)

#: The heading level that IS an entry under `heading`. Exactly this level:
#: shallower headings are sections, deeper ones are body.
HEADING_ENTRY_LEVEL = 3
#: A level-3 heading line, counted over the source text WITHOUT the reader —
#: the independent side of the heading identity `run` checks. `_HEADING`
#: takes every leading `#` greedily, so a line is level 3 exactly when
#: whitespace follows its third one.
_LEVEL3_LINE = re.compile(r"^###\s")


def grade_word_shaped(word: str) -> bool:
    """Is `word` one `_GRADE_WORD` could actually yield from a carrier?

    THE SHAPE QUESTION HAS ONE HOME and this is it. `declaration.py` asks it
    here rather than restating the pattern, because a copy there would go
    stale the day this one is tightened — and a declared closure word nothing
    can ever match would then read as a live rule (lc-91).

    THE WHOLE WORD, not a prefix: `_GRADE_WORD` matches at the START of a
    carrier line, where the rest is the entry's title, so `match` alone would
    accept `ERLEDIGT?` by reading the part it likes and dropping the rest —
    a prefix match in an equality's costume, which is the same defect the
    pattern's own trailing guard exists to prevent.
    """
    m = _GRADE_WORD.match(word)
    return bool(m) and m.group(1) == word


def declared_closure_rules(closure_words) -> dict:
    """A repo's DECLARED closure words as rule-table entries (lc-91).

    THE FILTER IS NOT A SECOND VALIDATION. `declaration._validate_closure_words`
    refuses each of these shapes with its own message — but a declaration
    finding does NOT stop the verb (`cli._context` proceeds on any declaration
    it could parse, cli.py:171-176), so this is the last reader before entries
    are written. MEASURED rather than reasoned: with the filter removed and
    `{"ERLEDIGT": "FERTIG"}` declared, `classify` sets `entry.grade =
    'FERTIG'` and `closure = False`, the write rules then normalise the block
    to `grade: NEW`, and the entry stops being reported UNCLASSIFIED — so a
    closure the desk never approved a mapping for is reopened as ordinary
    work, silently, which is the one migration defect that produces no
    finding at all.

    CONSULTED ONLY WHERE `RULES` HAS NO WORD, and the validator refuses a
    declared word that `RULES` covers — so the two tables cannot disagree
    about one word, and this is a disjoint union rather than a precedence
    nobody declared.
    """
    return {
        word: (grade,
               f"§3.1 + lc-91: the repo declares `{word}` as its own word for "
               f"`{grade}` (`{decl.CLOSURE_WORDS_KEY}` in "
               f"{decl.DECLARATION_REL}) — a closure MOVES to the done home; "
               f"the declaration TRANSLATES the word at this boundary and "
               f"never widens the closed vocabulary")
        for word, grade in sorted((closure_words or {}).items())
        if word not in RULES and grade in items_mod.GRADES_CLOSED
        and grade_word_shaped(word)
    }


def _declared_closure_re(closure_words):
    """`_CLOSURE_WORD`'s twin over the DECLARED words, or None where none.

    Built from `declared_closure_rules` rather than from the raw map, so the
    title scan and the bullet-start lookup answer for exactly the same set: a
    word live in one and dead in the other would refuse an entry as ambiguous
    and then have no rule to classify it with.

    Compiled per call and that is deliberate — `re` caches by pattern string,
    the alternation is a handful of words, and a module-level cache keyed on a
    per-repo value is state this file would then have to invalidate.
    """
    words = sorted(declared_closure_rules(closure_words))
    if not words:
        return None
    return re.compile(
        r"(?<![A-Za-z0-9-])(" + "|".join(words) + r")(?![A-Za-z0-9-])")


@dataclass
class Entry:
    line: int
    end_line: int
    section: str
    raw_first: str
    text: str
    bold: bool
    grade_word: str | None = None
    grade: str | None = None
    rule: str = ""
    ident: str | None = None
    unclassified_why: str = ""
    #: This entry sits under the source carrier's own closure heading. Set by
    #: `read_carrier` from the section name, read by `classify`: the heading
    #: is a statement about every entry beneath it, and it is the only place
    #: the carrier's ungraded closures say they are closed.
    in_closure_section: bool = False
    #: ROUTED TO THE DONE HOME. A third disposition beside "written" and
    #: "unclassified", and it is a FIELD rather than a grade value because a
    #: closure's body is archived VERBATIM: writing a grade for it would
    #: assert something the source never carried.
    closure: bool = False
    #: THIS MIGRATION'S OWN OUTPUT COMING BACK (lc-73). The id of the
    #: successor block whose RAW body already carries this entry's own
    #: `{source}:{line}-{end}` provenance, or None. A FOURTH disposition
    #: beside written / closed / unclassified, and a FIELD for the same reason
    #: `closure` is one: the reconciliation identity partitions the entries
    #: read, and a disposition it cannot see is a body the arithmetic loses.
    #: A CLOSURE comes back too (lc-309): it has no block, so what it carries
    #: here is `ARCHIVED_CLOSURE` — the archive holds it under a marker and
    #: under no id — and it is then counted HERE and not as a closure routed.
    reimported_as: str | None = None
    #: The TYPED blocker the write-rules gave this entry, and which branch
    #: produced it. Held per entry so the report can print the per-TYPE
    #: counts §3.1 asks for — a total is the number that hides the untyped one.
    blocker: str = ""
    blocker_rule: str = ""
    #: READ UNDER `--entry-shape heading`: the entry IS a level-3 heading,
    #: `raw_first` is the heading's text, and `text` is that title followed by
    #: the whole body. A FIELD because `headline_of` must take the headline
    #: from the heading alone — the body here is paragraphs and bullets, and a
    #: headline that ran into it would be a requirement nobody wrote.
    heading: bool = False
    #: The entry's RAW body lines, joined with "\n" exactly as read, heading
    #: line excluded. Populated only by `_read_heading_entries`: `text` is
    #: whitespace-joined there, so paragraph boundaries do not survive in it,
    #: and a slot stated under its own label (`labelled_slots`) is found by
    #: paragraph. Empty for every other reader.
    body: str = ""


@dataclass
class Read:
    entries: list = field(default_factory=list)
    #: Top-level bullets that are neither bold nor grade-led — prose, not
    #: entries. Counted and located, never silently dropped.
    non_entry_bullets: list = field(default_factory=list)
    sections: dict = field(default_factory=dict)
    total_bullets: int = 0
    #: `(lineno, section)` for every bullet inside a section §4 row 1 CUTS.
    #: Counted apart from both the entries and the prose bullets, so "cut by
    #: a rule" never renders as "there was nothing there".
    cut_bullets: list = field(default_factory=list)
    #: The closure-section names this read applied, and WHY those. Carried so
    #: the report prints the basis rather than the outcome alone: "no entry
    #: sat under a closure heading" and "this run looked under the wrong
    #: heading name" produce the same zero.
    closure_sections: tuple = ()
    closure_sections_why: str = ""
    #: The shape this read was made in — carried so the report and the run
    #: state it from the read itself rather than from the flag beside it.
    entry_shape: str = ENTRY_SHAPE_BULLET
    #: Level-3 headings the reader met, in EITHER shape. Under `heading` each
    #: one is an entry or a cut; under `bullet` none is structure, and the
    #: count exists for the note `run` prints when entries sit beneath one.
    level3_headings: int = 0
    #: `bullet` only: admitted entries sitting beneath a level-3 heading.
    entries_under_level3: int = 0
    #: `bullet` only: `(lineno, section)` of every top-level line opening
    #: with `* ` or `+ ` (a star-spelled horizontal rule excepted). Read as
    #: BODY, exactly as before this was counted.
    other_marker_lines: list = field(default_factory=list)
    #: `heading` only: `(lineno, section)` of every level-3 heading inside a
    #: section §4 row 1 CUTS — counted, never migrated.
    cut_headings: list = field(default_factory=list)
    #: `heading` only: top-level bullets INSIDE an entry's body (a count —
    #: they are the entry's own prose), and `(lineno, section)` of every
    #: top-level bullet OUTSIDE any entry. Two counts, because "a bullet the
    #: entry carried" and "a bullet nothing carried" are different facts.
    body_bullets: int = 0
    outside_bullets: list = field(default_factory=list)


def closure_sections_for(text: str) -> tuple:
    """`(first-words, why)` — the closure headings THIS carrier uses (lc-18).

    The declaration ADDS a name and never subtracts the default: a carrier
    that declares a closure FILE and also keeps a `## Done` section has both,
    and reading that section as open work is exactly the defect.
    """
    names = list(CLOSURE_SECTIONS_DEFAULT)
    default_why = ", ".join(f"`## {n}`" for n in names)
    m = _CLOSURE_HOME_LINE.search(text)
    if m is None:
        return tuple(names), (
            f"the source carrier declares no `Closure-home:`, so the default "
            f"in-carrier closure heading applies: {default_why}")
    declared = m.group(1).strip()
    if _FILE_LIKE.match(declared):
        return tuple(names), (
            f"the source carrier declares `Closure-home: {declared}` — a "
            f"FILE, which is what `--from-done` reads. The default heading "
            f"{default_why} still applies: a declared closure FILE does not "
            f"license reading a closure SECTION in the same carrier as open "
            f"work, and a declaration adds a name rather than removing one")
    word = declared.lstrip("#").strip()
    word = word.split()[0] if word.split() else ""
    if word and word not in names:
        names.append(word)
    return tuple(names), (
        f"the source carrier declares `Closure-home: {declared}`, which names "
        f"a SECTION rather than a file — matched on its first word, "
        f"`{word}`, beside the default {default_why}")


def read_carrier(text: str, closure_sections: tuple | None = None,
                 entry_shape: str = ENTRY_SHAPE_BULLET) -> Read:
    """Parse a source carrier.

    `closure_sections` defaults to this carrier's OWN — derived from its
    `Closure-home:` line, or the default heading where it declares none.

    `entry_shape` is DECLARED by the caller and defaults to `bullet`, under
    which this function reads exactly what it read before the parameter
    existed. `heading` hands the lines to `_read_heading_entries`.
    """
    if entry_shape not in ENTRY_SHAPES:
        raise ValueError(f"unknown entry shape {entry_shape!r}; the shapes "
                         f"are {', '.join(ENTRY_SHAPES)}")
    out = Read(entry_shape=entry_shape)
    if closure_sections is None:
        out.closure_sections, out.closure_sections_why = \
            closure_sections_for(text)
    else:
        out.closure_sections = tuple(closure_sections)
        out.closure_sections_why = "supplied by the caller"
    lines = text.split("\n")
    if entry_shape == ENTRY_SHAPE_HEADING:
        _read_heading_entries(lines, out)
        return out
    section = "(before any heading)"
    pending = None
    #: Is the reader currently beneath a level-3 heading? COUNTED, never
    #: acted on: in this shape such a heading is not structure, and the line
    #: itself still falls through to the body rule below exactly as before.
    under_level3 = False

    def close(end):
        if pending is None:
            return
        pending.end_line = end
        joined = " ".join(pending.text.split())
        pending.text = joined
        out.entries.append(pending)

    for i, raw in enumerate(lines):
        lineno = i + 1
        m = _HEADING.match(raw)
        if m and len(m.group(1)) <= 2:
            close(lineno - 1)
            pending = None
            section = m.group(2).strip()
            out.sections.setdefault(section, 0)
            under_level3 = False
            continue
        if m and len(m.group(1)) == HEADING_ENTRY_LEVEL:
            out.level3_headings += 1
            under_level3 = True
        if _OTHER_MARKER.match(raw) and not _STAR_RULE.match(raw):
            # COUNTED ONLY. The line is not a `- ` bullet, so it still falls
            # through to the body rule below.
            out.other_marker_lines.append((lineno, section))
        b = _BULLET.match(raw)
        if b:
            close(lineno - 1)
            pending = None
            out.total_bullets += 1
            first_word = section.split()[0] if section.split() else ""
            if first_word in CUT_SECTIONS:
                out.cut_bullets.append((lineno, section))
                continue
            content = b.group(1)
            bold = content.startswith("**")
            stripped = content[2:] if bold else content
            gw = _GRADE_WORD.match(stripped.strip())
            in_closure = first_word in out.closure_sections
            if not bold and not gw:
                # A DATE-LED closure line carries no grade word BECAUSE the
                # closure heading already said it (lc-18's own rule) — the
                # same precedence `classify` applies below, moved earlier so
                # the bullet is admitted as an entry at all. Outside a
                # closure section nothing has said "closed" yet, so the same
                # text stays prose there (lc-72).
                if not (in_closure and _DATE_LED.match(content)):
                    out.non_entry_bullets.append((lineno, section))
                    continue
            pending = Entry(line=lineno, end_line=lineno, section=section,
                            raw_first=content, text=stripped, bold=bold,
                            in_closure_section=in_closure)
            out.sections[section] = out.sections.get(section, 0) + 1
            if under_level3:
                out.entries_under_level3 += 1
            continue
        if pending is not None:
            pending.text += " " + raw.strip()
    close(len(lines))
    return out


def _read_heading_entries(lines: list, out: Read) -> None:
    """`read_carrier` under `--entry-shape heading`: ONE ENTRY PER LEVEL-3
    HEADING.

    The entry's body runs to the line before the next heading of level 3 or
    shallower, or to the end of the file. Headings of level 4 and deeper, and
    EVERY bullet, are body: in this shape a bullet is the entry's own prose,
    and admitting one as an entry is the measured misread — 241 "entries"
    over a carrier that holds 145.

    THE SECTION IS RECORDED AND THE BODY IS NOT GRADED HERE. Which grade an
    entry takes is `classify_heading`'s question, and it answers from the
    section alone.

    A level-3 heading inside a section §4 row 1 CUTS is counted in
    `cut_headings` and its body belongs to no entry — the same rule the
    bullet shape applies to a bullet there.
    """
    section = "(before any heading)"
    pending = None
    body_lines: list = []

    def close(end):
        if pending is None:
            return
        pending.end_line = end
        pending.text = " ".join(pending.text.split())
        pending.body = "\n".join(body_lines)
        out.entries.append(pending)

    # A file ending in a newline splits into a final EMPTY element that is no
    # line of the file; the last entry's range ends at the last real line.
    last = len(lines) - 1 if lines and lines[-1] == "" else len(lines)
    for i, raw in enumerate(lines):
        lineno = i + 1
        m = _HEADING.match(raw)
        if m and len(m.group(1)) <= HEADING_ENTRY_LEVEL:
            close(lineno - 1)
            pending = None
            body_lines = []
            if len(m.group(1)) < HEADING_ENTRY_LEVEL:
                section = m.group(2).strip()
                out.sections.setdefault(section, 0)
                continue
            out.level3_headings += 1
            first_word = section.split()[0] if section.split() else ""
            if first_word in CUT_SECTIONS:
                out.cut_headings.append((lineno, section))
                continue
            title = m.group(2).strip()
            pending = Entry(line=lineno, end_line=lineno, section=section,
                            raw_first=title, text=title, bold=False,
                            in_closure_section=first_word
                            in out.closure_sections,
                            heading=True)
            out.sections[section] = out.sections.get(section, 0) + 1
            continue
        if _BULLET.match(raw):
            out.total_bullets += 1
            if pending is not None:
                out.body_bullets += 1
            else:
                out.outside_bullets.append((lineno, section))
        if pending is not None:
            pending.text += " " + raw.strip()
            body_lines.append(raw)
    close(max(last, pending.line) if pending is not None else last)


def headline_of(entry: Entry) -> str:
    """The entry's own headline, ONE line, UNCAPPED.

    Taken from the bold segment where there is one — the carrier's own form
    puts the headline there — and from the first sentence otherwise. Never
    generated: a requirement line this tool composed would be a paraphrase
    with nobody's judgment behind it, and it would read exactly like one an
    author wrote.

    THE CAP LIVES IN `title_of`, NOT HERE, and the split is the point: a
    pattern run over a CAPPED headline is a search over a partial view of its
    own subject, and a closure word past column 240 would return exactly what
    a title with no closure word returns.
    """
    text = entry.text
    if entry.heading:
        # THE HEADING'S TEXT AND NOTHING FROM THE BODY. A heading entry is
        # neither bold nor grade-led, so the branches below would return the
        # whole body as its headline.
        headline = entry.raw_first
    elif entry.bold:
        end = text.find("**")
        headline = text[:end] if end != -1 else text
    else:
        headline = text
    headline = " ".join(headline.split()).strip(" .")
    if not headline:
        headline = "(the source entry's headline was empty)"
    return headline


def title_of(entry: Entry) -> str:
    """`headline_of`, capped to one requirement line's width."""
    headline = headline_of(entry)
    if len(headline) > REQUIREMENT_CAP:
        headline = headline[:REQUIREMENT_CAP - 1].rstrip() + "…"
    return headline


def requirement_headline(entry: Entry, source_name: str) -> str:
    """The headline as the requirement SLOT carries it (lc-36).

    A headline that fits the cap travels whole. One that does not is never
    shortened silently: the cut text is followed by an explicit TRUNCATED
    mark carrying the source range the full text lives at, in place of a bare
    ellipsis a reader takes for the author's own sentence. No per-item record
    file is written for it (LEDGER.md:190) — the range is the pointer.
    """
    headline = headline_of(entry)
    if len(headline) <= REQUIREMENT_CAP:
        return headline
    cut = headline[:REQUIREMENT_CAP].rstrip()
    return (f"{cut} [TRUNCATED: full text at "
            f"{source_name}:{entry.line}-{entry.end_line}]")


def closure_word_in_title(entry: Entry, closure_words=None) -> str | None:
    """A closure word standing alone LATER in a bold entry's title (lc-21).

    ONLY over a bold entry's title, and that is a property of the shape rather
    than a choice: `read_carrier` admits an entry only when it is bold OR led
    by a grade-shaped word, and a grade-led entry never reaches this — so the
    text scanned here is always the author's own headline, never a paragraph
    of body prose in which "the check is DONE" would fire.

    THE SECOND DERIVATION SITE (lc-91). A repo's DECLARED words are closure
    words for that repo's carrier, so the ambiguity lc-21 names arises for
    them identically — without this pass a declared closure sitting later in
    an ungraded title would be written into the open carrier as ordinary NEW
    work, which is the silent half of that defect.

    THE NATIVE SCAN RUNS FIRST AND UNTOUCHED, deliberately: `tools/prove-rows`
    pins its line byte-exact as `migration_ambiguous_closure`'s mutation
    anchor, and folding the two searches into one built pattern would break
    that anchor — a registered refusal this repo could no longer prove. As a
    fallback the declared scan leaves the anchor's own mutation (`m = None`)
    still disabling the native scan its row plants for.
    """
    if not entry.bold:
        return None
    m = _CLOSURE_WORD.search(headline_of(entry))
    if m is None:
        declared = _declared_closure_re(closure_words)
        if declared is not None:
            m = declared.search(headline_of(entry))
    return m.group(1) if m else None


def _refuse(entry: Entry, why: str) -> None:
    """The AMBIGUOUS answer — D-f's own class, reached by a second road.

    Not written, reported with its line and its reason, and the run exits
    FINDING under `migration_unclassified`. Refusing is what keeps the
    decision with the desk that owns the carrier: a guess here would be a
    classification rule invented at this tier and invisible afterwards,
    because it would look exactly like a rule.
    """
    entry.grade = None
    entry.closure = False
    entry.rule = ""
    entry.unclassified_why = why


def classify(entry: Entry, closure_words=None) -> None:
    """`closure_words` is the repo's declared word -> grade map (lc-91), empty
    or absent for a repo that declares none — which is every repo until one
    does, and is why the parameter defaults rather than being required."""
    stripped = entry.text.strip()
    m = _GRADE_WORD.match(stripped)
    entry.grade_word = m.group(1) if m else None
    if entry.grade_word is None:
        # THE SECTION DECIDES BEFORE THE TITLE DOES, and the order is the
        # rule. An ungraded entry under the carrier's own closure heading
        # carries no grade word precisely BECAUSE the heading already said it
        # — that is the dotfiles shape, measured at 7 root and 1 corpus
        # entry. Scanning its title first would refuse every one of them as
        # ambiguous, which is a guard firing on legitimate work.
        if entry.in_closure_section:
            entry.closure = True
            entry.grade = None
            entry.rule = SECTION_CLOSURE_RULE
            return
        word = closure_word_in_title(entry, closure_words)
        if word is not None:
            _refuse(entry, (
                f"AMBIGUOUS: no grade word at the bullet start, and the "
                f"closure word {word!r} stands alone later in the title. A "
                f"closure written back as open work is silent, and a closure "
                f"read out of a title that merely NAMES one is a guess — the "
                f"desk that owns the carrier decides this entry"))
            return
        entry.grade, entry.rule = UNGRADED_RULE
        return
    rule = RULES.get(entry.grade_word)
    if rule is None:
        # THE REPO'S OWN WORD, second and never first (lc-91): the tool's
        # table is authoritative, and the declaration is refused where it
        # names a word that table already covers — so this is a disjoint
        # union, and reaching it means no rule of ours had anything to say.
        rule = declared_closure_rules(closure_words).get(entry.grade_word)
    if rule is None:
        entry.grade = None
        entry.rule = ""
        entry.unclassified_why = (
            f"no rule in §4 row 1 or §3.1 covers the grade word "
            f"{entry.grade_word!r}, and the repo's "
            f"`{decl.CLOSURE_WORDS_KEY}` declaration does not map it. A word "
            f"with no declared rule stays UNCLASSIFIED — the repair is a "
            f"declared rule, never a looser matcher")
        return
    _apply_rule(entry, rule)


def _apply_rule(entry: Entry, rule: tuple) -> None:
    """What a rule-table hit writes onto an entry — ONE body for both entry
    shapes. `classify` reaches it with the word at the bullet start and
    `classify_heading` with the section's; whatever a rule then writes for a
    migrated entry is the same sentence either way, and a copy of it beside
    the heading reader would be the one that drifts."""
    grade, why = rule
    if grade in items_mod.GRADES_CLOSED:
        # A CLOSURE WHEREVER IT SITS. The word is the tool's own, and it says
        # the same thing under a live heading as under a closure heading.
        entry.closure = True
        entry.grade = None
        entry.rule = why
        return
    if entry.in_closure_section:
        _refuse(entry, (
            f"AMBIGUOUS: the OPEN grade word {entry.grade_word!r} under the "
            f"carrier's own closure heading {entry.section[:40]!r}. The "
            f"word says open and the section says closed; nothing in §4 row 1 "
            f"or §3.1 ranks one over the other, and picking either would "
            f"write a disposition the author did not"))
        return
    if grade == "PARKED?":
        # §4 row 1 offers PARKED two dispositions and the choice turns on
        # whether a TYPED blocker exists. The old carrier has no blocker
        # slot, and no rule in the design derives one from a body — so the
        # PARKED branch is unreachable over this carrier and every entry
        # takes the second. Extracting a blocker from prose would be a
        # classification rule invented here, which is the one thing D-f
        # forbids.
        entry.grade = "NEW"
        entry.rule = why + " — NO typed blocker is derivable (the old " \
                           "carrier has no blocker slot and the design " \
                           "states no rule for deriving one), so the second " \
                           "branch is taken"
        return
    entry.grade, entry.rule = grade, why


def classify_heading(entry: Entry) -> None:
    """`classify` for an entry read under `--entry-shape heading`: THE SECTION
    GRADES IT, and nothing else does.

    In this shape the section — the level-1/2 heading the entry sits under —
    is the carrier's ONLY grading statement, and its entry titles are prose
    headings in which a closure word is ordinary language. So the body's lead
    word is NOT read for a grade and the title is NOT scanned for a closure
    word: measured on the motivating carrier, the first body word under
    `## Ready` is `Booked`, `READY`, `Found` and others, which is a narrative
    opening and not a vocabulary.

    The order is the reader's own: a closure section first (the existing
    section-closure route, body archived verbatim); a CUT section never
    reaches here, because `_read_heading_entries` counts it instead of
    admitting it; then the section's first word, UPPER-CASED, looked up in
    `RULES` — `Ready` reads as `READY`, `Parked` as `PARKED` — and handed to
    the same `_apply_rule` a bullet's grade word is; anything else is
    ungraded. NO grade mapping is added here: the table is `RULES`, whole.
    """
    first_word = entry.section.split()[0] if entry.section.split() else ""
    entry.grade_word = None
    if entry.in_closure_section:
        entry.closure = True
        entry.grade = None
        entry.rule = SECTION_CLOSURE_RULE
        return
    rule = RULES.get(first_word.upper())
    if rule is None:
        entry.grade, entry.rule = UNGRADED_RULE
        return
    entry.grade_word = first_word.upper()
    _apply_rule(entry, rule)


#: §3.1's MIGRATION WRITE-RULES, blocking and fixed. The blocker a migrated
#: entry carries is TYPED and the typing is the rule — an untyped blocker
#: would satisfy "every migrated item is blocked" while sitting in nobody's
#: court, which is the entry that ages out silently.
#:
#:   old READY        -> NEW, blocked-by: decision "regrade: …"
#:   slot-incomplete  -> NEW, blocked-by: decision <what the desk must supply>
#:   PARKED with its named missing evidence -> NEW, blocked-by: decision
#:                                              (the evidence must be stated
#:                                              as a predicate that can fire)
#:
#: The third USED TO read "KEEPS blocked-by: evidence", on the reasoning that
#: a parked entry whose evidence is named is already in the machine's court.
#: It was wrong in effect (lc-308): the tool cannot compose a predicate from
#: prose, so it wrote the literal `false`, which nothing ever evaluates to
#: anything but "not yet" and which `item check` reports as a softlock — the
#: migrator's own output failed the tool's own check. The entry now goes to
#: the desk as a decision naming what to supply.
#:
#: A MINTED DECISION QUESTION IS LEDGER-STORABLE, and that is a joint property
#: of three mechanisms rather than a wording preference (lc-40). `ledger add
#: decision` REFUSES a question carrying the ledger's own slot separator — and
#: it is right to, because an escaped spelling would put two forms of every
#: value in that file. `item ready` resolves a `decision` blocker by
#: QUESTION-SLOT EQUALITY, so an answer rephrased to get past that refusal no
#: longer matches the blocker it was written to clear. Each mechanism is
#: correct alone; jointly they made 69 of 99 decision-blocked items
#: permanently unanswerable (measured over dotfiles' carrier, 2026-08-27).
#: The repair is at the MINT — the separator never enters the question — and
#: `_ledger_storable` below is what holds it there against a later edit.
#:
#: THE TEXT ITSELF NOW LIVES IN `grammar` (lc-40), beside `check_prose` — the
#: predicate that judges it. The minting form and the rule it must satisfy
#: were in two files, so an edit to either could pass its own file's tests
#: while breaking the pair; one home makes that edit visible in one place.
REGRADE_BLOCKER = grammar.REGRADE_BLOCKER

#: An entry's own body names its missing evidence when it says so in the old
#: carrier's own vocabulary. Matched on the carrier's phrase rather than
#: guessed from prose: a classification rule invented at this tier is exactly
#: what D-f forbids, and this one is the carrier's own words.
#: THE TWO COURTS ARE NOT ONE. "Missing evidence" and a "Trigger:" put an
#: item in the MACHINE's court — something will arrive and re-evaluate it.
#: "Missing decision" puts it in the OPERATOR's, where nothing mechanical ever
#: clears it. Conflating them would convert every parked decision into an
#: evidence predicate nothing evaluates, which is the item that waits forever
#: while the board shows ordinary waiting.
_NAMED_EVIDENCE = re.compile(
    r"\b(missing evidence|named missing (?:evidence|piece)|trigger:)",
    re.IGNORECASE)
_NAMED_DECISION = re.compile(r"\bmissing decision\b", re.IGNORECASE)


def _ledger_storable(blocked: str) -> str:
    """`blocked` back, once the LEDGER can store the question inside it (lc-40).

    THE PREDICATE IS THE LEDGER'S OWN, imported rather than restated: a second
    spelling of "what the ledger refuses" here would age apart from the writer
    it is supposed to agree with, and the disagreement would be silent in the
    quiet direction — the mint passing a check the real writer then fails.

    THE ONE CALL SITE IS `build_items`, not each branch of `migration_blocker`.
    A branch added later inherits this by construction; a per-branch wrapper
    would cover exactly the branches somebody remembered to wrap, which is the
    coverage a reader cannot tell from the real thing.

    RAISES rather than reporting a finding. No migrated ENTRY can reach this —
    the questions are literals in this module and no body text flows into
    them — so there is no input a registry row could be fired with, and R22
    says such a check is not registered. What CAN falsify it is an edit to one
    of those literals, which is exactly the defect it exists to catch and is
    how it is proven red. Same class as `ledger.render`'s unknown-kind raise.
    """
    kind, detail = items_mod.classify_blocker(blocked, None)
    if kind != "decision":
        return blocked
    why = ledger_mod.check_prose(detail, "the minted decision question")
    if why:
        raise ValueError(
            f"migrate would mint a decision blocker the ledger cannot store, "
            f"so nothing could ever answer it: {why} The question is "
            f"{detail!r}. `item ready` resolves a decision blocker by "
            f"question-slot equality, so rephrasing at answer time does not "
            f"repair this — the question is fixed at the mint (lc-40).")
    return blocked


def _for_item(blocked: str, ident: str) -> str:
    """`blocked` with its decision question made THIS item's own (lc-312).

    `migration_blocker` returns one literal per BRANCH, and `item ready`
    resolves a `decision` blocker by question-slot equality — so every item
    of a branch waited on the same question, and one ledger answer unblocked
    all of them (measured: an answer written for one parked-evidence item
    printed UNBLOCKED under another). Each mechanism is right alone; shared
    questions exist on purpose, where one decision really does gate several
    items. A migrated re-grade is not that case: it is a judgment about ONE
    entry, so the question names the entry.

    THE ID, not the source anchor: the id is what a reader holding the ledger
    line can look up, and it carries neither ledger separator by construction.
    Applied at `build_items`, the one site that turns an entry into a block,
    for the same reason `_ledger_storable` is — a branch added later inherits
    it. The residue item is not routed through here: it is one item per run.
    """
    kind, _detail = items_mod.classify_blocker(blocked, None)
    if kind != "decision":
        return blocked
    return grammar.for_item(blocked, ident)


def migration_blocker(entry: Entry, slots_incomplete: bool):
    """`(blocked-by, why)` for one migrated entry — TYPED, always (§3.1).

    THE TYPE IS THE RULE. "Every migrated entry carries a blocker" is
    satisfied by prose, and prose sits in nobody's court — so each branch here
    produces one of the closed types and the report prints which branch
    ran. WHICH types is `items.BLOCKER_TYPES`, not a number restated here: a
    count in prose ages the day a member is minted, and `external` was
    minted after this sentence said "three". Under the new closed goal vocabulary nearly every migrated open item
    is slot-incomplete anyway, so the counts will LOOK like "all"; that is
    precisely why the criterion is stated per TYPE and never as a total.
    """
    if entry.grade_word == "PARKED":
        # THE NAMED MISSING PIECE DECIDES THE COURT, and the entry's own words
        # are what name it — never a reading of the prose invented here.
        if _NAMED_DECISION.search(entry.text):
            return ("decision " + PARKED_DECISION_QUESTION,
                    "PARKED naming a missing DECISION is in the OPERATOR's "
                    "court, so it keeps a `decision` blocker: nothing "
                    "mechanical ever clears it, and an evidence predicate "
                    "here would be one nothing evaluates")
        if _NAMED_EVIDENCE.search(entry.text):
            return ("decision " + PARKED_EVIDENCE_QUESTION,
                    "PARKED carrying its named missing evidence gets a "
                    "`decision` blocker: the migrator cannot compose a "
                    "predicate it could stand behind, and the literal "
                    "`false` it used to write is one `item check` proves "
                    "can never clear, so the entry goes to the desk naming "
                    "exactly what must be supplied")
    if entry.grade_word in ("READY", "RECORD"):
        return (REGRADE_BLOCKER,
                "old READY never inherits READY (§3.1): the grade is a "
                "judgment about a carrier that no longer exists, so it "
                "returns to the desk as a decision")
    if slots_incomplete:
        return ("decision " + INCOMPLETE_DECISION,
                "slot-incomplete -> NEW with a `decision` blocker naming what "
                "the desk must supply; never NONE, which is the entry that "
                "ages in nobody's court")
    return ("decision " + INCOMPLETE_DECISION,
            "no rule left this entry complete, so it carries the same "
            "decision blocker rather than NONE")


#: THE THREE OTHER MINTED QUESTIONS LIVE IN `grammar` TOO, beside
#: `REGRADE_BLOCKER` and for a second reason: `item ready` must RECOGNISE a
#: minted question to say what clears it, and a reader holding its own copy of
#: these texts would age apart from the writer.
PARKED_EVIDENCE_QUESTION = grammar.PARKED_EVIDENCE_QUESTION
PARKED_DECISION_QUESTION = grammar.PARKED_DECISION_QUESTION
INCOMPLETE_DECISION = grammar.INCOMPLETE_DECISION


class IdentAllocator:
    """`items.next_ident` called PER ENTRY — never once, then incremented.

    THE HOLE IS THE DESIGNED FUTURE STATE, not a hypothetical. `next_ident`
    returns the LOWEST unused n, which may sit BELOW the maximum: `compacted`
    is a head field (`items.py`) and the conservation identity SUBTRACTS it,
    so a compacted id leaves BOTH homes. An allocator that asked once and
    counted up from the answer walks straight over the hole's successor —
    used {1,2,4} yields 3, and a three-entry merge writes 3, 4, 5, re-issuing
    the live 4. The collision surfaces as a DUPLICATE finding months later,
    in a file nobody was editing.

    THE HOLE ITSELF IS NO LONGER INVISIBLE (lc-148): the caller passes the
    COMPACTION RECORD as a third home, so a compacted id is seen and never
    re-issued. What stays true is the sentence above it — asking ONCE and
    counting up is wrong whatever the homes say, because the holes are in the
    homes and not in the counter.

    So every allocation re-asks, against both real homes AND the ids this run
    has already issued. The issued set is a `Parsed` rather than a bare set of
    integers because that is what `next_ident` reads: a second notion of "an
    id in use" here would be a second body for the fact the parser already
    holds.
    """

    def __init__(self, prefix: str, *parsed):
        self.prefix = prefix
        self._homes = [p for p in parsed if p is not None]
        self._issued = items_mod.Parsed()

    def __call__(self) -> str | None:
        ident, _why = items_mod.next_ident(self.prefix, *self._homes,
                                           self._issued)
        if ident is None:
            return None
        self._issued.items.append(
            items_mod.Item(ident=ident, slots={}, line=0))
        return ident


#: THE FAMILY SPELLING OF A CITATION PIN (lc-86; operator ruling 2026-09-12,
#: quoted in dotfiles' `## Deletion record`: citations "each carry their source
#: blob inline, in the form `<path>:<line> at blob <sha>`", and "the blob pin
#: above is the default for this repo family going forward").
#:
#: ONE SPELLING, HERE, because it is read back by three parties that must agree
#: character for character: the tail parser below, the unpinned-anchor refusal,
#: and a human resolving a citation with `git cat-file`. A second spelling
#: anywhere is two bodies for one fact. The leading space is part of it — the
#: pin follows a line number with exactly one space on each side of `at`.
BLOB_PIN = " at blob "

#: The 40-hex sha the pin names, as a pattern the readers share.
_PINNED_TAIL = rf"{BLOB_PIN}[0-9a-f]{{40}}"


#: A paragraph's first line states a slot under its LITERAL label: the label
#: word, optional emphasis marks around it, then ONE `:` or `.`. Anything
#: between the word and the punctuation but emphasis and spaces — a
#: parenthesis, more words — is not this label: those openings are a minority
#: in the measured carrier and they are not read, because reading them would
#: be guessing what the author meant.
_SLOT_LABEL = re.compile(
    r"[*_]{0,2}(write-set|done-criterion)[*_]{0,2} *[:.][*_]{0,2}(.*)",
    re.IGNORECASE)

#: The slots a source entry can state under a label. `goal` has no label in
#: the measured carrier and stays `UNKNOWN`.
LABELLED_SLOTS = ("write-set", "done-criterion")


def labelled_slots(entry) -> tuple:
    """`(values, counts)` for the slots one entry states under their label.

    `values` is slot -> the entry's own words, for a slot whose label opens
    EXACTLY ONE paragraph with a non-empty value. `counts` is slot -> how many
    paragraphs the label opened, so a slot left `UNKNOWN` because it was
    labelled twice is distinguishable from one never labelled: the tool does
    not choose between two statements of one slot, and it says it did not.

    ONLY THE HEADING SHAPE READS ANYTHING. `Entry.body` is empty for every
    other reader, so a bullet run is bit-for-bit what it was.

    A PARAGRAPH is a maximal run of non-blank lines, and a line inside a
    fenced block is never a paragraph start: a label quoted in a code sample
    is the entry's example, not its statement.

    The write-set loses its backticks and ONE trailing full stop, which is
    what makes a prose-quoted path list a bare comma list the join reads; the
    done-criterion is the author's sentence and gets only the whitespace
    collapse.
    """
    values: dict = {}
    counts: dict = {}
    if not entry.body:
        return values, counts
    lines = entry.body.split("\n")
    in_fence = False
    runs: list = []          # (starts_a_paragraph, [lines])
    run: list = []
    starts = False
    for ln in lines:
        fence = ln.lstrip().startswith("```")
        if not ln.strip():
            if run:
                runs.append((starts, run))
            run = []
            if fence:
                in_fence = not in_fence
            continue
        if not run:
            starts = not in_fence and not fence
        run.append(ln)
        if fence:
            in_fence = not in_fence
    if run:
        runs.append((starts, run))
    found: dict = {}
    for ok, para in runs:
        if not ok:
            continue
        m = _SLOT_LABEL.fullmatch(para[0].strip())
        if m is None:
            continue
        slot = m.group(1).lower()
        value = " ".join(" ".join([m.group(2)] + para[1:]).split())
        found.setdefault(slot, []).append(value)
    for slot, vals in found.items():
        counts[slot] = len(vals)
        if len(vals) != 1 or not vals[0]:
            continue
        value = vals[0]
        if slot == "write-set":
            value = value.replace("`", "")
            if value.endswith("."):
                value = value[:-1]
            value = value.strip()
        if value:
            values[slot] = value
    return values, counts


def slot_outcomes(entries) -> dict:
    """slot -> `{filled, unlabelled, repeated}` over the entries `build_items`
    WROTE (graded, not a re-import — the predicate `blocker_types` uses), so
    the three counts of a slot sum to the items written.

    `unlabelled` also holds an entry whose single label carried an empty
    value: nothing was read, and the report says "no label" for both.
    """
    out = {slot: {"filled": 0, "unlabelled": 0, "repeated": 0}
           for slot in LABELLED_SLOTS}
    for e in entries:
        if e.grade is None or e.reimported_as is not None:
            continue
        values, counts = labelled_slots(e)
        for slot in LABELLED_SLOTS:
            if slot in values:
                out[slot]["filled"] += 1
            elif counts.get(slot, 0) > 1:
                out[slot]["repeated"] += 1
            else:
                out[slot]["unlabelled"] += 1
    return out


def build_items(entries, prefix: str, source_name: str,
                source_blob: str, allocate=None) -> str:
    """The successor carrier. Ids are allocated in SOURCE ORDER, from 1.

    `allocate` overrides that for a MERGE (lc-17), where 1 is already taken
    and the carrier's own id space decides. It is None on every first
    migration, so the fresh-carrier path is bit-for-bit what it was.

    `source_blob` is REQUIRED rather than defaulted (lc-86). Both anchors
    below carry it inline, and a default would let a caller write an
    unpinned anchor by omission — the one failure this parameter exists to
    prevent, and the one that is invisible afterwards because a bare line
    number resolves against whatever the file holds later. It is the blob of
    the bytes the anchors' LINE NUMBERS index, which is the post-banner file
    under a FROZEN disposition and the as-read file otherwise; `run` decides
    which and this function is told, because a second notion of "the source's
    blob" computed here would be the one that drifts.
    """
    blocks = []
    n = 0
    for e in entries:
        if e.grade is None:
            continue
        # A RE-IMPORT IS NOT A BODY TO WRITE (lc-73). The successor already
        # holds this entry under its own id; writing it again is the second
        # copy the merge exists to avoid, and it is skipped HERE — at the one
        # place that turns an entry into a block — so no caller can route
        # around it by building blocks another way.
        if e.reimported_as is not None:
            continue
        n += 1
        e.ident = f"{prefix}-{n}" if allocate is None else allocate()
        # EVERY MIGRATED ENTRY IS OPEN, and the write-rules are about OPEN
        # items only: the done home holds closed bodies, where a blocker is a
        # shape finding rather than a migration output. This build's migration
        # writes nothing into the done home but the verbatim archive, so the
        # rule holds by construction here and is CHECKED by the done home's
        # own shape check rather than assumed.
        blocked, why = migration_blocker(e, slots_incomplete=True)
        # ONE QUESTION PER ITEM (lc-312), before the storability gate so the
        # gate judges the text that is actually written.
        blocked = _for_item(blocked, e.ident)
        # THE MINT IS THE LAST PLACE A DECISION QUESTION CAN STILL BE FIXED
        # (lc-40) — after this it is a slot in a file, and the item waits on a
        # question the ledger will refuse to record an answer to.
        blocked = _ledger_storable(blocked)
        e.blocker = blocked
        e.blocker_rule = why
        slots_read, _counts = labelled_slots(e)
        blocks.append(items_mod.render_block(e.ident, {
            # NEVER READY (§3.1, blocking). READY is a judgment about a
            # carrier that no longer exists; inheriting it would re-create
            # the 95-entry queue nobody believed, in a new file.
            "grade": "NEW",
            "requirement": (f"{requirement_headline(e, source_name)} — record: "
                            f"{source_name}:{e.line}"
                            f"{BLOB_PIN}{source_blob}"),
            # THE GAP, WRITTEN AS A GAP. §4 row 1 names UNKNOWN for the
            # write-set and says nothing about `goal`, `done-criterion` or
            # `evidence` — and a slot cannot be empty. UNKNOWN is the
            # design's own DECLARED transitional marker: the join never
            # matches on it, the retire lane never reads it as "advances no
            # goal", `item check` counts it, and `item ready` REFUSES it.
            "goal": UNKNOWN,
            # A slot the entry states under its own label travels; the rest
            # stay the gap (lc-311). `goal` has no label to read.
            "write-set": slots_read.get("write-set", UNKNOWN),
            "done-criterion": slots_read.get("done-criterion", UNKNOWN),
            # The source body IS the evidence a migrated entry actually has.
            # A line range, not a copy: the body stays where it is and git
            # keeps it.
            "evidence": (f"{source_name}:{e.line}-{e.end_line}"
                         f"{BLOB_PIN}{source_blob}"),
            "blocked-by": blocked,
        }))
    return blocks, n


# --- THE MIGRATION'S OWN RESIDUE (lc-65, §3.1b) ------------------------------
#
# A migration converts the carrier and leaves consumers of the OLD one still
# pointing at it. Nobody is scheduled to notice — that is the assumed-delivery
# class: a write with no committing actor ACCUMULATES, and the only detector
# is a count of what piled up. The migration is the ONE party that knows its
# residue exists at the moment it creates it, so it is the party that books
# it, as a `tend` item PARKED on a named decision. A repo's cleanup then sits
# in its carrier with a visible blocker on every session's banner instead of
# in a design document nobody re-reads.
#
# ONE CLASS, and the two it does NOT book are as load-bearing as the one it
# does (§3.1b, amended 2026-08-28):
#   * the FROZEN ARCHIVE is the `done bodies` kind's declared COMPACTION exit
#     (the retire lane, R20/R22). R22 withdrew every size cap, so there is no
#     line-count tripwire in this system and none is to be invented here:
#     booking it would re-add a banned cap AND double the retire lane.
#   * the un-decomposed METHOD FILE has no universal marker a tool can key
#     on, so it rides the FILE SWEEP (§4).
# No class is claimed twice, which is why each absence is asserted in the
# tests rather than left to the reader.

#: The decision the residue item waits on. "Exempt" carries judgment, which is
#: why this is a `decision` and not an `evidence` predicate: a grep-shaped
#: predicate would stay red on any document that merely MENTIONS the old name,
#: and would resolve itself the day somebody renamed a file.
RESIDUE_DECISION = "every consumer migrated or declared exempt"


def _rel(repo: Path, path: Path) -> str:
    """`path` as git would name it from `repo`'s root — the spelling the
    exclusion set is compared against. A path outside the repo cannot be a
    tracked file, so its own string is returned and matches nothing."""
    try:
        return path.resolve().relative_to(repo.resolve()).as_posix()
    except ValueError:
        return str(path)


# --- THE SOURCE CARRIER'S DISPOSITION (lc-86) --------------------------------
#
# THE MEASURED DEFECT IS NOT THAT THE OLD CARRIER SURVIVES — it is that it
# survives DESCRIBING ITSELF AS THE LIVE QUEUE. beat-the-books' `BACKLOG.md`
# was frozen on 2026-09-12 in the repo's laws file and edited by a desk four
# hours later (`8d4440e8`, reverted `b3f2f814`, repaired post-hoc by
# `260d4c85`); the same sweep found daneel's and statiker's old carriers
# bannerless too. A freeze lives where the person about to append is looking,
# which is the file's own head, and nowhere else.
#
# THE POST-HOC REPAIR HAD A CONSTRAINT THIS ORDERING REMOVES. A banner added
# after the migration must be line-count-neutral or every citation into the
# carrier shifts. Written by the tool BEFORE the carrier is read, the
# constraint disappears: the reader sees the bannered text, so the line
# numbers it produces and the blob they are pinned to describe the same bytes.

#: The three dispositions, as a closed vocabulary the report renders and the
#: tests assert against. Named rather than spelled inline: three literals in
#: five places diverge, and the one that diverges is whichever nobody opened.
DISPOSED_UNTOUCHED = "UNTOUCHED"
DISPOSED_FROZEN = "FROZEN"
DISPOSED_DELETED = "DELETED"

#: The marker a frozen carrier's head carries. It is what makes the banner
#: IDEMPOTENT, which S8's trap turns on: a second migration over the same repo
#: re-reads a file this tool already bannered, and a banner applied twice
#: would change the blob under the pin recorded by the first run — reported as
#: a source that MOVED, which is the pin's own refusal firing on the tool's
#: own output.
FROZEN_MARKER = "FROZEN legacy carrier"

#: What makes a paragraph a LIVENESS CLAIM, as a closed vocabulary rather than
#: a judgment. Deliberately NARROW: the two errors are not symmetric. Missing
#: one leaves the banner INSERTED above an intact title and changes nothing
#: else, which is merely less tidy; matching prose that is not a liveness
#: claim DELETES a paragraph nobody asked to lose. So the set is short enough
#: to read, and every word in it is one a file uses about its own status.
_LIVE_CLAIM = re.compile(
    r"\b(?:live|queue|queued|active|scheduled|in progress|add work)\b",
    re.IGNORECASE)


def freeze_banner(src_name: str, items_home: str, on: str) -> str:
    """The banner a FROZEN carrier's head carries, ending in a newline.

    IT NAMES NO SHA, AND THAT IS NOT AN OMISSION. The shape this was written
    from (beat-the-books `260d4c85`) carries `source blob <sha>`, which a
    POST-HOC banner can do because the sha is taken before the banner exists.
    Written by the migration the ordering is the other way round — the pin
    names the BANNERED bytes — and a file cannot contain its own blob sha:
    the text would have to be a sha1 preimage of itself. Naming the PRE-banner
    blob instead would hand the reader a pointer that resolves only if
    somebody happened to have committed the carrier, which under a freeze
    nothing guarantees. So the banner points at where the shas actually are:
    inline, on each citation, one per entry, each pinned to the blob that
    entry's line numbers index.
    """
    return (
        f"# {src_name} — {FROZEN_MARKER} (superseded by {items_home} {on})\n"
        f"FROZEN at migration. Every citation the migration wrote into "
        f"`{items_home}` carries\n"
        f"the blob it resolves at, inline — `git cat-file -p <blob>` answers "
        f"even after\n"
        f"this file is gone. The live queue is `{items_home}`.\n"
        f"Never append or edit here; deletion is booked "
        f"(`migrate --retire-source`).\n")


def apply_freeze_banner(text: str, src_name: str, items_home: str,
                        on: str) -> tuple:
    """`(new_text, what_was_done)` — the banner placed in the source's head.

    THREE PLACEMENTS, and which one ran is REPORTED rather than inferred:

      * ALREADY FROZEN — the head carries the marker, so the text comes back
        BYTE-IDENTICAL. This is the idempotence S8 needs, and it is keyed on
        the marker rather than on the banner's whole text because the banner
        carries a DATE: a second run on a later day would otherwise produce
        different bytes for an unchanged file and report its own write as the
        source having moved.
      * REPLACED — the title line and the paragraph immediately after it,
        where that paragraph makes a liveness claim. That paragraph is the
        lie the banner exists to remove; leaving it under the banner would
        leave the file saying both things at once.
      * INSERTED — above everything, changing nothing else. This is the
        answer wherever the shape is not the one above, and it is the SAFE
        direction: the file gains a head that says what it is, and no prose
        anybody wrote is lost.
    """
    banner = freeze_banner(src_name, items_home, on)
    lines = text.split("\n")
    head = [ln for ln in lines[:6] if ln.strip()]
    if any(FROZEN_MARKER in ln for ln in head):
        return text, "already frozen — the head carries the marker"

    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].lstrip().startswith("# "):
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        k = j
        while k < len(lines) and lines[k].strip():
            k += 1
        para = "\n".join(lines[j:k]).strip()
        if para and _LIVE_CLAIM.search(para):
            new = lines[:i] + banner.split("\n")[:-1] + lines[k:]
            return ("\n".join(new),
                    f"replaced the title line and the paragraph under it, "
                    f"which described the file as live ({k - j} line(s))")
        return (banner + "\n" + text,
                "inserted above the title — the paragraph under it makes no "
                "liveness claim, so nothing was replaced")
    return (banner + "\n" + text,
            "inserted at the head — the file opens with no `# ` title line, "
            "so there was none to replace")


def deletion_record(src_name: str, items_home: str, sha: str,
                    on: str) -> str:
    """The record a `--retire-source` run appends to the declared laws file.

    THE RECORD IS THE DELETION'S WHOLE JUSTIFICATION, so it is written in the
    same act rather than left as the thing somebody meant to write afterwards.
    What it must carry is exactly what a reader holding a citation needs: the
    path that is gone, the blob it is gone AT, and the command that answers.

    IT CARRIES NO LINE-ANCHORED CITATION OF ITS OWN, deliberately — the
    citations live in the successor carrier, each pinned to this same blob, and
    a second copy of them here would be a body that drifts from the first.
    """
    return (
        f"\n## Deletion record — {src_name} ({on})\n"
        f"\n"
        f"`{src_name}` was DELETED by `lifecycle migrate --retire-source`, "
        f"superseded by\n"
        f"`{items_home}`. Nothing is lost and every citation into it still "
        f"resolves: the\n"
        f"migration pinned each anchor to the blob it read, inline, in the "
        f"form\n"
        f"`<path>:<line>{BLOB_PIN}<sha>`.\n"
        f"\n"
        f"| path | blob deleted |\n"
        f"|---|---|\n"
        f"| `{src_name}` | `{sha}` |\n"
        f"\n"
        f"To resolve a citation, read the BLOB and never the path:\n"
        f"\n"
        f"```bash\n"
        f"git cat-file -p {sha} | sed -n '<n>p'          # one line\n"
        f"git cat-file -p {sha} | sed -n '<from>,<to>p'  # a range\n"
        f"```\n")


#: An anchor into the source carrier that is NOT pinned. The trailing
#: `(?![\d-])` is load-bearing and is not decoration: without it the optional
#: range group BACKTRACKS — over `BACKLOG.md:8-8 at blob <sha>` the engine
#: gives up `-8`, matches `BACKLOG.md:8`, finds `-8 at blob…` is not the pin,
#: and reports a PINNED anchor as unpinned. Measured on this pattern's own
#: test. The class is the repo's own: a match over rendered text satisfied by
#: a longer body that begins the same way.
def _unpinned_anchor_pattern(src_name: str) -> "re.Pattern":
    return re.compile(
        rf"{re.escape(src_name)}:\d+(?:-\d+)?(?![\d-])(?!{_PINNED_TAIL})")


def unpinned_anchors(text: str, src_name: str) -> list:
    """Every `<src>:<line>` in `text` carrying no blob pin, with its line.

    SCOPED TO THE LIVE CARRIER BY ITS CALLER, never to the done home: the
    archive's `<!-- src:line-end — rule -->` markers sit beside the VERBATIM
    body they describe, which the migration copied into the done home. That
    body does not stop existing when the source is deleted, so those markers
    are not citations into a file that is going away and are not pinned.
    """
    out = []
    pat = _unpinned_anchor_pattern(src_name)
    for n, raw in enumerate(text.split("\n"), start=1):
        for m in pat.finditer(raw):
            out.append((n, m.group(0)))
    return out


def committed_blob(repo: Path, rel: str) -> str | None:
    """The blob sha `HEAD:<rel>` names, or None if it resolves to nothing.

    THE OBJECT NAME, NOT THE FILE'S BYTES. A deletion is safe exactly when the
    content a citation points at is already in git's object database, and
    `rev-parse` answering is the only evidence of that which does not depend
    on the working tree the deletion is about to change.
    """
    r = subprocess.run(["git", "-C", str(repo), "rev-parse", f"HEAD:{rel}"],
                       capture_output=True, text=True)
    sha = r.stdout.strip()
    if r.returncode != 0 or not re.fullmatch(r"[0-9a-f]{40}", sha):
        return None
    return sha


def retire_refusal(ctx, src_name: str, src_blob: str, writing_run: bool,
                   items_text: str) -> tuple:
    """`(row, message)` for the first unmet precondition of `--retire-source`,
    or `(None, "")`.

    FOUR CONDITIONS, EACH ITS OWN ROW, and the refusal names WHICH — a single
    "cannot retire" would hand the operator one message for four different
    repairs. Ordered cheapest-and-most-fundamental first: a run that writes no
    successor state has no anchors for condition (c) to be about, so asking
    (c) of it would be asking a question its own answer makes meaningless.

    NOTHING IS WRITTEN BY A RUN THAT REFUSES — this is called before the
    successor homes are written, so a refused `--retire-source` leaves the repo
    exactly as it found it, including the source.
    """
    if not writing_run:
        return ("retire_source_not_writing", (
            "`--retire-source` on a run that writes no successor state. "
            "Deleting the source would leave the repo with neither carrier: "
            "the old one gone and the new one never written. `--report-only` "
            "and a `--schema-from` run without `--apply` DESCRIBE; only a run "
            "that produces the successor homes has anything to supersede the "
            "source with."))

    committed = committed_blob(ctx.repo, src_name)
    if committed is None:
        return ("retire_source_uncommitted", (
            f"`--retire-source` over {src_name}, which `git rev-parse "
            f"HEAD:{src_name}` does not resolve — it is untracked, or tracked "
            "and never committed. Every citation this migration writes "
            "resolves through `git cat-file -p <blob>`, and a blob that is in "
            "no commit is gone with the file: the deletion would take the "
            "bodies with it and leave pointers to nothing. Commit the carrier "
            "first, then retire it."))
    if committed != src_blob:
        return ("retire_source_uncommitted", (
            f"`--retire-source` over {src_name}, whose working-tree content is "
            f"NOT what is committed: `HEAD:{src_name}` is blob {committed}, "
            f"this run read blob {src_blob}. The citations would be pinned to "
            "the bytes read here, and those bytes exist only in the file that "
            "is about to be deleted. A committed file and a committed CONTENT "
            "are different facts, and only the second one survives the "
            "unlink."))

    laws_rel = ctx.declaration.get("laws")
    if not isinstance(laws_rel, str) or not laws_rel.strip():
        return ("retire_source_laws_absent", (
            "`--retire-source` in a repo whose declaration names no `laws` "
            "file. The deletion record's home is the declared laws file — "
            "never a filename this tool picks — and with none declared there "
            "is nowhere to write the record that justifies the deletion. A "
            "deletion with no record is exactly the state this whole stage "
            "exists to stop happening by accident."))
    # THE DECLARATION'S OWN CHECK, not a second resolver beside it. It answers
    # into a `Result`, so one is handed to it and read back — a reimplemented
    # `path.is_file()` here would be the second body that diverges the day the
    # declaration's own rule about untracked laws files changes.
    res = decl.Result(exits.CLEAN)
    decl.check_laws_present(ctx.repo, laws_rel.strip(), res)
    if res.unverified or res.findings:
        return ("retire_source_laws_absent", (
            f"`--retire-source` in a repo whose declared laws file "
            f"{laws_rel.strip()!r} could not be read: "
            + " ".join(list(res.unverified)
                       + [f.message for f in res.findings])
            + " The deletion record has nowhere to go, so the deletion does "
              "not happen."))

    loose = unpinned_anchors(items_text, src_name)
    if loose:
        shown = "; ".join(f"line {n}: {tok}" for n, tok in loose[:5])
        return ("retire_source_unpinned_anchor", (
            f"`--retire-source` over {src_name} while "
            f"{len(loose)} anchor(s) in {_rel(ctx.repo, ctx.items_path)} name "
            f"it with no `{BLOB_PIN.strip()} <sha>` pin — {shown}"
            + (" …" if len(loose) > 5 else "")
            + f". A bare `{src_name}:<line>` resolves against whatever the "
              "file holds, so once the file is gone it resolves against "
              "nothing at all — and nothing FAILS, which is why it has to be "
              "refused here rather than found later. The ordinary cause is a "
              "`--merge` into a carrier an earlier build wrote: those anchors "
              "predate the pin and are not this run's to rewrite."))
    return (None, "")


def deletion_row_present(laws_text: str, src_name: str, blob: str) -> bool:
    """True when ONE line of the laws file is the record's own table row for
    this path at this blob (lc-214).

    A ROW MATCH, not two independent substring hits: "this path occurs
    somewhere" and "this blob occurs somewhere" are satisfied by an earlier
    deletion of the same path plus any other mention of the blob, and the
    irreversible unlink then ran with no record of THIS deletion. The row is
    compared whole, as a parsed line, not searched for inside the file.
    """
    row = f"| `{src_name}` | `{blob}` |"
    return any(ln.strip() == row for ln in laws_text.split("\n"))


def dispose_source(disposition: str, src: Path, src_name: str,
                   bannered: bytes, banner_what: str, laws_rel: str,
                   record: str, blob: str, ctx) -> tuple:
    """`(code, line)` — what happened to the SOURCE, and the line that says so.

    IT RUNS AFTER THE SUCCESSOR HOMES AND BEFORE THE REPORT, which is the only
    window where both facts are true: the successor exists, so the source is
    genuinely superseded; and the report has not been rendered, so it can
    record which disposition happened rather than predicting one.

    IT RETURNS ITS LINE RATHER THAN PRINTING IT. The caller owns the order of
    its own output, and a stage that printed would put its verdict above the
    header line that introduces it — the one place a reader stops.
    """
    if disposition == DISPOSED_UNTOUCHED:
        return exits.CLEAN, (
            f"    DISPOSITION (lc-86):      {DISPOSED_UNTOUCHED} — "
            + (banner_what or
               f"this run writes no successor state, so {src_name} is not "
               "touched at all. A source superseded by nothing is not "
               "superseded."))

    if disposition == DISPOSED_FROZEN:
        try:
            src.write_bytes(bannered)
        except OSError as exc:
            return exits.COULD_NOT_VERIFY, (
                f"COULD NOT VERIFY: the successor homes are written but "
                f"{src_name} could not be frozen ({exc!r}). This repo is now "
                "MID-DISPOSITION: the carrier still reads as live, and the "
                "citations just written are pinned to bytes that are not on "
                "disk.")
        return exits.CLEAN, (
            f"    DISPOSITION (lc-86):      {DISPOSED_FROZEN} — {src_name} "
            f"carries the freeze banner in its head: {banner_what}. The "
            "citations were computed over the BANNERED file, so their line "
            "numbers and their blob pin both describe the bytes now on disk.")

    # DELETED. THE RECORD IS WRITTEN BEFORE THE UNLINK, and the order is the
    # decision: a record that fails leaves the file present and recoverable,
    # while an unlink that succeeded before a failing record would leave the
    # undocumented deletion this whole stage exists to prevent.
    laws_path = ctx.repo / laws_rel
    try:
        laws_old = laws_path.read_text(encoding="utf-8")
        # THE RECORD IS KEYED ON PATH AND BLOB, so writing it twice does not
        # duplicate it. A re-created carrier is a DIFFERENT deletion and earns
        # its own record: the dotfiles precedent is exact — "the exemption
        # spends itself on the one content it names; a re-created carrier has
        # a different blob". A record already naming THIS path at THIS blob is
        # the same fact, and two bodies for one fact diverge.
        already = deletion_row_present(laws_old, src_name, blob)
        if not already:
            laws_path.write_text(laws_old.rstrip("\n") + "\n" + record,
                                 encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return exits.COULD_NOT_VERIFY, (
            f"COULD NOT VERIFY: the deletion record could not be written to "
            f"{laws_rel} ({exc!r}). {src_name} is STILL PRESENT — the record "
            "is written first precisely so that this order holds.")
    try:
        src.unlink()
    except OSError as exc:
        return exits.COULD_NOT_VERIFY, (
            f"COULD NOT VERIFY: {laws_rel} now carries the deletion record but "
            f"{src_name} could not be deleted ({exc!r}). The record claims a "
            "deletion that did not happen; remove the file by hand, or revert "
            "the record.")
    recorded = (f"the deletion record is appended to {laws_rel}"
                if not already else
                f"{laws_rel} ALREADY held the record row for this path at "
                "this blob, so nothing was appended")
    return exits.CLEAN, (
        f"    DISPOSITION (lc-86):      {DISPOSED_DELETED} — {src_name} is "
        f"UNLINKED and {recorded}. The "
        "file is deleted in the WORKING TREE and is NOT staged or committed: "
        "committing is the caller's act here, as it is for every other file "
        "this tool writes.")


#: The opening of every report `render_report` writes — ONE spelling, shared
#: by the writer and by `live_carrier_readers`, which recognises an EARLIER
#: run's report by it whatever path that run was given (lc-319).
REPORT_TITLE_PREFIX = "# Migration report — "


def _is_migration_report(repo: Path, rel: str) -> bool:
    """Is the tracked file `rel` a report an earlier run of this tool wrote?

    Decided by the file's FIRST LINE, not by its path: the report path is a
    flag, so an earlier run's report sits wherever its caller put it. An
    unreadable file is NOT excluded — it stays a candidate reader, because
    dropping what could not be read would turn a failure into an absence.
    """
    try:
        with open(repo / rel, encoding="utf-8") as fh:
            return fh.readline().startswith(REPORT_TITLE_PREFIX)
    except (OSError, UnicodeDecodeError):
        return False


def live_carrier_readers(repo: Path, names, excluded) -> tuple:
    """`({path: first matched line}, why-unverified)` — TRACKED files that
    still name the old carriers, each with the line that names one.

    TRACKED IS THE POPULATION (§3.1b): `git grep` searches exactly the files
    git tracks, and a reader nobody tracks is not a consumer the migration
    broke. `-F` is not a detail — the basenames carry a `.`, and under a
    regex `BACKLOG.md` would also match `BACKLOGxmd`, which is a prefix match
    in an equality's costume. `-I` drops binary files, whose byte-level match
    is not a reader in any sense a human could act on.

    THE EXCLUSIONS ARE WHAT KEEP THIS FROM FIRING IN EVERY REPO IT RUNS IN.
    The source carrier names itself in its own record tails, every migrated
    item's `evidence` names it, and the report names it throughout — so a
    detector without them would book a residue item for the migration's own
    output, forever, in a repo with no real consumer at all.

    THE THIRD ANSWER IS KEPT. `git grep` exits 1 for "no match" and ≥2 for a
    real failure, and folding those together would turn an unrunnable git
    into a clean repo — a zero shaped exactly like an absence.
    """
    basenames = [Path(name).name for name in names]
    patterns = []
    for base in basenames:
        patterns += ["-e", base]
    if not patterns:
        return {}, "no source carrier name to search for"
    try:
        p = subprocess.run(
            ["git", "-C", str(repo), "grep", "-z", "-n", "-I", "-F",
             *patterns],
            capture_output=True, text=True)
    except OSError as exc:
        return {}, f"`git grep` could not be run ({exc!r})"
    if p.returncode not in (0, 1):
        return {}, (f"`git grep` exited {p.returncode}: "
                    f"{p.stderr.strip()[:200]!r}")
    # lc-83: the -F candidate is only a CANDIDATE. A match counts when the
    # basename stands as a whole path component: no name character on its
    # left (`FEATURE-BACKLOG.md`, `MY_BACKLOG.md`) and none on its right
    # (`BACKLOG.md.bak`, `BACKLOG.mdx`).
    whole = re.compile(
        r"(?<![\w.-])(?:" + "|".join(re.escape(b) for b in basenames)
        + r")(?![\w-]|\.\w)")
    hits = {}
    for rec in p.stdout.split("\n"):
        parts = rec.split("\0", 2)
        if len(parts) != 3 or parts[0] in excluded or parts[0] in hits:
            continue
        if whole.search(parts[2]) and not _is_migration_report(repo, parts[0]):
            hits[parts[0]] = (f"line {parts[1]}: "
                              f"{parts[2].strip()[:160]}")
    return hits, ""


#: The residue item's own identity (lc-71): the carrier label its requirement
#: names. Parsed back out of the SLOT with a full match, never searched for as
#: a substring of the rendered file.
_RESIDUE_REQUIREMENT = re.compile(
    r"^\d+ tracked file\(s\) still name the migrated carrier\(s\) "
    r"(?P<label>.+?)\. A consumer left pointing at a carrier ")


def residue_already_booked(src_label: str, *parsed) -> bool:
    """True when a body in either home is already THIS label's residue item.

    A re-run of the same merge reads the same carrier names, so its residue
    item has the same identity as the one a previous run booked; the generated
    block is not source-derived, so `duplicate_bodies` (which reads source
    headlines) never sees it.
    """
    for p in parsed:
        if p is None:
            continue
        for it in p.items:
            m = _RESIDUE_REQUIREMENT.match(
                (it.slots.get("requirement", "") or "").strip())
            if m and m.group("label") == src_label:
                return True
    return False


def residue_blocks(readers, src_label: str, ident: str) -> list:
    """The residue item, or NOTHING when there are no readers.

    A repo with no live readers has no residue, and an item saying "none"
    would be a permanent parked lie sitting on every banner. So the zero is
    stated in the REPORT, where a reader can see it was checked, and not in
    the carrier, where it would be work that does not exist.

    EVERY SLOT IS REAL TEXT. `UNKNOWN` is the migration's transitional marker
    for slots nobody ever wrote, and this item is tool-generated rather than
    migrated: `item ready` refuses an UNKNOWN slot, so an UNKNOWN here would
    park the item behind a re-grade nobody can perform.
    """
    if not readers:
        return []
    shown = ", ".join(readers)
    blocked = _ledger_storable(f"decision {RESIDUE_DECISION}")
    return [items_mod.render_block(ident, {
        "grade": "PARKED",
        "requirement": (
            f"{len(readers)} tracked file(s) still name the migrated "
            f"carrier(s) {src_label}. A consumer left pointing at a carrier "
            "nobody writes any more reads as current until someone notices, "
            "and nobody is scheduled to — record: the migration report"),
        # §3.1b: the plugin-reserved meta-goal. Self-work advances no DOMAIN
        # goal, so without it this item could not be booked in any repo.
        "goal": decl.RESERVED_GOAL,
        # The slot's own definition is "the paths the realizing change lands
        # in", and here that is exactly the reader set — one variable, so the
        # two slots cannot drift apart.
        "write-set": shown,
        "done-criterion": (
            f"no tracked file outside the migration's own outputs names "
            f"{src_label}, or each remaining one is recorded as a declared "
            "exemption"),
        "evidence": f"tracked files naming {src_label} at migration time: "
                    + "; ".join(f"{path} ({readers[path]})"
                                for path in readers),
        "blocked-by": blocked,
    })]


# --- MERGE: a second carrier into a populated one (lc-17) --------------------
#
# A merge is a SECOND INVOCATION, one `--from` and one `--from-done` per run,
# so every source carries its own closure file by construction and no shared
# form is needed. What the mode changes is the WRITE: the successor homes are
# appended to rather than produced, existing entries are neither touched nor
# renumbered, and the ids come from the carrier's own id space.

#: The tail `build_items` appends to every migrated requirement. Anchored on
#: the LINE END, never matched as a substring: the title is `.*` and greedy, so
#: an entry whose own headline contains the phrase still resolves against the
#: LAST tail rather than the first, and a requirement written by something
#: other than this migration simply does not match and is its own title.
#:
#: THE BLOB PIN IS OPTIONAL HERE AND REQUIRED NOWHERE ELSE (lc-86), and this
#: is the dependent that would have broken in SILENCE. The pin lengthened the
#: tail, and this pattern ends at the line number — so without the group below
#: a requirement this build writes stops matching, `requirement_title` returns
#: the whole rendered value instead of the headline, and `duplicate_bodies`
#: compares a title against a title-plus-tail and finds nothing. Nothing
#: fails: `merge_duplicate_body` simply stops firing on every carrier the new
#: build wrote, which is a refusal going quiet rather than a check going red.
#: Optional rather than mandatory because carriers written by every earlier
#: build carry the UNPINNED tail and their titles must keep parsing.
_REQUIREMENT_RECORD_TAIL = re.compile(
    rf"^(?P<title>.*) — record: \S+:\d+(?:{_PINNED_TAIL})?$")


def requirement_title(value: str) -> str:
    """The entry HEADLINE inside a requirement slot.

    A PARSE, not a strip. The comparison a duplicate check makes is between
    two titles, and reaching one of them by chopping a rendered string at the
    first delimiter it happens to contain is a prefix match wearing an
    equality's costume. A requirement with no record tail — one an `item add`
    wrote — is a title in whole, which is the honest reading rather than a
    fallback.
    """
    m = _REQUIREMENT_RECORD_TAIL.match((value or "").strip())
    return m.group("title").strip() if m else (value or "").strip()


def existing_titles(*parsed) -> dict:
    """`{title: ident}` over every live and closed body already in the homes.

    BOTH HOMES, and the closed one is not the afterthought: a body that
    already CLOSED being merged back in as open work is this repo's recurring
    silent defect — the entry lands looking exactly like work nobody has
    started, and the closure that answered it is one file away.
    """
    out = {}
    for p in parsed:
        if p is None:
            continue
        for it in p.items:
            title = requirement_title(it.slots.get("requirement", ""))
            if title:
                out.setdefault(title, it.ident)
    return out


def duplicate_bodies(entries, known: dict) -> list:
    """`[(entry, colliding-ident)]` — incoming entries already in the homes.

    Compared on the entry's own UNCAPPED headline against the titles read back
    out of the carrier, by equality over parsed slot values rather than by a
    substring test over the rendered file.
    """
    out = []
    for e in entries:
        if e.grade is None:
            continue
        ident = known.get(headline_of(e))
        if ident is not None:
            out.append((e, ident))
    return out


def duplicate_source_bodies(entries) -> list:
    """`[(later-entry, first-entry)]` for repeated incoming headlines.

    The source is its own comparison set.  Re-imports are omitted because
    their matching provenance says they will not be appended by this run.
    """
    known = {}
    out = []
    for e in entries:
        if e.grade is None or e.reimported_as is not None:
            continue
        first = known.get(headline_of(e))
        if first is not None:
            out.append((e, first))
        else:
            known[headline_of(e)] = e
    return out


#: ONE PROVENANCE TOKEN, the exact shape `build_items` writes into the
#: `evidence` slot — `{source}:{line}-{end}`. Matched with `fullmatch` against
#: a WHOLE token rather than searched for inside a line: `BACKLOG.md:23-4` is
#: a prefix of `BACKLOG.md:23-46`, so a substring test here would be a prefix
#: match wearing an equality's costume and would claim a re-import of an entry
#: nobody migrated.
_PROVENANCE_TOKEN = re.compile(r"(?P<src>\S+):(?P<line>\d+)-(?P<end>\d+)")

#: What a token may be wrapped in where the provenance is quoted inside prose
#: rather than standing alone as a slot value. Stripped from both ends before
#: the fullmatch; the pattern itself ends in a digit, so no stripped character
#: can be part of a real token.
_TOKEN_WRAPPERS = "\"'`(),;[]<>“”‘’"


def provenance_index(*texts) -> dict:
    """`{(source, line, end): ident}` over the successor homes' RAW BLOCKS.

    THE RAW BLOCK, NEVER THE AMENDMENT-RESOLVED SLOT (lc-73), and that is the
    whole point of this function rather than a detail of it. `items.parse`
    puts the value IN FORCE into `slots`, so an `amended-evidence` line written
    months later REPLACES the provenance a migration recorded — and the anchor
    would then decay for the one reason that has nothing to do with the work:
    somebody amended a slot. Amendment lines are APPENDED and the base line
    survives, so the raw body is the immutable record and the resolved slot is
    not. Measured at statiker: five of twenty anchors are invisible in the
    resolved slot and all twenty are intact in the raw block.

    THE HEAD IS OUT OF SCOPE, THE ARCHIVE IS NOT — and this paragraph said it
    was until lc-92 measured it. Attribution opens at a BLOCK heading and
    closes at any other `##` line, so `## Archive (pre-migration)` does close
    it: `grammar.BLOCK_HEADING` is `^##\\s+(\\S+)\\s*$` and a multi-word
    heading does not match. But ANY ONE-WORD `## ` heading RE-OPENS it, and
    the archive holds source carriers VERBATIM — a carrier's own `## Done`
    section is the ordinary shape, and `grammar.heading_ident("## Done")`
    returns the pseudo-ident `Done`. Everything after it in the archive,
    including each closure's `<!-- {src}:{line}-{end} — ... -->` marker, is
    then attributed to that pseudo-ident and enters this index. Measured:
    an archive written by a real merge yielded `{("SECOND.md", 6, 7):
    "Done"}`.

    SO A CALLER THAT WANTS ITEM SCOPE CUTS ITS INPUT at
    `items.ARCHIVE_HEADING` before calling — an archive body is not an ITEM.
    `per_source_counts` is that caller and does exactly this (`live_region`,
    below), and since lc-94 so is the RE-IMPORT detector: it once read the
    archive too and skipped a NEW open entry as "already migrated as Done".
    Closures, which live in the archive, are answered by their markers
    (`rearchived_closures`). The assurance this paragraph used to give was wider than the
    predicate that backs it, which is what made it worth nobody's second
    look.

    FIRST WRITER WINS on a repeated token: the index answers "is this already
    present", and a second id carrying the same provenance is a DUPLICATE-ID
    question that belongs to the carrier's own shape check, not here.
    """
    out = {}
    for src, line, end, _blob, ident in provenance_records(*texts):
        out.setdefault((src, line, end), ident)
    return out


def provenance_records(*texts) -> list:
    """`[(source, line, end, blob-or-None, ident)]` over the same raw blocks
    `provenance_index` reads, one record per provenance token, in order.

    The scanner `provenance_index` is derived from (lc-114). A token written
    by a build that pins (`{src}:{line}-{end} at blob <sha>`) carries the
    IMMUTABLE half of the anchor; `blob` is that sha, or None for a legacy
    unpinned token. The pin is read off the three tokens that follow the
    range, matched whole, never searched for as a substring.
    """
    out = []
    for text in texts:
        if not text:
            continue
        ident = None
        for raw in text.split("\n"):
            if grammar.ends_block(raw):
                ident = grammar.heading_ident(raw)
                continue
            if ident is None:
                continue
            toks = raw.split()
            for i, tok in enumerate(toks):
                m = _PROVENANCE_TOKEN.fullmatch(tok.strip(_TOKEN_WRAPPERS))
                if m is None:
                    continue
                blob = None
                if (i + 3 < len(toks) and toks[i + 1] == "at"
                        and toks[i + 2] == "blob"):
                    pin = re.fullmatch(
                        r"[0-9a-f]{40}", toks[i + 3].strip(_TOKEN_WRAPPERS))
                    blob = pin.group(0) if pin else None
                out.append((m.group("src"), int(m.group("line")),
                            int(m.group("end")), blob, ident))
    return out


def reimported_bodies(entries, src_name: str, records: list,
                      src_text: str, read_blob) -> tuple:
    """`([(entry, colliding-ident)], [unverifiable-record])` — entries this
    migration itself produced.

    RE-IMPORT IS A PROVENANCE QUESTION, NOT A HEADLINE ONE (lc-73). The
    headline detector beside this one asks whether two bodies share a title,
    which decays the day anybody edits a requirement: at statiker it saw 20
    re-imports at one commit and 17 at the next, the three that left having
    gained an `amended-requirement` and nothing else. The provenance a
    migration WROTE cannot decay that way, so it is what the same-work
    question is asked against.

    THE ANCHOR IS THE PINNED BLOB, NOT THE LINE NUMBERS (lc-114). The
    `(source, line, end)` triple moves whenever anybody edits above the entry,
    and a lookup keyed on it then misses a legitimate re-merge; the blob the
    same record pins is immutable. So each record of this source resolves its
    pinned blob through `read_blob(sha)` (text, or None), and its body --
    the lines `line..end` of THAT blob -- is compared with the body of each
    fresh entry's own lines. Three answers: (1) the pin resolves -> match or
    no match by body; (2) no match -> the entry stays unmatched and the
    headline refusal stands; (3) a record is UNPINNED or its pin does not
    resolve -> it is returned in the second list and NEVER read through the
    line numbers, because that fall-back would restore the old behaviour
    while reading as a fix. The list is returned only while a fresh entry is
    still unmatched: with every entry matched there is nothing left the
    unreadable record could have decided.

    EACH RECORD ANSWERS ONCE. A pasted copy of a migrated body is a second
    body, so it does not ride the first one's record.

    THE POPULATION IS `duplicate_bodies`', to the entry: the grade-None skip
    is the same skip, because a closure is archived verbatim rather than
    written as an item and has no item body to collide with.
    """
    fresh_lines = src_text.split("\n")

    def body(lines, line, end):
        return "\n".join(lines[line - 1:end]).strip()

    resolved, unverifiable, cache = [], [], {}
    for r in records:
        if r[0] != src_name:
            continue
        if r[3] is None:
            unverifiable.append(r)
            continue
        if r[3] not in cache:
            cache[r[3]] = read_blob(r[3])
        text = cache[r[3]]
        if text is None:
            unverifiable.append(r)
            continue
        resolved.append((r, body(text.split("\n"), r[1], r[2])))
    used, out = set(), []
    for e in entries:
        if e.grade is None:
            continue
        fresh = body(fresh_lines, e.line, e.end_line)
        if not fresh:
            continue
        for i, (r, old) in enumerate(resolved):
            if i not in used and old == fresh:
                used.add(i)
                out.append((e, r[4]))
                break
    matched = {id(e) for e, _ in out}
    open_left = any(e.grade is not None and id(e) not in matched
                    for e in entries)
    return out, (unverifiable if open_left else [])


def pinned_blob_reader(repo: Path, on_disk: dict):
    """`read_blob(sha)` -> text or None. A blob whose bytes are on disk right
    now (`on_disk`: sha -> text) is answered from there, because an anchor
    pinned to the file this very run froze is not in any object database
    until somebody commits it; every other sha is asked of git."""
    def read_blob(sha: str):
        if sha in on_disk:
            return on_disk[sha]
        try:
            p = subprocess.run(
                ["git", "-C", str(repo), "cat-file", "blob", sha],
                capture_output=True)
        except OSError:
            return None
        if p.returncode != 0:
            return None
        try:
            return p.stdout.decode("utf-8")
        except UnicodeDecodeError:
            return None
    return read_blob


def _closure_marker(src_name: str) -> "re.Pattern":
    """The comment `closure_bodies` writes above each archived closure, for
    ONE source. Anchored at the line start and on the dash the writer puts
    after the range: a body that merely quotes a range is not a marker."""
    return re.compile(
        rf"^<!-- {re.escape(src_name)}:(?P<line>\d+)-(?P<end>\d+) — ",
        re.MULTILINE)


#: What a closure this migration already archived is "migrated as". A closure
#: has no id in the successor — its body is held verbatim under a marker — so
#: the fourth column names the place rather than inventing an identifier.
ARCHIVED_CLOSURE = "a closure in the {done_home} archive"


def rearchived_closures(entries, src_name: str, done_home_text: str) -> list:
    """`[entry]` — closures whose own marker the done home already carries.

    THE CLOSURE HALF OF `reimported_bodies` (lc-309), which skips a closure by
    design: that function asks the successor BLOCKS, and a closure is archived
    verbatim and has none. Its record is the per-closure marker, so the same
    question — "is this migration's own output coming back?" — is asked of
    the markers, keyed on the same `(source, line, end)` the open half uses.
    Without it a second `--merge` appended every in-carrier closure again and
    then failed its own per-source arithmetic, two markers against one entry.

    PER CLOSURE, never per source: a marker that is missing gets its body
    back and the recognised ones are left alone.
    """
    present = {(int(m.group("line")), int(m.group("end")))
               for m in _closure_marker(src_name).finditer(done_home_text)}
    return [e for e in entries
            if e.closure and (e.line, e.end_line) in present]


def bump_head(text: str, key: str, delta: int):
    """`(text, ok)` — add `delta` to one head integer, head region only.

    The same shape `verbs._append_item` uses for `added:`, and for the same
    reason: a write that put bodies in a home without moving the identity's
    right-hand side would leave conservation reporting a short carrier
    forever, and the number it reported would be correct.
    """
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if grammar.starts_section(ln):
            break
        if grammar.is_slot(ln, key):
            try:
                n = int(ln.split(":", 1)[1].strip())
            except ValueError:
                return text, False
            lines[i] = grammar.render_slot(key, n + delta)
            return "\n".join(lines), True
    return text, False


def append_blocks(text: str, blocks: list) -> str:
    """Append rendered blocks to a carrier's LIVE region.

    Before the archive heading where there is one: everything from that line
    on is held verbatim, and a block appended past it would be a live body
    inside a region whose whole contract is that nothing edits it.
    """
    body = "\n".join(blocks)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if ln.strip() == items_mod.ARCHIVE_HEADING:
            head = "\n".join(lines[:i]).rstrip("\n")
            return head + "\n\n" + body + "\n" + "\n".join(lines[i:])
    return text.rstrip("\n") + "\n\n" + body


def live_region(text: str) -> str:
    """Everything BEFORE the archive heading — the same cut `append_blocks`
    makes, and `items._append_to_block` and `items.replace_body` before it.

    A FOURTH CALLER OF AN EXISTING CUT, not a new concept (lc-92). It exists
    because `provenance_index` does NOT stop at the archive on its own — see
    the correction in its docstring — so a caller asking an ITEM question
    scopes its input here rather than asking that function to change what it
    computes for the re-import detector.
    """
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if ln.strip() == items_mod.ARCHIVE_HEADING:
            return "\n".join(lines[:i])
    return text


def per_source_counts(items_text: str, done_text: str, src_name: str) -> tuple:
    """`(items, closures)` for one source, RE-READ from what is on disk.

    DERIVED INDEPENDENTLY OF THE WRITING LOOP, which is law 22's second half:
    a figure the emitting loop hands the checker is exact by construction and
    proves nothing about the write. These two are read back out of the
    artifacts — the successor blocks' own RAW provenance and the archive's
    per-closure comment markers — exactly as `items.conservation` re-parses
    the files rather than trusting the verb that wrote them.

    THE RAW BLOCK, AND BOTH HOMES (lc-92). The items figure is
    `provenance_index`'s — the same record the re-import DETECTOR reads — and
    for the two reasons lc-73 gave there, which this function inherited
    without following: `items.parse` puts the value IN FORCE into `slots`, so
    an `amended-evidence` line written months later hides the provenance a
    migration recorded; and a body that has since been CLOSED lives in the
    done home, which a live-carrier-only reading never opens. Measured at
    statiker: 5 of 20 anchors invisible in the resolved slot, and 13 of the 20
    sitting in `ITEMS-DONE.md`. The general form, which is why this is an
    item and not a note: when a detector's anchor is corrected, every OTHER
    reader of the same record inherits the old defect.

    TWO NOTIONS, NAMED. The closure figure counts MARKERS, one per routed
    closure body; `items.archive_entries` counts `- ` lines and is the notion
    the conservation identity uses. They answer different questions over the
    same bytes and are never added together.

    AND THE TWO FIGURES STAY DISJOINT BY CONSTRUCTION, which is what keeps a
    closure from being counted twice now that the items figure opens the done
    home at all: `provenance_index` attributes only what follows a BLOCK
    heading, and `## Archive (pre-migration)` is not one, so the verbatim
    archive bodies — which quote the very line ranges this count is keyed
    on — never enter it.
    """
    marker = _closure_marker(src_name)
    n_items = sum(1 for src, _line, _end
                  in provenance_index(live_region(items_text),
                                      live_region(done_text))
                  if src == src_name)
    return n_items, len(marker.findall(done_text))


#: What separates the two archive regions in the done home. A COMMENT rather
#: than a heading: the archive is held verbatim and not shape-checked, and a
#: second `## …` line inside it would read as a block heading to anything that
#: later learns to parse the region.
CLOSURE_REGION_NOTE = (
    "<!-- CLOSURES READ FROM THE `--from` CARRIER ITSELF (lc-18/lc-19). The\n"
    "     design modelled closures as a separate `--from-done` FILE; a real\n"
    "     carrier states them in its own `## Done` section or with a closure\n"
    "     grade word. These bodies are VERBATIM from the source, at the line\n"
    "     ranges named beside each one, and they are archived rather than\n"
    "     written as items: a closure that migrates back as open work is the\n"
    "     one migration defect that is silent. -->")


def closure_bodies(entries, src_text: str, src_name: str) -> str:
    """The VERBATIM source bodies of every closure found in the `--from`
    carrier, as one archive region.

    VERBATIM AND LINE-RANGED, never re-rendered. A closure's body is the
    author's own record of what closed and why; re-rendering it into slots
    would be a paraphrase of a body nobody is going to read twice, and the
    line range is what lets a reader go back to the source that is still
    there (this is a DRY RUN and the old carrier is not touched).
    """
    if not entries:
        return ""
    lines = src_text.split("\n")
    out = ["", CLOSURE_REGION_NOTE, ""]
    for e in entries:
        out.append(f"<!-- {src_name}:{e.line}-{e.end_line} — {e.rule} -->")
        out.extend(lines[e.line - 1:e.end_line])
        out.append("")
    return "\n".join(out)


def blob_sha(data: bytes) -> str:
    """The GIT BLOB sha1 of `data` — the same name git gives the same bytes.

    Git's own definition, not a hash of our own invention (cf-324): a sha
    printed in a report is only useful if the operator can reproduce it, and
    `git hash-object <file>` is what they will run. The header and the NUL
    are part of that definition; a bare `sha1(data)` would be a hash of
    another kind compared against this one.
    """
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


#: The blob lines this build writes into a report header, and reads back out
#: of one on a re-run. At column zero and machine-readable on purpose: a
#: pointer a later run must RESOLVE cannot live inside a sentence.
#:
#: THE PATH IS INSIDE THE PATTERN (lc-17 §F), and before this it was not. The
#: writer has appended `  (<path>)` since the line existed — one commit ever
#: wrote it and it wrote both halves together (`git log -S 'source-blob: '` →
#: f3f7517 alone) — but the pattern stopped at the sha, so the association was
#: on the page and nowhere in the code. `source_moved` then took the FIRST
#: recorded line and measured EVERY source against it: a merge's second source
#: compared its own bytes to the first source's recorded sha, which is a hash
#: of one file held against the hash of another. The path is group 2 and the
#: sha stays group 1, so a reader resolving the sha is unaffected.
_RECORDED_SOURCE_BLOB = re.compile(
    r"^source-blob:\s*([0-9a-f]{40})\s*\(([^)\n]*)\)\s*$", re.MULTILINE)
_RECORDED_DONE_BLOB = re.compile(
    r"^done-blob:\s*([0-9a-f]{40}|NONE)\s*\(([^)\n]*)\)\s*$", re.MULTILINE)


def recorded_blobs(prior_report: str) -> tuple:
    """`({path: sha}, {path: sha})` — source blobs and done blobs a prior
    report records, KEYED ON THE PATH each was read from.

    The dicts are how a merge stays pinned per source: run 2 reads run 1's
    record for the OTHER carrier, refuses only for the carrier that moved, and
    carries the untouched records forward into the report it rewrites. Without
    the carry-forward the pin would survive exactly one run — the regenerated
    report would drop every source but the current one, and the next run over
    the first source would read its own absence as a first migration.
    """
    src = {m.group(2).strip(): m.group(1)
           for m in _RECORDED_SOURCE_BLOB.finditer(prior_report)}
    done = {m.group(2).strip(): m.group(1)
            for m in _RECORDED_DONE_BLOB.finditer(prior_report)}
    return src, done


def source_moved(prior_report: str, src_blob: str, done_blob: str,
                 src_name: str, done_name: str):
    """`(what, recorded, now)` for the source whose blob has MOVED, or None —
    cf-324, PER SOURCE since lc-17 §F.

    A report with NO recorded blob FOR THIS SOURCE is not a mismatch, and the
    two reasons it can be absent are both first migrations rather than
    failures: the report predates this check entirely, or it records other
    carriers and has never seen this one. Treating either as a moved source
    would refuse every repo whose report was written by the last version, and
    would make a second carrier's merge impossible by construction.
    """
    src_rec, done_rec = recorded_blobs(prior_report)
    for label, rec, name, now in (
            ("the source carrier", src_rec, src_name, src_blob),
            ("the source closure home", done_rec, done_name, done_blob)):
        was = rec.get(name)
        if was is not None and was != now:
            return label, was, now
    return None


# --- the SCHEMA path (§3.8c, law 25) ------------------------------------------
#
# TWO MODES, TWO SPELLINGS, and the separation is the rule rather than a
# preference: `--from <path>` is the CARRIER source and `--schema-from <n>` is
# the SCHEMA path. A flag that meant a path in one invocation and a version in
# another is the shape where a caller's habit silently answers a different
# question.

def _growth_from_bound(value: str):
    """`(growth-value, why)` or `(None, why-not)` for one old `bound` string.

    THE THREE MODES ARE A CLOSED VOCABULARY and a COUNT is not one of them —
    R22 withdrew caps outright, so a `bound` that names a number has no
    mechanical successor and the repo must choose one. Guessing here would
    write a growth mode nobody decided, and it would read afterwards exactly
    like a decision.
    """
    v = str(value or "").strip()
    low = v.lower()
    for mode in decl.GROWTH_MODES:
        if low.startswith(mode):
            return v, f"already in the growth vocabulary ({mode})"
    if low.startswith("unbounded"):
        rest = v[len("unbounded"):].lstrip(" ,:—-")
        rest = rest[len("declared why:"):].strip() if \
            rest.lower().startswith("declared why:") else rest
        if len(rest) < 8:
            return None, ("`unbounded` with no declared reason — the word "
                          "carries the obligation and the reason is the repo's")
        return f"unbounded-with-reason — {rest}", \
            "`unbounded, declared why: …` -> `unbounded-with-reason — …`"
    if low.startswith("compact"):
        return f"compacted — {v}", "`compact…` -> `compacted`"
    return None, (f"{v[:60]!r} names a COUNT or a SIZE, and R22 withdrew caps: "
                  f"a size is not a growth control. The repo chooses one of "
                  f"{', '.join(decl.GROWTH_MODES)}")


def _trigger_from_writer(writer):
    """`(trigger, why)` — lc-168's seventh stage, DERIVED or refused.

    NOTHING IS GUESSED HERE EITHER, and the bar is higher than it looks. A
    trigger is derivable only where the writer names EXACTLY ONE verb and
    nothing else: then the write fires because that verb ran, and the stage
    states a fact already in the declaration rather than a new decision.

    Everything else is UNCLASSIFIED, including two shapes that look
    derivable and are not:

      * SEVERAL verbs — `items` is written by `item add`, `item park` and
        `item close`, and which of them is "when the write fires" is a
        reading of the kind, not arithmetic over the list. Picking the first
        would be a design decision taken by a migration.
      * a verb MIXED with `session` — the kind has a button AND a path that
        bypasses it, and whether the trigger is the button or the judgment is
        exactly the question this stage was added to make someone answer.

    A `writer: session` kind derives nothing by construction: it is the
    seventeen-kind population lc-168 exists to make countable, and the reason
    it has no button is a sentence only a person can write.
    """
    values = writer if isinstance(writer, list) else \
        ([writer] if isinstance(writer, str) else [])
    parsed = list(decl.parse_refs(values))
    verbs = [t for typ, t in parsed if typ == "verb"]
    # NAME THE TYPE, NOT THE TARGET. `parse_refs` returns ("session", "") —
    # the type carries the name and the target is empty — so joining targets
    # here rendered "mixes a verb with , so this kind…", a sentence with a
    # hole where its subject belongs. Caught in the first real dry run, which
    # is the only place this string is ever read.
    others = [typ or t for typ, t in parsed if typ != "verb"]

    if len(verbs) == 1 and not others:
        return (f"verb {verbs[0]}",
                f"the writer names exactly one verb, so the write fires "
                f"because `{verbs[0]}` ran — the trigger was already implicit "
                f"in the declaration and this states it")
    if len(verbs) > 1:
        return (None,
                f"the writer names {len(verbs)} verbs "
                f"({', '.join(verbs[:4])}) and which one is WHEN THE WRITE "
                f"FIRES is a reading of this kind, not arithmetic over the "
                f"list. Declare it: `verb <name>`, or `none, declared why: "
                f"<reason>` if the kind genuinely has no single button.")
    if verbs and others:
        return (None,
                f"the writer mixes a verb with {', '.join(others[:3])}, so "
                f"this kind has a button AND a path around it. Whether the "
                f"trigger is the verb or the judgment is the question this "
                f"stage exists to make someone answer.")
    return (None,
            "the writer names no verb, so this kind has no button at all — "
            "the population lc-168 exists to make countable. It declares "
            "`none, declared why: <reason>`, and the reason is a sentence "
            "only a person can write; a migration inventing one would write "
            "a declaration nobody made.")


def _plan_schema(repo, doc, from_n, to_n):
    """`(changes, unclassified)` — what a schema bump would do, per key.

    NOTHING IS GUESSED. A transformation the design states is a CHANGE; one
    that needs a decision the design leaves to the repo is UNCLASSIFIED, and
    an UNCLASSIFIED blocks the apply FOR THIS REPO ONLY (§3.11's own sentence
    about the drift detector's dry run). Reported with the key and the reason,
    never given a plausible value — a guessed value is a design decision taken
    by a migration and invisible afterwards, because it looks exactly like a
    declaration.
    """
    changes = []
    unclassified = []

    if doc.get("schema") != to_n:
        changes.append(("schema", f"{doc.get('schema')} -> {to_n}",
                        "one schema version per repo (§3.8c)"))

    for key, why in decl.RETIRED_KEYS.items():
        if key in doc and key != "bound":
            changes.append((key, "REMOVED", why))

    if "leak-scan" not in doc:
        unclassified.append(
            ("leak-scan",
             "§3.3 enables the source-scope foreign-path class PER REPO by "
             "declaration, and which way it goes is the repo's call — the "
             "corpus-only class is right for a repo whose own prose names "
             "this machine's home and blind in one whose payload is `.md`. "
             "There is no default: refuse-unless-declared is this design's "
             "answer everywhere a public tree is involved."))

    kinds = doc.get("kinds")
    if isinstance(kinds, dict):
        for name, body in kinds.items():
            if not isinstance(body, dict):
                continue
            if "bound" in body:
                new, why = _growth_from_bound(body["bound"])
                if new is None:
                    unclassified.append(
                        (f"kinds.{name}.bound", f"{why}."))
                else:
                    changes.append((f"kinds.{name}.bound -> growth", new[:70],
                                    why))
            if "trigger" not in body:
                derived, why = _trigger_from_writer(body.get("writer"))
                if derived is None:
                    unclassified.append((f"kinds.{name}.trigger", why))
                else:
                    changes.append((f"kinds.{name}.trigger", derived, why))

            for stage in ("reader", "writer"):
                value = body.get(stage)
                values = value if isinstance(value, list) else \
                    ([value] if isinstance(value, str) else [])
                for typ, target in decl.parse_refs(values):
                    if typ is None:
                        unclassified.append(
                            (f"kinds.{name}.{stage}",
                             f"{target[:60]!r} is PROSE, and §3.8c's types are "
                             f"closed. Which type it is — a lane, a verb, a "
                             f"hook, a producer, the session, the operator — "
                             f"is a reading of the repo's own intent and no "
                             f"rule in the design derives it from the "
                             f"sentence."))
    return changes, unclassified


def run_schema(args, out, ctx) -> int:
    """`migrate --schema-from <n>` — DRY RUN unless `--apply` (law 25)."""
    from_n = args.schema_from
    to_n = decl.SCHEMA_FLOOR
    doc = ctx.declaration
    repo = ctx.repo

    out(f"migrate --schema-from {from_n} -> {to_n}   repo: {repo}")
    out("DRY RUN" if not args.apply else "APPLY")
    out("")

    if from_n > to_n:
        out(f"FINDING [schema_above_floor] this repo is being migrated FROM "
            f"{from_n}, which is above this build's {to_n}. A build cannot "
            "migrate a file it cannot read — that is the floor's whole point.")
        return exits.FINDING

    declared = doc.get("schema")
    if declared != from_n:
        out(f"COULD NOT VERIFY: `--schema-from {from_n}` was stated and the "
            f"declaration is stamped {declared!r}. Refusing rather than "
            "reading the file's own number: the flag is the caller's claim "
            "about where this repo is, and a mismatch means one of the two is "
            "wrong — which is exactly what must not be silently resolved.")
        return exits.COULD_NOT_VERIFY

    changes, unclassified = _plan_schema(repo, doc, from_n, to_n)

    carrier_changes = []
    #: WHAT THIS RUN ACTUALLY OPENED, per kind (lc-215) — the closing
    #: sentences below name these rather than saying "every carrier", which
    #: was a claim about a population this loop never enumerated.
    examined = []
    not_examined = []
    for kind, home in decl.carrier_homes(doc).items():
        # A HOME MAY BE A GLOB (lc-242), so the plan is per BODY rather than
        # per home: each body carries its own `schema:` line and the bump has
        # to name every file it would rewrite. Reporting the glob itself
        # would print one line for a change landing in N files, which is the
        # opposite of what a dry run is for.
        paths = decl.carrier_paths(repo, home)
        if "*" in home and not paths:
            continue
        if decl.carrier_absent_by_default(repo, doc, kind, home):
            # A FILE THE REPO NEVER DECLARED (lc-215). This refused the whole
            # migration before any plan printed. The predicate is the
            # checker's own — `check_schema_agreement` asks the same function
            # — so the bump and the check cannot disagree about which
            # carriers a repo has.
            not_examined.append((kind, home))
            continue
        examined.append((kind, home, len(paths)))
        for path in paths:
            n, why = decl.carrier_schema(path)
            where = str(path.relative_to(repo)) \
                if path.is_relative_to(repo) else str(path)
            if n is None:
                out(f"COULD NOT VERIFY: the `{kind}` carrier {where!r} could "
                    f"not be read for its schema line: {why}.")
                return exits.COULD_NOT_VERIFY
            if n != to_n:
                carrier_changes.append((where, n, to_n))

    out(f"declaration changes: {len(changes)}")
    for key, what, why in changes:
        out(f"    {key}: {what}")
        out(f"        rule: {why}")
    out(f"carrier `schema:` lines to bump: {len(carrier_changes)}")
    for home, n, m in carrier_changes:
        out(f"    {home}: {n} -> {m}")

    # THE SCOPE, STATED (lc-215). Everything this command says about
    # "carriers" is about the files named on the next line and no others.
    n_files = sum(n for _kind, _home, n in examined)
    kinds_examined = ", ".join(
        f"{kind} ({home}" + (f": {n} file(s))" if "*" in home else ")")
        for kind, home, n in examined) or "(none)"
    out(f"carriers examined for a `schema:` line: {n_files} file(s) — "
        f"{kinds_examined}")
    for kind, home in not_examined:
        out(f"    not examined: `{kind}` — {home} is this tool's default "
            f"home for it, and this repo declares no `{kind}` kind and has "
            "no file there, so there is no carrier to bump. Declaring the "
            "kind, or creating the file, puts it in the line above.")
    unreached = decl.unreached_schema_carriers(repo, doc)
    if unreached:
        by_kind = {}
        for kind, where, n in unreached:
            by_kind.setdefault(kind, []).append(f"{where} (schema {n})")
        shown = "; ".join(
            f"{kind}: " + ", ".join(files[:3])
            + (f", and {len(files) - 3} more" if len(files) > 3 else "")
            for kind, files in by_kind.items())
        out(f"    NOT REACHED by this command: {len(unreached)} file(s) "
            f"carrying a `schema:` line under declared kinds outside the "
            f"ones examined — {shown}. They are not bumped here and `kind "
            "check` does not grade them against the declaration. That is "
            "the design for a RECORD home, which is pinned at the schema "
            "it closed at; a LIVE carrier in this list is outside "
            "one-schema-per-repo and nothing is watching its version.")
    out(f"UNCLASSIFIED (blocking the apply FOR THIS REPO): {len(unclassified)}")
    for key, why in unclassified:
        out(f"    {key}")
        out(f"        {why}")
    out("")

    if unclassified:
        out("FINDING [migration_unclassified] the apply is BLOCKED for this "
            "repo and for this repo only (§3.11): each key above needs a "
            "decision the design leaves to the repo, and a migration that "
            "guessed one would write a declaration nobody made — invisible "
            "afterwards, because it would look exactly like a declaration. "
            "Supply them, then re-run.")
        return exits.FINDING

    if not args.apply:
        out("migrate --schema-from: DRY RUN complete, nothing written. Law "
            "25: every schema change ships its migration, dry-run first, over "
            "every declared repo, before it is applied anywhere. Re-run with "
            "`--apply` to write.")
        return exits.CLEAN

    if not changes and not carrier_changes:
        # NAMES WHAT IT EXAMINED (lc-215). This sentence said "in every
        # carrier" over the kinds `carrier_homes` resolves — a CLEAN wider
        # than the loop that earned it.
        out("migrate --schema-from: nothing to do — this repo is already at "
            f"schema {to_n} in the declaration and in the {n_files} carrier "
            "file(s) examined ("
            + (", ".join(kind for kind, _home, _n in examined) or "none")
            + ")."
            + (f" {len(unreached)} schema-bearing file(s) under other "
               "declared kinds were NOT examined; they are listed above."
               if unreached else ""))
        return exits.CLEAN

    new_doc = json.loads(json.dumps(doc))
    new_doc["schema"] = to_n
    for key in decl.RETIRED_KEYS:
        if key == "bound":
            continue
        new_doc.pop(key, None)
    derived_triggers = {}
    for name, body in (new_doc.get("kinds") or {}).items():
        if isinstance(body, dict) and "bound" in body:
            growth, _why = _growth_from_bound(body.pop("bound"))
            body["growth"] = growth
        # THE PLAN AND THE APPLY MUST BOTH DO IT (lc-168). This block is here
        # because its absence was the first thing the read-back should have
        # caught and did not: `_plan_schema` reported two derived triggers,
        # nothing wrote them, and the run printed `APPLIED — 2 declaration
        # change(s)` over a declaration that gained neither. A planned change
        # with no writing half is lc-205's shape one level up — a report of
        # work not done — and it was found by reading the file afterwards,
        # never by the run.
        if isinstance(body, dict) and "trigger" not in body:
            derived, _why = _trigger_from_writer(body.get("writer"))
            if derived is not None:
                body["trigger"] = derived
                derived_triggers[name] = derived
    path = repo / decl.DECLARATION_REL
    try:
        path.write_text(json.dumps(new_doc, indent=2, ensure_ascii=False)
                        + "\n", encoding="utf-8")
    except OSError as exc:
        out(f"COULD NOT VERIFY: the declaration could not be written "
            f"({exc!r}). Nothing else was touched.")
        return exits.COULD_NOT_VERIFY
    out(f"written: {decl.DECLARATION_REL}")

    for home, n, m in carrier_changes:
        p = repo / home
        try:
            text = p.read_text(encoding="utf-8")
            lines = text.split("\n")
            # THE HEAD IS LOCATED BY THE READER'S OWN BODY, NOT BY A SECOND
            # SEARCH HERE (lc-205). This loop used to match
            # `raw.strip().startswith("schema:")` over every line, which is a
            # different predicate from the one that built the plan: it skipped
            # a head spelled `schema : 1`, carried on into the BODY, and
            # rewrote the first line there beginning `schema:` — corrupting
            # content while printing the `written:` line below. Re-deriving the
            # index from the text just read also closes the gap between plan
            # and write, where the file may have changed underneath.
            i, _cur, why = decl.schema_head(text, home)
            if i is None:
                out(f"COULD NOT VERIFY: {home} was planned for a schema bump "
                    f"and its head could not be located when the write came "
                    f"to make it: {why}. Nothing was written to it. The "
                    f"declaration is already at the new schema, so this repo "
                    f"is now MID-MIGRATION and `schema_mismatch` will say so.")
                return exits.COULD_NOT_VERIFY
            lines[i] = f"schema: {m}"
            p.write_text("\n".join(lines), encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            out(f"COULD NOT VERIFY: {home} could not be rewritten ({exc!r}). "
                "The declaration is already at the new schema, so this repo "
                "is now MID-MIGRATION and `schema_mismatch` will say so.")
            return exits.COULD_NOT_VERIFY
        out(f"written: {home} (schema {n} -> {m})")

    # THE READ-BACK (law 25, lc-168). Every line above is what this process
    # BELIEVES it wrote; the writing command's exit says the write happened,
    # never that what arrived is what was meant. lc-205 was exactly that gap —
    # three `written:` lines over a run that changed nothing, and a body line
    # rewritten instead of the head — and no dry run could have seen it,
    # because a dry run exercises the READER. So the artifact is re-opened
    # here and asked what it now says. This catches that class and every
    # unfound sibling of it without knowing the class in advance, which is why
    # it is the general instrument rather than that defect's cleanup.
    disagreed = []
    for home, _n, m in carrier_changes:
        got, why = decl.carrier_schema(repo / home)
        if got is None:
            disagreed.append((home, f"could not be re-read: {why}"))
        elif got != m:
            disagreed.append((home, f"reads schema {got}, expected {m}"))
        else:
            out(f"read-back: {home} reads schema {got}")
    try:
        now = json.loads((repo / decl.DECLARATION_REL)
                         .read_text(encoding="utf-8"))
        if now.get("schema") != to_n:
            disagreed.append((decl.DECLARATION_REL,
                              f"reads schema {now.get('schema')!r}, "
                              f"expected {to_n}"))
        else:
            out(f"read-back: {decl.DECLARATION_REL} reads schema {to_n}")
        # AND THE CHANGES, NOT ONLY THE VERSION. Checking the schema number
        # alone let this very run report two derived triggers and write
        # neither: the number was already correct before the write, so the
        # read-back confirmed a fact that had never been in question. An
        # instrument that re-reads the artifact and asks it the wrong
        # question is an assurance wider than its predicate — the class this
        # read-back exists to close, in the read-back itself.
        for name, expected in derived_triggers.items():
            got = (now.get("kinds") or {}).get(name, {}).get("trigger")
            if got != expected:
                disagreed.append(
                    (f"{decl.DECLARATION_REL} kinds.{name}.trigger",
                     f"reads {got!r}, expected {expected!r}"))
            else:
                out(f"read-back: kinds.{name}.trigger reads as planned")
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        disagreed.append((decl.DECLARATION_REL, f"could not be re-read ({exc!r})"))

    if disagreed:
        for home, what in disagreed:
            out(f"    {home}: {what}")
        out("FINDING [migration_readback_disagrees] the run wrote the targets "
            "above and the ARTIFACT does not agree with what it reported. "
            "APPLIED is NOT claimed: a `written:` line is this process's own "
            "account of its write, and law 25 says a dry run licenses only "
            "what it exercises — so the state is read from the file before "
            "the act is called done. This repo is now MID-MIGRATION and "
            "`kind check` will say so.")
        return exits.FINDING

    out(f"migrate --schema-from: APPLIED — {len(changes)} declaration "
        f"change(s), {len(carrier_changes)} carrier line(s), "
        f"{len(carrier_changes) + 1} target(s) read back from the artifact.")
    return exits.CLEAN


def level3_lines(text: str) -> int:
    """Level-3 heading lines in `text`, counted WITHOUT the reader.

    The independent side of the heading identity: `_read_heading_entries`
    sorts each such line into an entry or a cut, and a figure the sorting
    loop handed its own checker would be exact by construction (law 22). This
    one is read off the same text by a different expression, so a heading the
    reader walked past shows as a gap in the sum.
    """
    return sum(1 for ln in text.split("\n") if _LEVEL3_LINE.match(ln))


#: What a `heading` read does NOT check, said in the run and in the report.
#: The mirror of `bullet_shape_note`, and a plain statement rather than a
#: detector on purpose: in this shape every bullet is body by DECLARATION, and
#: no predicate tells an entry somebody wrote as a top-level bullet from an
#: entry's own bold-led prose (measured on one real carrier: 233 bold
#: top-level bullets, 3 of them entries that got no item). A guess listed as
#: a finding would fire on the other 230.
HEADING_SHAPE_UNCHECKED = (
    "THE SHAPE IS DECLARED, SO THIS IS NOT CHECKED: an entry written as a "
    "top-level bullet beneath a heading entry is read as that entry's body "
    "and gets no item of its own. If this carrier mixes the two forms, find "
    "those bullets in the source before trusting the item count.")


def bullet_shape_note(read: Read, src_name: str) -> str:
    """The ONE line a `bullet` read prints when entries sit beneath a level-3
    heading, or "" where none does.

    A NOTE AND NOT A FINDING, deliberately: a bullet carrier that groups its
    entries under level-3 headings is legitimate, and a guard firing on it
    would train the override reflex. It changes no exit code and writes
    nothing beyond itself. It exists because the opposite case — a carrier
    whose level-3 headings ARE its entries, read as bullets — migrates every
    body bullet as an item and reports clean.
    """
    if read.entry_shape != ENTRY_SHAPE_BULLET or not read.entries_under_level3:
        return ""
    return (f"NOTE: {read.level3_headings} level-3 heading(s) in {src_name}, "
            f"and {read.entries_under_level3} of the {len(read.entries)} "
            f"entries read sit beneath one. Read as `bullet`, a level-3 "
            f"heading is not structure. If this carrier's entries ARE its "
            f"level-3 headings, re-run with `--entry-shape heading`; a bullet "
            f"carrier that only GROUPS its entries under such headings is "
            f"read correctly as it is.")


def other_marker_note(read: Read, src_name: str) -> str:
    """The ONE line a `bullet` read prints when the source holds top-level
    lines opening with `* ` or `+ `, or "" where it holds none.

    A NOTE AND NOT A FINDING, for `bullet_shape_note`'s reason: a `* ` line
    inside an entry's body is legitimate prose, and no predicate tells it
    from an entry somebody wrote under another marker. What it ends is the
    SILENCE — such a line joins the entry above it, is in no column of the
    bullet identity, and was mentioned nowhere. With zero entries read the
    same lines are a refusal instead (`migration_bullet_shape_empty`).
    """
    if read.entry_shape != ENTRY_SHAPE_BULLET or not read.other_marker_lines:
        return ""
    return (f"NOTE: {len(read.other_marker_lines)} line(s) in {src_name} "
            f'open with "* " or "+ " (first at line '
            f"{read.other_marker_lines[0][0]}). The bullet shape reads "
            f'"- " as the bullet, so these were NOT read as entries: each '
            f"is body of the entry above it where one is open, and reaches "
            f"no item where none is.")


def run(args, out, ctx) -> int:
    retire = getattr(args, "retire_source", False)
    if args.schema_from is not None:
        if getattr(args, "entry_shape_given", False):
            # lc-310: `--entry-shape` names what an entry is in the OLD
            # carrier and the schema path reads none; accepting the pair
            # would tell the caller an option was honoured that was not.
            out("COULD NOT VERIFY: `--entry-shape` with `--schema-from`. The "
                "schema path reads no old carrier, so the option would be "
                "ignored; refusing the combination rather than accepting it "
                "silently. Drop `--entry-shape`, or drop `--schema-from` to "
                "run the carrier path.")
            return exits.COULD_NOT_VERIFY
        if retire:
            # THE SCHEMA PATH HAS NO SOURCE CARRIER AT ALL (§3.8c): it bumps
            # this repo's own declaration and carrier heads. There is nothing
            # for `--retire-source` to name, and silently ignoring a flag that
            # asks for an irreversible act is how one gets taken later by a
            # caller who believes it was honoured.
            out("FINDING [retire_source_not_writing] `--retire-source` with "
                "`--schema-from`. The schema path migrates this repo's own "
                "declaration and carrier heads; it reads no old carrier, so "
                "there is no source to retire and nothing this run writes "
                "supersedes one.")
            return exits.FINDING
        return run_schema(args, out, ctx)
    src_name = args.from_carrier or "BACKLOG.md"
    done_name = args.from_done or "BACKLOG-DONE.md"
    src = ctx.repo / src_name

    #: A repo may genuinely have NO legacy closure home — the plugin repo is
    #: the case: it has never closed anything through one. That absence is
    #: STATED by the caller (`--from-done NONE`) and never inferred from a
    #: missing file, because the two are different facts: an unread closure
    #: home contributes zero archive bodies, and zero is a number shaped
    #: exactly like a repo that had none.
    no_done = str(done_name).strip().upper() == "NONE"
    src_done = None if no_done else ctx.repo / done_name

    if not src.is_file():
        out(f"COULD NOT VERIFY: no source carrier at {src}. An absent source "
            "contributes zero entries, and zero entries is a number shaped "
            "exactly like a clean migration.")
        return exits.COULD_NOT_VERIFY
    if src_done is not None and not src_done.is_file():
        out(f"COULD NOT VERIFY: no source closure home at {src_done}. If this "
            "repo genuinely has none, say so — `--from-done NONE` — rather "
            "than leaving it absent: a stated absence and an unread file are "
            "different answers, and only one of them means the archive count "
            "of zero is true.")
        return exits.COULD_NOT_VERIFY
    try:
        # THE BYTES, not the decoded text, for the blob (cf-324).
        # `read_text` translates newlines, so a sha over its output would be a
        # hash of a TRANSFORMED view compared against git's hash of the file.
        src_bytes = src.read_bytes()
        done_bytes = b"" if src_done is None else src_done.read_bytes()
        src_text = src.read_text(encoding="utf-8")
        src_text_asread = src_text
        done_text = "" if src_done is None else src_done.read_text(
            encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        out(f"COULD NOT VERIFY: a source carrier could not be read ({exc!r}).")
        return exits.COULD_NOT_VERIFY

    #: THE BLOB AS READ, and it is the MOVE DETECTOR'S coordinate — never the
    #: anchors'. cf-324's pin answers "did the source change under the tool
    #: between two runs", so both sides of that comparison must be the bytes
    #: found ON DISK. Comparing a recorded post-banner sha against a fresh
    #: as-read one would report the tool's own freeze as a source that moved,
    #: and a `--report-only` run followed by a writing run over the same
    #: report path would refuse for a file nobody touched.
    read_blob = blob_sha(src_bytes)
    done_blob = "NONE" if src_done is None else blob_sha(done_bytes)

    report_only = getattr(args, "report_only", False)
    merge = getattr(args, "merge", False)
    # `--merge` is the ANSWER to the refusal below rather than an override of
    # it: `--force` REPLACES the carrier with a re-derivation, which is what
    # the refusal's own text warns about, and merging appends beside what is
    # already there. Every invocation carrying neither flag reaches the same
    # refusal it always did.
    if not args.force and not report_only and not merge:
        for p in (ctx.items_path, ctx.done_path):
            if p.exists():
                out(f"FINDING [migrate_would_overwrite] {p.name} already "
                    "exists. Refusing to overwrite a carrier: this is a DRY "
                    "RUN that PRODUCES the successor files, and a second run "
                    "over a carrier already in use would replace real work "
                    "with a re-derivation of the old one. Pass `--force` if "
                    "that is what is wanted.")
                return exits.FINDING

    # --- cf-324: THE SOURCE IS PINNED BY ITS BLOB, and the pin is checked
    # BEFORE anything is written. The report is where the pin lives, because
    # the report is the artifact a later run is regenerating; a run that
    # produced a second answer over a third file would look exactly like the
    # first one.
    report_rel = args.report or (f"docs/audits/migration-report-"
                                 f"{date.today().isoformat()}.md")
    report_path = ctx.repo / report_rel
    prior_report = ""
    if report_path.is_file():
        try:
            prior_report = report_path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            prior_report = ""
    moved = source_moved(prior_report, read_blob, done_blob, src_name,
                         done_name) if prior_report else None
    if moved is not None:
        what, recorded, now = moved
        out(f"COULD NOT VERIFY: {what} has MOVED since {report_rel} was "
            f"written. That report records blob {recorded}; the file on disk "
            f"is blob {now}. Refusing to produce a second answer over a "
            "different source: the answer would be indistinguishable from "
            "the first one, and every record pointer in the existing report "
            "already points into the OTHER blob. Re-run against a NEW "
            "`--report` path to record a fresh answer, or restore the source "
            "the report was written from.")
        return exits.COULD_NOT_VERIFY

    # --- THE DISPOSITION IS DECIDED HERE, BEFORE THE CARRIER IS READ (lc-86),
    # and the ordering is the whole point of the item rather than a detail of
    # it. Under FROZEN the reader must see the BANNERED text: its line numbers
    # are then the bannered file's, the pin names the bannered file's blob, and
    # a citation resolves against exactly what is on disk. Deciding it after
    # the read would re-create the constraint a post-hoc banner labours under —
    # be line-count-neutral or shift every anchor — and that constraint is what
    # `260d4c85` had to satisfy by hand.
    #
    # THE WRITE ITSELF STILL HAPPENS IN `dispose_source`, after the successor
    # homes exist. What is computed here is the BYTES; nothing has touched the
    # source when this block ends, so a refusal below still leaves the repo
    # untouched.
    writing_run = not report_only
    items_home = _rel(ctx.repo, ctx.items_path)
    today = date.today().isoformat()
    banner_what = ""
    bannered_bytes = src_bytes
    # THE FREEZE MOVES LINES, AND SOMETHING MAY ALREADY BE CITING THEM.
    # Measured here, not reasoned: with the banner applied unconditionally,
    # two of this repo's own re-import cases went red — a `--merge` whose
    # carrier held `BACKLOG.md:5-6` stopped recognising the body it had
    # already migrated, because the reader now saw that body at line 11. The
    # re-import detector is only the LOUD half. The quiet half is worse and
    # nothing catches it: those old anchors still RESOLVE afterwards, six
    # lines off, pointing at whatever now sits there — the exact defect
    # measured in claude-code-cache-fix, where 313 of 318 pointers land on the
    # wrong entry and nothing fails.
    #
    # The population is the one S6(c) already names: anchors into this source
    # carrying no blob pin. An anchor WITH a pin is unharmed — it names the
    # blob it indexes and resolves there whatever happens to the file. So a
    # freeze is safe exactly where every surviving anchor is pinned, and where
    # it is not, the source is left alone and the run says so. It is the
    # conservative direction: the carrier keeps reading as live, which is a
    # visible defect, rather than gaining a head that silently invalidates
    # other blocks' citations.
    #
    # ONLY UNDER `--merge`, because only there do the old blocks survive: a
    # replacing run rewrites `ITEMS.md` whole and every anchor in it afterwards
    # is this run's, pinned by construction.
    freeze_blocked = []
    if writing_run and not retire and merge:
        for home in (ctx.items_path, ctx.done_path):
            if not home.is_file():
                continue
            try:
                freeze_blocked += unpinned_anchors(
                    home.read_text(encoding="utf-8"), src_name)
            except (OSError, UnicodeDecodeError):
                continue
    if not writing_run:
        disposition = DISPOSED_UNTOUCHED
    elif retire:
        disposition = DISPOSED_DELETED
    elif freeze_blocked:
        disposition = DISPOSED_UNTOUCHED
        banner_what = (
            f"NOT frozen: {len(freeze_blocked)} anchor(s) already in the "
            f"successor homes name {src_name} with no blob pin, and the "
            "banner would move the lines they index — they would still "
            "resolve, several lines off, which is the failure that reports "
            "nothing. Re-migrate those blocks under a build that pins, or "
            "freeze this carrier by hand")
    else:
        disposition = DISPOSED_FROZEN
        src_text, banner_what = apply_freeze_banner(
            src_text, src_name, items_home, today)
        bannered_bytes = src_text.encode("utf-8")

    #: THE ANCHORS' COORDINATE, which is NOT `read_blob` under a freeze. It is
    #: the blob of the bytes whose LINE NUMBERS the anchors carry — so the
    #: bannered file where one was written, and the file as read everywhere
    #: else. Under DELETED it is deliberately the as-read blob and no banner is
    #: applied: this tool does not commit, so bytes it wrote and then unlinked
    #: would be in no object database, and `git cat-file -p` would answer for
    #: nothing. The refusal below is what makes the as-read blob safe there —
    #: it requires that blob to be already committed.
    anchor_blob = blob_sha(bannered_bytes)

    if retire:
        # REFUSED BEFORE ANYTHING IS WRITTEN. The successor homes are still
        # unwritten at this point, so a refusal leaves the repo exactly as it
        # was found — which is what "changing nothing at all" has to mean for
        # a precondition on an irreversible act.
        #
        # THE ANCHOR CONDITION READS THE CARRIER ONLY WHERE THE CARRIER
        # SURVIVES THE RUN — under `--merge`, which appends. A replacing run
        # (`--force`, or a first migration) rewrites `ITEMS.md` whole, so every
        # anchor in it afterwards is this run's and carries its pin by
        # construction; reading the file it is about to discard would refuse
        # over anchors that will not exist, which is a guard firing on
        # legitimate work (law 11). Under `--merge` the old blocks stay, their
        # anchors are unpinned, they are not this run's to rewrite — and
        # deleting the source breaks them exactly as it would break an unpinned
        # anchor of our own.
        items_text = ""
        if merge and ctx.items_path.is_file():
            try:
                items_text = ctx.items_path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                out(f"COULD NOT VERIFY: `--retire-source` could not read "
                    f"{items_home} ({exc!r}), so whether its anchors into "
                    f"{src_name} carry their blob pin was not established. "
                    "Nothing was written and nothing was deleted.")
                return exits.COULD_NOT_VERIFY
        row, why = retire_refusal(ctx, src_name, read_blob, writing_run,
                                  items_text)
        if row is not None:
            out(f"FINDING [{row}] {why}")
            return exits.FINDING

    #: THE ENTRY SHAPE IS DECLARED, never detected. `getattr` because a
    #: caller holding a namespace built before the option existed still means
    #: `bullet`, which is what every such caller got.
    shape = getattr(args, "entry_shape", None) or ENTRY_SHAPE_BULLET
    read = read_carrier(src_text, entry_shape=shape)
    if shape == ENTRY_SHAPE_HEADING and read.level3_headings == 0:
        # NOTHING HAS BEEN WRITTEN YET — the banner above is computed bytes,
        # the successor homes and the report are all below — so this refusal
        # leaves the repo exactly as it was found.
        out(f"COULD NOT VERIFY [migration_heading_shape_empty] "
            f"`--entry-shape heading` over {src_name}, which holds NO level-3 "
            "heading. In this shape an entry IS a level-3 heading (`### `), "
            "so this read holds zero entries — and zero entries is a number "
            "shaped exactly like a clean migration. Nothing was written. "
            "Either this carrier's entries are bullets (drop the option), or "
            "they sit at another heading level, which this shape does not "
            "read.")
        return exits.COULD_NOT_VERIFY
    #: THE MIRROR CASE. A `bullet` read holding zero entries is an ordinary
    #: answer over an empty carrier and over one holding only prose — and it
    #: is the same zero over a carrier whose entries are its level-3 headings,
    #: or list lines under another marker, none of which this shape reads. The
    #: two signals below are what the file itself shows of the second case;
    #: with neither, zero stays an answer.
    shape_mismatch = read.level3_headings or read.other_marker_lines
    if shape == ENTRY_SHAPE_BULLET and not read.entries and shape_mismatch:
        # NOTHING HAS BEEN WRITTEN YET, as above: no successor home, no
        # report, no banner on the source.
        out(f"COULD NOT VERIFY [migration_bullet_shape_empty] "
            f"the `bullet` entry shape (which is the default) read ZERO "
            f"entries from {src_name}, which holds {read.level3_headings} "
            f"level-3 heading(s) and {len(read.other_marker_lines)} line(s) "
            "opening with `* ` or `+ `. Zero entries is a number shaped "
            "exactly like a clean migration. Nothing was written. If this "
            "carrier's entries are its level-3 headings (`### `), re-run "
            "with `--entry-shape heading`; if they are list lines under "
            "another marker, this shape reads `- ` as the bullet and no "
            "other.")
        return exits.COULD_NOT_VERIFY
    #: Counted off the text the reader was handed, by a different expression
    #: than the reader's — the independent side of the heading identity.
    n_level3 = level3_lines(src_text)
    #: THE REPO'S OWN CLOSURE WORDS (lc-91), read from the declaration once
    #: and handed to every entry — a per-entry read would ask the same file
    #: the same question N times and could answer differently mid-run.
    declared_words = decl.closure_words(ctx.declaration)
    for e in read.entries:
        if shape == ENTRY_SHAPE_HEADING:
            classify_heading(e)
        else:
            classify(e, declared_words)
    done_read = read_carrier(done_text)

    # --- MERGE (lc-17): the homes already in place decide the id space and
    # the duplicate question, so they are READ before anything is built.
    # An ABSENT or EMPTY `ITEMS.md` is an ordinary first migration under
    # `--merge` and not an error; what it is not is a licence to overwrite a
    # populated one, which is why the flag appends rather than replacing.
    existing_items = existing_done_home = None
    #: The homes' RAW text, held beside the parsed objects because the
    #: provenance anchor is a raw-block question (lc-73) and `items.parse`
    #: resolves amendments away.
    home_texts = []
    done_home_text = ""
    merge_target = False
    reimported = []
    #: lc-88: refusals a --report-only run computes and the real merge would
    #: take. A dry run writes nothing and stays non-refusing, but it must not
    #: render a clean plan over a source the real merge refuses.
    plan_warnings = []
    if merge:
        if not ctx.prefix:
            out("COULD NOT VERIFY: `--merge` allocates ids from the carrier's "
                "own id space and the declaration carries no `id-prefix`. Ids "
                "are `<prefix>-<n>` and the prefix is declared, never "
                "inferred from the ids already there — inferring it would "
                "make any consistent corruption look correct.")
            return exits.COULD_NOT_VERIFY
        for path, label in ((ctx.items_path, "live carrier"),
                            (ctx.done_path, "done home")):
            if not path.exists():
                continue
            try:
                home_text = path.read_text(encoding="utf-8")
                parsed = items_mod.parse(home_text)
            except (OSError, UnicodeDecodeError) as exc:
                out(f"COULD NOT VERIFY: the {label} {path.name} could not be "
                    f"read ({exc!r}), so neither the ids already in use nor "
                    "the bodies already present could be established. A merge "
                    "over an unread home is an append into the dark.")
                return exits.COULD_NOT_VERIFY
            if parsed.refused:
                out(f"COULD NOT VERIFY: the {label} {path.name} is stamped "
                    "above this build's schema floor, so its body was not "
                    "parsed. No count from it means anything, and an id "
                    "allocator blind to it re-issues ids that are in use.")
                return exits.COULD_NOT_VERIFY
            home_texts.append(home_text)
            if path == ctx.items_path:
                existing_items = parsed
                merge_target = True
            else:
                existing_done_home = parsed
                done_home_text = home_text

        # A RE-IMPORT IS DETECTED BY SOURCE PROVENANCE, NOT BY HEADLINE
        # (lc-73), and it is settled BEFORE the duplicate refusal because the
        # two answer different questions about the same collision. An entry
        # whose own `{source}:{line}-{end}` already stands in a successor
        # block is THIS MIGRATION'S OWN OUTPUT coming back: nobody has a call
        # to make, so it is skipped and counted. Only what is left — a
        # headline collision at DIFFERENT provenance — is genuinely ambiguous,
        # and that refusal is unchanged.
        # CUT AT THE ARCHIVE (lc-94). The archive holds source carriers
        # verbatim, so a `## Done` heading inside it re-opens attribution and
        # an archived closure's marker enters the index under the pseudo-ident
        # `Done` -- a NEW open entry on that range was then skipped as
        # "already migrated as Done". An archive body is not an item; the
        # closure half is answered from the markers by `rearchived_closures`.
        reimported, unverifiable_anchors = reimported_bodies(
            read.entries, src_name,
            provenance_records(*[live_region(t) for t in home_texts]),
            src_text,
            pinned_blob_reader(ctx.repo, {
                blob_sha(src_bytes): src_text_asread,
                anchor_blob: src_text}))
        if unverifiable_anchors:
            out(f"COULD NOT VERIFY: {len(unverifiable_anchors)} anchor(s) in "
                f"the successor homes name {src_name} with no blob pin, or a "
                "pin that does not resolve, while this source holds entries "
                "no resolvable anchor accounts for. Whether those entries "
                "are this migration's own output coming back cannot be "
                "established from line numbers, which move; nothing was "
                "written. Anchors:")
            for r in unverifiable_anchors[:10]:
                out(f"    {r[4]}: {r[0]}:{r[1]}-{r[2]}"
                    + ("" if r[3] is None else f" at blob {r[3]}"))
            return exits.COULD_NOT_VERIFY
        # A CLOSURE COMES BACK THE SAME WAY AND IS RECOGNISED THE SAME WAY
        # (lc-309) — by its archive marker, since it has no block. Marked
        # here, beside the open half, so everything below reads ONE field.
        archived_as = ARCHIVED_CLOSURE.format(done_home=ctx.done_path.name)
        reimported += [(e, archived_as) for e in rearchived_closures(
            read.entries, src_name, done_home_text)]
        for e, ident in reimported:
            e.reimported_as = ident

        source_dupes = duplicate_source_bodies(read.entries)
        if source_dupes and report_only:
            plan_warnings.append(
                f"[merge_source_self_duplicate] WOULD refuse: "
                f"{len(source_dupes)} entry/ies in {src_name} repeat a "
                "parsed source headline; the real merge writes nothing and "
                "exits 2.")
            plan_warnings.extend(
                f"    {src_name}:{e.line}  repeats {src_name}:{first.line}"
                for e, first in source_dupes)
        if source_dupes and not report_only:
            out(f"FINDING [merge_source_self_duplicate] {len(source_dupes)} "
                f"entry/ies in {src_name} repeat a parsed source headline. "
                "NOTHING was written: a merge appends, so a run that wrote "
                "the rest and reported these would leave the carrier "
                "half-merged and a re-run would write those bodies twice.")
            for e, first in source_dupes:
                out(f"    {src_name}:{e.line}  repeats {src_name}:{first.line}")
                out(f"        entry: {title_of(e)}")
            return exits.FINDING

        # A DUPLICATE BODY REFUSES, and the whole run refuses rather than the
        # entry alone. A merge is not idempotent — a partial append would put
        # the other entries in the carrier and leave a re-run to write them a
        # second time, so "write the rest, report this one" is the shape that
        # corrupts. Nothing is written and the desk decides, one entry at a
        # time, exactly as an AMBIGUOUS entry is decided.
        dupes = [(e, ident) for e, ident in duplicate_bodies(
            read.entries, existing_titles(existing_items, existing_done_home))
            if e.reimported_as is None]
        if dupes and report_only:
            plan_warnings.append(
                f"[merge_duplicate_body] WOULD refuse: {len(dupes)} "
                f"entry/ies in {src_name} carry a headline a body already in "
                "the successor homes carries and carry provenance no "
                "successor block carries; the real merge writes nothing and "
                "exits 2.")
            plan_warnings.extend(
                f"    {src_name}:{e.line}  already present as {ident}"
                for e, ident in dupes)
        if dupes and not report_only:
            out(f"FINDING [merge_duplicate_body] {len(dupes)} entry/ies in "
                f"{src_name} carry a headline a body already in the successor "
                "homes carries AND carry provenance no successor block "
                "carries. NOTHING was written: a merge appends, so a "
                "run that wrote the rest and reported these would leave the "
                "carrier half-merged and a re-run would write those bodies "
                "twice. Whether each is the same work booked twice or two "
                "items that happen to share a headline is the desk's call, "
                "and a merge that guessed would be a classification rule "
                "invented here.")
            for e, ident in dupes:
                out(f"    {src_name}:{e.line}  already present as {ident}")
                out(f"        entry: {title_of(e)}")
            return exits.FINDING

    allocate = None
    if merge:
        # THE THIRD HOME (lc-148). A merge allocates into an id space the
        # carriers no longer show in full: a compacted body is in neither of
        # them, so an allocator reading only these two re-issues every id the
        # compaction folded — the same defect `item add` had, through the same
        # function, and a fix that covered only the verb would have left this
        # one silent.
        compacted, c_why = retire_mod.compacted_home_at(ctx.ledger_path)
        if compacted is None:
            out(f"COULD NOT VERIFY: the compaction record could not be read, "
                f"so a merged id cannot be proven unused — a compacted id is "
                f"in neither carrier. Nothing was written. {c_why}")
            return exits.COULD_NOT_VERIFY
        allocate = IdentAllocator(ctx.prefix, existing_items,
                                  existing_done_home, compacted)
    written, n_items = build_items(read.entries, ctx.prefix, src_name,
                                   anchor_blob, allocate=allocate)

    # --- the migration's own residue (lc-65, §3.1b). Detected in EVERY mode
    # so `--report-only` can re-render its description; WRITTEN only by a run
    # that writes the carriers.
    src_names = [src_name] + ([] if src_done is None else [done_name])
    residue_excluded = {src_name, done_name} | {
        _rel(ctx.repo, ctx.items_path), _rel(ctx.repo, ctx.done_path),
        report_rel}
    readers, readers_why = live_carrier_readers(ctx.repo, src_names,
                                                residue_excluded)
    src_label = " and ".join(f"`{n}`" for n in src_names)
    # THE ID IS ALLOCATED ONLY WHERE THERE IS SOMETHING TO NUMBER — an
    # allocator called for an item that is never written burns an id, and the
    # gap it leaves is indistinguishable from a body somebody deleted.
    # `--report-only` DESCRIBES and books nothing, so it builds no block and
    # its residue count is a true zero: a report claiming a booked item over
    # a carrier this run never touched would be a number nobody could find
    # the body for.
    residue = []
    if readers and not report_only and not residue_already_booked(
            src_label, existing_items, existing_done_home):
        residue = residue_blocks(
            readers, src_label,
            allocate() if allocate is not None else f"{ctx.prefix}-{n_items + 1}")
    n_residue = len(residue)
    unclassified = [e for e in read.entries
                    if e.grade is None and not e.closure]
    # A closure the archive already holds is a RE-IMPORT, not a closure routed
    # by this run: writing it again is the duplicate, and counting it in both
    # columns would break the partition the reconciliation identity is.
    closures = [e for e in read.entries
                if e.closure and e.reimported_as is None]

    # --- the successor files
    closure_text = closure_bodies(closures, src_text, src_name)
    # ONE NOTION OF AN ARCHIVE BODY ON BOTH SIDES. `archive_entries` counts
    # what the conservation identity counts, so the in-carrier closures are
    # counted by the same function over the same text that is written — never
    # by the entry count, which is a different notion and would make the
    # identity hold by a coincidence rather than by construction.
    archive_count = (items_mod.archive_entries(done_text)
                     + items_mod.archive_entries(closure_text))
    # THE RESIDUE IS COUNTED SEPARATELY FROM SOURCE ENTRIES (§3.1b). It comes
    # from no entry in the source, so folding it into `n_items` would break
    # the reconciliation identity below — `entries read == written + closed +
    # unclassified` — and answer COULD NOT VERIFY on every migration after
    # this one. It IS a body in the carrier, so conservation must see it: the
    # baseline carries it, the identity does not.
    baseline = n_items + n_residue + archive_count
    head = (f"schema: {items_mod.SCHEMA_FLOOR}\n"
            f"baseline: {baseline}\nadded: 0\ncompacted: 0\n")
    # THE ARCHIVE SECTION IS WRITTEN EVEN WHEN IT IS EMPTY, and it says which
    # of the two it is. A done home with no archive heading and one whose
    # archive is empty look the same from the outside, and only one of them
    # means "this repo had no legacy closure home".
    #
    # THE NOTE PRECEDES THE SCHEMA LINE, and the check caught it the other way
    # round on this file's first run: a comment block may come BEFORE the
    # version and never after, because everything from the version down is
    # tool-written and a comment there is a hand edit in the one region whose
    # shape is the mechanism.
    archive_note = (
        "" if src_done is not None else
        "# This repo had NO legacy closure home. The absence was STATED at\n"
        "# migration time (`--from-done NONE`), never inferred from a missing\n"
        "# file: the archive below is empty because there was nothing to\n"
        "# archive, which is a different fact from nothing having been read.\n"
        "\n")
    # `--report-only` RE-RENDERS THE REPORT AND TOUCHES NOTHING ELSE. R3 has
    # the report's findings enter the carrier as ITEMS via intake and the
    # report then POINT AT the item ids — which is circular unless the report
    # can be re-rendered after the intake. Without this flag the pointer would
    # be a hand edit that the next `migrate` erases, and a pointer with an
    # expiry date is the kind of arrangement this repo keeps finding.
    merge_head_problem = ""
    if not report_only and merge and merge_target:
        # THE MERGE APPENDS. Existing entries are not touched, not renumbered
        # and not re-derived — the file's own head and every block already in
        # it survive byte-for-byte, and the new blocks land after them.
        #
        # THE INCREMENT GOES ON `baseline`, and the reading is the artifacts'
        # own: `baseline` is what a MIGRATION admits (the first migration
        # writes exactly `items + archive` into it, above), while `added` is
        # what the `item add` verb admits (`verbs._append_item` bumps it per
        # add). A merge is a second migration, so the bodies it brings in are
        # baseline bodies; booking them as `added` would claim a verb ran that
        # never did. Either spelling keeps the identity true — the reading is
        # what decides between them, not the arithmetic.
        live_old = ctx.items_path.read_text(encoding="utf-8")
        live_new, ok = bump_head(live_old, "baseline",
                                 n_items + n_residue + archive_count)
        if not ok:
            merge_head_problem = (
                "the carrier head carries no readable `baseline: <n>` line, "
                "so this merge could not record its bodies in the "
                "conservation identity")
        else:
            if written or residue:
                live_new = append_blocks(live_new, written + residue)
            atomic.write_text(ctx.items_path, live_new, encoding="utf-8")
            if ctx.done_path.exists():
                # THE ARCHIVE HEADING IS WHERE THE APPEND HAS TO LAND, and a
                # done home that has never been migrated into does not carry
                # one. Without this the source's verbatim bodies go into the
                # done home's LIVE region, where `## Done` parses as a block
                # heading and the old carrier's prose becomes a malformed
                # item — measured on this row's own control, where the
                # conservation identity then held by COINCIDENCE: the bogus
                # block counted one where the archive should have counted
                # one. Matched as a whole LINE, never as a substring: a body
                # that merely names the heading is not one.
                done_old = ctx.done_path.read_text(encoding="utf-8")
                heading_owed = items_mod.ARCHIVE_HEADING not in [
                    ln.strip() for ln in done_old.split("\n")]
                if heading_owed:
                    done_old = (done_old.rstrip("\n") + "\n\n"
                                + items_mod.ARCHIVE_HEADING + "\n")
                # A MERGE WITH NOTHING TO ARCHIVE LEAVES THE DONE HOME'S
                # BYTES ALONE (lc-309). The join below normalises the file's
                # tail, so an append of nothing was still a rewrite: a
                # repeated merge stripped the blank line its own first run
                # had written. A heading owed above is itself something to
                # write, so it is asked beside the two bodies.
                if heading_owed or done_text or closure_text:
                    atomic.write_text(
                        ctx.done_path,
                        done_old.rstrip("\n") + "\n" + done_text
                        + closure_text, encoding="utf-8")
            else:
                atomic.write_text(ctx.done_path, 
                    archive_note + f"schema: {items_mod.SCHEMA_FLOOR}\n\n"
                    + f"{items_mod.ARCHIVE_HEADING}\n\n" + done_text
                    + closure_text, encoding="utf-8")
    elif not report_only:
        atomic.write_text(ctx.items_path, head + "\n" + "\n".join(written + residue),
                                  encoding="utf-8")
        atomic.write_text(ctx.done_path, 
            archive_note + f"schema: {items_mod.SCHEMA_FLOOR}\n\n"
            + f"{items_mod.ARCHIVE_HEADING}\n\n" + done_text + closure_text,
            encoding="utf-8")

    # --- the ledger: NOTHING migrates into it (§3.6, §4 row 1)
    if not ctx.ledger_path.exists():
        atomic.write_text(ctx.ledger_path, ledger_mod.head_text(), encoding="utf-8")
    lparsed, lwhy = ledger_mod.read(ctx.ledger_path)
    ledger_count = None if lparsed is None else len(lparsed.lines)
    # lc-150 ARM 2: ledger.parse answers THREE ways (lines, unreadable,
    # problems). A count over `lines` alone folds an unreadable line into a
    # zero that reads as clean, so the unreadable ones travel beside it.
    ledger_unreadable = [] if lparsed is None else list(lparsed.unreadable)

    # --- the report
    #
    # THE OTHER SOURCES' PINS RIDE ACROSS (lc-17 §F), under `--merge` only.
    # The report is REGENERATED every run, so a merge that wrote only its own
    # `source-blob:` line would drop the record of every carrier merged before
    # it — and the next run over one of those would read its own absence as a
    # first migration, which is the un-pinning this record exists to prevent.
    carried_src, carried_done = ({}, {})
    if merge and prior_report:
        carried_src, carried_done = recorded_blobs(prior_report)
        carried_src.pop(src_name, None)
        carried_done.pop(done_name, None)
    # lc-34: the pins ride across only through a prior report AT THIS PATH.
    # A merge into an existing carrier whose report path holds none cannot
    # carry the earlier sources' pins, and the report that documents one
    # source must say so (the exit code stays: the merge formed its verdict).
    carry_note = ""
    if merge and merge_target and not prior_report:
        carry_note = (f"no prior report found at `{report_rel}`, so the "
                      "earlier sources' provenance pins are NOT carried: "
                      "this report records only the source of this run")

    # --- THE DISPOSITION STAGE (lc-86), here and nowhere else: the successor
    # homes exist above it, the report is rendered below it. `code` carries its
    # answer into the run's own, because a freeze that failed to land leaves a
    # carrier still reading as live — which is the whole defect.
    disposition_code, disposition_line = dispose_source(
        disposition, src, src_name, bannered_bytes, banner_what,
        (ctx.declaration.get("laws") or "").strip(),
        deletion_record(src_name, items_home, anchor_blob, today),
        anchor_blob, ctx)

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(
        render_report(ctx, read, done_read, src_name, done_name, n_items,
                      unclassified, archive_count, baseline, ledger_count,
                      lwhy, report_rel, closures, anchor_blob, done_blob,
                      carried_src, carried_done, readers, readers_why,
                      src_label, n_residue, reimported, disposition,
                      n_level3=n_level3, wrote=writing_run,
                      plan_warnings=plan_warnings, carry_note=carry_note),
        encoding="utf-8")

    # --- the run's own answer
    #
    # THE OPENING SENTENCE FOLLOWS THE CODE (lc-86). It said "READ and are not
    # edited, moved or deleted (D-e)" under every build before this one, and
    # under a FROZEN or DELETED disposition that is now simply false — a
    # summary line contradicting the stage three lines below it is the
    # paraphrase every reader believes over the body.
    if disposition == DISPOSED_UNTOUCHED and writing_run:
        # lc-207: UNTOUCHED is a fact about the SOURCE; whether this run wrote
        # is a different fact, and a freeze blocked by unpinned anchors is the
        # writing run that leaves its source alone.
        out(f"migrate: {src_name} and {done_name} are READ and neither is "
            "edited, moved or deleted (NOT frozen — see DISPOSITION below), "
            f"but this run WROTE {ctx.items_path.name} and "
            f"{ctx.done_path.name}.")
    elif disposition == DISPOSED_UNTOUCHED:
        out(f"migrate: DRY RUN — {src_name} and {done_name} are READ and "
            "neither is edited, moved or deleted: this run writes no "
            "successor state.")
    else:
        out(f"migrate: {src_name} is READ and then {disposition} (lc-86); "
            f"{done_name} is READ and not touched.")
    for w in plan_warnings:
        out(f"WARNING (plan): {w}" if w.startswith("[") else w)
    if merge:
        out(f"    MODE: MERGE — {ctx.items_path.name} is APPENDED to; every "
            "entry already there keeps its id, its slots and its position.")
    out(f"    source blob:              {anchor_blob}  ({src_name})")
    out(f"    source done-home blob:    {done_blob}  ({done_name})")
    out(f"    source entries read:      {len(read.entries)}")
    if shape == ENTRY_SHAPE_HEADING:
        out("    entry shape:              heading — DECLARED by "
            "`--entry-shape heading`, never detected. An entry is a level-3 "
            "heading; its bullets and deeper headings are its body, and its "
            "SECTION grades it.")
        out(f"    level-3 headings read:    {n_level3} == "
            f"{len(read.entries)} entries + {len(read.cut_headings)} cut")
        out(f"    top-level bullets:        {read.body_bullets} inside an "
            f"entry's body, {len(read.outside_bullets)} outside any entry — "
            "none is an entry in this shape")
        out(f"    {HEADING_SHAPE_UNCHECKED}")
    note = bullet_shape_note(read, src_name)
    if note:
        out(f"    {note}")
    marker_note = other_marker_note(read, src_name)
    if marker_note:
        out(f"    {marker_note}")
    # lc-213: a run that writes no successor state produced neither home, so
    # a WRITTEN count naming them contradicts its own opening sentence. It
    # says what it WOULD write, in the conditional; a writing run's wording
    # is unchanged.
    if writing_run:
        out(f"    items written:            {n_items} → "
            f"{ctx.items_path.name}")
        out(f"    CLOSURES routed to the done home: {len(closures)} → "
            f"{ctx.done_path.name}, verbatim")
    else:
        out(f"    items WOULD be written:   {n_items} → "
            f"{ctx.items_path.name} (nothing written: this run writes no "
            "successor state)")
        out(f"    CLOSURES WOULD be routed: {len(closures)} → "
            f"{ctx.done_path.name}, verbatim (nothing written)")
    out(f"    closure heading(s) read:  "
        f"{', '.join('## ' + s for s in read.closure_sections)} — "
        f"{read.closure_sections_why}")
    out(f"    UNCLASSIFIED (reported):  {len(unclassified)}")
    if merge:
        # STATED EVEN WHEN IT IS ZERO. An omitted line reads as "checked and
        # clean" and a true zero reads as nothing at all; those are different
        # answers and the three-answers rule does not let them share a
        # rendering. Under `--merge` the check ran, so its count is printed
        # whatever it is.
        out(f"    RE-IMPORTS skipped:       {len(reimported)} — entries whose "
            f"own {src_name}:<line>-<end> provenance already stands in a "
            "successor block, or on an archive marker for a closure, i.e. "
            "this migration's own output coming back. Not written, not "
            "refused, and no desk call: the successor already holds each "
            "one where the line beside it says.")
        for e, ident in reimported:
            out(f"        {src_name}:{e.line}-{e.end_line}  already migrated "
                f"as {ident}")
    out(f"    reconciliation:           {len(read.entries)} read == "
        f"{n_items} written + {len(closures)} closed + "
        f"{len(unclassified)} unclassified + {len(reimported)} re-imported")
    bt = blocker_types(read.entries)
    out(f"    grades written:           NEW {n_items}, READY 0 — §3.1: a "
        "migrated entry NEVER inherits READY")
    out("    blockers, PER TYPE (never a total — a total is the number that "
        "hides the untyped one):")
    for typ in ("decision", "evidence", "item-id", "NONE", "untyped"):
        out(f"        {typ:<10} {bt.get(typ, 0)}")
    if readers_why:
        out(f"    RESIDUE (§3.1b):          COULD NOT VERIFY — {readers_why}; "
            "the tracked files were not searched, which is not the same "
            "answer as 'no consumer is left'")
    elif not readers:
        out(f"    RESIDUE (§3.1b):          none — no tracked file outside "
            f"this migration's own outputs names {src_label}; nothing booked "
            "(an item saying 'none' would be a permanent parked lie)")
    elif report_only:
        out(f"    RESIDUE (§3.1b):          {len(readers)} live reader(s) of "
            f"{src_label} — DESCRIBED in the report; --report-only writes no "
            "carrier, so no item was booked")
    else:
        out(f"    RESIDUE (§3.1b):          1 `tend` item PARKED on "
            f"\"{RESIDUE_DECISION}\", naming {len(readers)} live reader(s) of "
            f"{src_label}; counted separately from source entries")
    out(f"    archive bodies:           {archive_count} → "
        f"{ctx.done_path.name}, verbatim" if writing_run else
        f"    archive bodies WOULD be:  {archive_count} → "
        f"{ctx.done_path.name}, verbatim (nothing written)")
    out(f"    ledger lines:             {ledger_count} (nothing migrates into "
        "the ledger — §3.6, §4 row 1)"
        + (f"; {len(ledger_unreadable)} UNREADABLE line(s) NOT counted"
           if ledger_unreadable else ""))
    # STATED IN EVERY MODE, INCLUDING UNTOUCHED. An omitted line reads as
    # "checked and clean" and a source nobody touched reads as nothing at all;
    # those are different answers and the three-answers rule does not let them
    # share a rendering.
    if disposition_code == exits.CLEAN:
        out(disposition_line)
    out(f"    report:                   {report_rel}")

    code = disposition_code
    if disposition_code != exits.CLEAN:
        out(disposition_line)
    if merge and not report_only:
        code = exits.worst([code, merge_conservation(
            ctx, src_name, read, n_items, closures, unclassified,
            merge_head_problem, out)])
    if (len(read.entries)
            != n_items + len(closures) + len(unclassified) + len(reimported)):
        # NOT A REGISTERED ROW, deliberately. Every entry is written, closed,
        # unclassified or re-imported BY CONSTRUCTION — the four sets
        # partition the read
        # entries — so no INPUT falsifies this, and a predicate no input can
        # falsify is unprovable rather than unproven. Registering it would
        # put a row in the roster that can never go red, which is the
        # clean-forever check the roster exists to prevent. It is kept as a
        # COULD NOT VERIFY on the run's own arithmetic: a run whose counts
        # disagree with themselves cannot promise a complete list, and that
        # is what code 3 means.
        out("COULD NOT VERIFY: this run's own arithmetic disagrees — "
            f"{len(read.entries)} entries read, {n_items} written, "
            f"{len(closures)} closed, {len(unclassified)} unclassified, "
            f"{len(reimported)} re-imported. "
            "Nothing below is a complete list.")
        code = exits.COULD_NOT_VERIFY
    if (shape == ENTRY_SHAPE_HEADING
            and n_level3 != len(read.entries) + len(read.cut_headings)):
        # NOT A REGISTERED ROW, for the reason the identity above is not one:
        # no INPUT falsifies it, only a defect in the reader does. What makes
        # it a check rather than a narration is that `n_level3` is counted
        # off the text by a different expression than the reader's.
        out("COULD NOT VERIFY: the heading arithmetic disagrees — "
            f"{n_level3} level-3 heading line(s) in {src_name}, "
            f"{len(read.entries)} entries, {len(read.cut_headings)} cut. A "
            "heading the reader walked past is an entry nobody migrated. "
            "Nothing above is a complete list.")
        code = exits.COULD_NOT_VERIFY
    if ledger_count is None:
        out(f"COULD NOT VERIFY: the ledger could not be read, so 'zero "
            f"entries routed to the ledger' was not checked. {lwhy}")
        code = exits.worst([code, exits.COULD_NOT_VERIFY])
    elif ledger_unreadable and ledger_count == 0:
        out(f"COULD NOT VERIFY: {ctx.ledger_path.name} has "
            f"{len(ledger_unreadable)} line(s) the ledger parser cannot "
            f"classify (first at line {ledger_unreadable[0][0]}), so 'zero "
            "ledger lines' was counted over the readable ones only and is "
            "not a clean answer.")
        code = exits.worst([code, exits.COULD_NOT_VERIFY])
    elif ledger_count != 0:
        out(f"FINDING [migration_ledger_nonzero] {ledger_count} ledger "
            "line(s) after a migration that must route none. §3.6: the "
            "ledger carries no bodies and nothing migrates into it.")
        code = exits.worst([code, exits.FINDING])
    if unclassified:
        out(f"FINDING [migration_unclassified] {len(unclassified)} entry/ies "
            "match no rule in §4 row 1 or §3.1, or are AMBIGUOUS about "
            "whether they are closed, and were NOT written. Each is listed "
            "in the report with its line number and its reason. This is a "
            "finding for the desk, not a defect for the migration to "
            "resolve: a guessed mapping is a design decision taken here and "
            "invisible afterwards.")
        # QUOTED HERE AND NOT IN THE REPORT. The desk running this needs to
        # see WHICH entry it is being asked about, and the run's own output
        # is the place a quote costs nothing: the report is a generated file
        # in a tree that may be public, and it states that it describes
        # entries rather than quoting them. One headline each, capped.
        for e in unclassified:
            out(f"    {src_name}:{e.line}  {e.unclassified_why}")
            out(f"        entry: {title_of(e)}")
        code = exits.worst([code, exits.FINDING])
    if code == exits.CLEAN and not read.entries and not n_items:
        # lc-85: a reconciliation of 0 read == 0 written is an answer (exit
        # 0 stays — zero entries is settled by the BulletShapeOverNoEntries
        # tests), but it is not the answer a migration that MOVED something
        # gives, so the summary does not print a bare CLEAN.
        out("migrate: CLEAN (vacuous — 0 source entries read, 0 written; "
            "this run examined no entry)")
    else:
        out(f"migrate: {exits.word(code)}")
    return code


def merge_conservation(ctx, src_name, read, n_items, closures, unclassified,
                       head_problem: str, out) -> int:
    """Conservation after a merge — PER SOURCE and IN TOTAL, RE-PARSED.

    LAW 22'S SECOND HALF IS THE WHOLE DESIGN HERE: "a partition exact by
    construction is reported as could-not-verify arithmetic, never as a green
    row". The writing loop knows how many blocks it emitted; a checker handed
    that number cannot fail, so it would be a green row asserting nothing. So
    both figures below are read back OUT OF THE FILES, exactly as
    `items.conservation` re-parses the artifacts rather than trusting the verb
    that wrote them.

    THE TOTAL is `items.conservation` itself — the identity `items + done ==
    baseline + added − compacted` over the re-parsed homes, answering through
    the registered `conservation_short` / `conservation_surplus` rows.

    THE PER-SOURCE figure meets two independent derivations: the count read
    back out of the artifacts (live blocks whose `evidence` names this source,
    plus the archive's per-closure markers) against the count the READER
    produced from the source carrier (entries read, minus the ones refused).
    Neither side is the writing loop. A disagreement is answered COULD NOT
    VERIFY rather than as a finding: it says this run cannot promise what it
    put where, which is what code 3 means, and no INPUT falsifies it — only a
    defect in the writer does, so it is not a registered row.
    """
    if head_problem:
        out(f"COULD NOT VERIFY: conservation after the merge — {head_problem}. "
            "The bodies are on disk and the identity's right-hand side is "
            "not, so every later conservation run would report a SHORT "
            "carrier and the number it reported would be correct.")
        return exits.COULD_NOT_VERIFY
    try:
        items_text = ctx.items_path.read_text(encoding="utf-8")
        done_text_now = (ctx.done_path.read_text(encoding="utf-8")
                         if ctx.done_path.exists() else "")
    except (OSError, UnicodeDecodeError) as exc:
        out(f"COULD NOT VERIFY: conservation after the merge — the successor "
            f"homes could not be re-read ({exc!r}), so the identity was "
            "checked against nothing.")
        return exits.COULD_NOT_VERIFY

    back_items, back_closures = per_source_counts(items_text, done_text_now,
                                                  src_name)
    expected = len(read.entries) - len(unclassified)
    out(f"    conservation, THIS SOURCE ({src_name}), re-read from the "
        "successor homes rather than from the writing loop:")
    out(f"        blocks whose `evidence` names it: {back_items}")
    out(f"        archive markers naming it:        {back_closures}")
    out(f"        entries read − unclassified:      {expected} "
        f"({len(read.entries)} − {len(unclassified)})")
    code = exits.CLEAN
    if back_items + back_closures != expected:
        out("COULD NOT VERIFY: the per-source arithmetic disagrees — "
            f"{back_items} + {back_closures} read back out of the homes "
            f"against {expected} from the source. This run cannot promise "
            "which bodies it put where.")
        code = exits.COULD_NOT_VERIFY

    items_parsed = items_mod.parse(items_text)
    done_parsed = items_mod.parse(done_text_now) if done_text_now else None
    c = items_mod.conservation(
        items_parsed, done_parsed,
        done_unreadable=None if done_parsed is not None else
        "the done home does not exist after the merge, so the identity's "
        "closed side could not be counted")
    out("    conservation, IN TOTAL:")
    return exits.worst([code, items_mod.report_conservation(
        c, lambda s: out(f"        {s}"))])


def blocker_types(entries) -> dict:
    """`{type: n}` over what the write-rules actually wrote.

    PER TYPE, never a total. "All migrated items are blocked" is satisfied by
    an untyped blocker and by a blocker written into a closed body; the per-
    type counts are the only form in which the criterion can be checked, and
    `untyped` appearing at all would be worth a look, but nothing converts
    it into a finding and no input reaches it (lc-210): the rows are
    arithmetic over what the write-rules emit, not a check.
    """
    out = {"decision": 0, "evidence": 0, "item-id": 0, "NONE": 0, "untyped": 0}
    for e in entries:
        if e.grade is None:
            continue
        # A RE-IMPORT WAS NEVER WRITTEN, so it has no blocker to count
        # (lc-73). The write-rules never reached it; counting its empty
        # blocker as `NONE` would report a body this run did not produce, in
        # the one table whose whole purpose is that every written item carries
        # a TYPED blocker.
        if e.reimported_as is not None:
            continue
        v = (e.blocker or "").strip()
        if not v or v == items_mod.BLOCKER_NONE:
            out["NONE"] += 1
        elif v.startswith("decision "):
            out["decision"] += 1
        elif v.startswith("evidence "):
            out["evidence"] += 1
        elif re.fullmatch(r"[a-z][a-z0-9-]*-\d+", v):
            out["item-id"] += 1
        else:
            out["untyped"] += 1
    return out


def routed_items(ctx, report_rel: str) -> list:
    """Items whose `evidence` slot CITES this report — read from the carrier.

    THE POINTER IS DERIVED, never written down. A hand-maintained list of
    "findings routed to items" is a second body for a fact the carrier already
    holds, and it would go stale the first time an item was closed or
    renumbered. Anchored on the report's BASENAME inside the evidence slot,
    which is where an intake naming this report puts it.
    """
    basename = Path(report_rel).name
    if not ctx.items_path.exists():
        # An ABSENT home is the ordinary first run: nothing has been routed
        # because nothing exists to route into.
        return []
    try:
        parsed = items_mod.parse(ctx.items_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError):
        # lc-209: a home that EXISTS and cannot be read is the third answer,
        # not an empty table — None, so the caller renders could-not-verify.
        return None
    return [it for it in parsed.items
            if basename in (it.slots.get("evidence") or "")]


def render_report(ctx, read, done_read, src_name, done_name, n_items,
                  unclassified, archive_count, baseline, ledger_count,
                  lwhy, report_rel="", closures=(), src_blob="",
                  done_blob="", carried_src=None, carried_done=None,
                  readers=(), readers_why="", src_label="", n_residue=0,
                  reimported=(), disposition=DISPOSED_UNTOUCHED,
                  n_level3=0, wrote=False, plan_warnings=(),
                  carry_note="") -> str:
    """The classification report.

    IT DESCRIBES ENTRIES; IT DOES NOT QUOTE THEM. Every entry appears as its
    line number, its grade word and the rule applied — never as its prose.
    That is the publication bar's shape applied to a generated artifact in a
    public tree: a report that quoted bodies would republish them under a
    second name, where nobody would look for them again.
    """
    L = []
    a = L.append
    heading_shape = read.entry_shape == ENTRY_SHAPE_HEADING
    a(f"{REPORT_TITLE_PREFIX}{src_name} → {ctx.items_path.name} "
      f"({date.today().isoformat()})")
    a("")
    # THE HEADER FOLLOWS THE DISPOSITION (lc-86). It read "**A DRY RUN**: …
    # not edited, not moved and not deleted" under every earlier build, and a
    # report opening with that over a run that just froze or deleted the
    # carrier is a paraphrase contradicting its own body — the half a reader
    # believes, because it is the half at the top.
    if disposition == DISPOSED_UNTOUCHED and wrote:
        a("Produced by `lifecycle migrate`. The source carriers "
          f"`{src_name}` and `{done_name}` were READ. They are not edited, "
          "not moved and not deleted, and the source is **NOT FROZEN** (see "
          "its disposition below) — but this was **NOT a dry run**: the run "
          f"WROTE the successor homes `{ctx.items_path.name}` and "
          f"`{ctx.done_path.name}`.")
    elif disposition == DISPOSED_UNTOUCHED:
        a("Produced by `lifecycle migrate`. **A DRY RUN**: the source carriers "
          f"`{src_name}` and `{done_name}` were READ. They are not edited, not "
          "moved and not deleted — this run wrote no successor state, so there "
          "is nothing for them to have been superseded by.")
    elif disposition == DISPOSED_FROZEN:
        a("Produced by `lifecycle migrate`. The source carrier "
          f"`{src_name}` was READ and then **FROZEN**: it carries a banner in "
          f"its head naming `{ctx.items_path.name}` as the live queue. "
          f"`{done_name}` was READ and is untouched. Every citation below and "
          "in the successor carrier is pinned to the blob of the BANNERED "
          "file, so the line numbers and the sha describe the same bytes.")
    else:
        a("Produced by `lifecycle migrate --retire-source`. The source carrier "
          f"`{src_name}` was READ and then **DELETED**, with a deletion record "
          "written into this repo's declared laws file. `{}` was READ and is "
          "untouched. The deletion was refused unless the carrier's content "
          "was already committed, so every citation below still resolves "
          "through `git cat-file -p <blob>`.".format(done_name))
    a("")
    a("This report DESCRIBES entries — line number, grade word, rule "
      "applied. It does not quote their prose.")
    a("")
    if heading_shape:
        a("**Entry shape read: `heading`** — DECLARED by the caller "
          "(`--entry-shape heading`), never detected. An entry is a heading "
          f"of exactly level {HEADING_ENTRY_LEVEL}; its body runs to the line "
          "before the next heading of that level or shallower. Every bullet "
          "and every deeper heading is BODY, and the entry's grade comes "
          "from the SECTION it sits under, never from its body or its title.")
        a("")
    shape_note = bullet_shape_note(read, src_name)
    if shape_note:
        a(shape_note)
        a("")
    if plan_warnings:
        a("**PLAN WARNING (lc-88).** This dry run computed refusals the "
          "real `--merge` would take. It stays non-refusing because it "
          "writes nothing:")
        a("")
        for w in plan_warnings:
            a(f"- {w.strip()}")
        a("")
    a("## The sources this run read, PINNED BY BLOB")
    a("")
    a("The git blob sha of every source, so a later run can tell whether it "
      "is looking at the same file. **A re-run whose report already records "
      "a DIFFERENT sha answers COULD NOT VERIFY** and writes nothing: a "
      "second answer over a third file is indistinguishable from the first "
      "one, and every record pointer below already points into the blob "
      "named here. Reproduce with `git hash-object <file>`.")
    a("")
    a(f"source-blob: {src_blob}  ({src_name})")
    a("")
    a(f"done-blob: {done_blob}  ({done_name})")
    a("")
    # ONE LINE PER SOURCE, and the PATH is what the next run keys on (lc-17
    # §F). The lines below belong to carriers merged into these homes by
    # EARLIER runs: this report replaces its predecessor, so a pin it did not
    # carry across would simply cease to exist and the source it pinned would
    # read as never migrated.
    if carry_note:
        a(f"**PROVENANCE NOT CARRIED (lc-34):** {carry_note}.")
        a("")
    for path, sha in sorted((carried_src or {}).items()):
        a(f"source-blob: {sha}  ({path})")
        a("")
    for path, sha in sorted((carried_done or {}).items()):
        a(f"done-blob: {sha}  ({path})")
        a("")
    a("A report carrying NO blob line predates this check, and an absent "
      "record is not a mismatch — it is an unpinned run, which this build "
      "says rather than treating as agreement. An absent line FOR ONE PATH is "
      "the same answer at source granularity: that carrier has not been "
      "migrated into these homes, which is a first migration for it and not a "
      "moved source.")
    a("")
    a("## Reconciliation")
    a("")
    a("| quantity | count |")
    a("|---|---|")
    if heading_shape:
        a(f"| level-{HEADING_ENTRY_LEVEL} headings in `{src_name}` | "
          f"{n_level3} |")
        a(f"| of those, ENTRIES (one per heading) | {len(read.entries)} |")
        a(f"| of those, headings in a section §4 row 1 CUTS | "
          f"{len(read.cut_headings)} |")
        a(f"| top-level bullets INSIDE an entry's body (body, not entries) | "
          f"{read.body_bullets} |")
        a(f"| top-level bullets OUTSIDE any entry (not migrated) | "
          f"{len(read.outside_bullets)} |")
    else:
        a(f"| top-level bullets in `{src_name}` | {read.total_bullets} |")
        a(f"| of those, ENTRIES (bold, or led by a grade-shaped word) | "
          f"{len(read.entries)} |")
        a(f"| of those, non-entry prose bullets (not migrated) | "
          f"{len(read.non_entry_bullets)} |")
        # PRINTED WHEN ZERO TOO: an omitted row reads as "not counted", and
        # these lines are in no column of the bullet identity below — this
        # row is the only place the report says they exist.
        a(f"| top-level lines opening with `* ` or `+ ` (NOT read as "
          f"entries) | {len(read.other_marker_lines)} |")
        a(f"| of those, bullets in a section §4 row 1 CUTS | "
          f"{len(read.cut_bullets)} |")
    a(f"| items written to `{ctx.items_path.name}` | {n_items} |")
    a(f"| of those, CLOSURES routed to `{ctx.done_path.name}` instead | "
      f"{len(closures)} |")
    a(f"| entries reported UNCLASSIFIED or AMBIGUOUS (not written) | "
      f"{len(unclassified)} |")
    a(f"| entries SKIPPED as re-imports (own output, already migrated) | "
      f"{len(reimported)} |")
    a(f"| archive bodies in `{ctx.done_path.name}` (verbatim) | "
      f"{archive_count} |")
    a(f"| entries routed to the ledger | "
      f"{'COULD NOT VERIFY' if ledger_count is None else ledger_count} |")
    a(f"| RESIDUE items booked (`tend`, from no source entry) | {n_residue} |")
    a("")
    ident_ok = (len(read.entries) == n_items + len(closures)
                + len(unclassified) + len(reimported))
    a(f"**Identity:** {len(read.entries)} entries read = {n_items} written + "
      f"{len(closures)} closed + {len(unclassified)} unclassified + "
      f"{len(reimported)} re-imported — "
      f"{'HOLDS' if ident_ok else 'FAILS'}. FOUR columns, not two: a closure "
      "read out of the source carrier is neither written as an item nor "
      "unclassified, and folding it into either would make one of those "
      "numbers say something it does not. A RE-IMPORT is the fourth (lc-73) "
      "— an entry the successor already holds under its own id, recognised by "
      "the provenance this migration itself wrote and skipped rather than "
      "written a second time. It is a column and not a silence for the same "
      "reason: an entry that simply vanished from the sum and one that was "
      "deliberately not written look identical in a three-column identity.")
    a("")
    if reimported:
        a("| re-imported entry | source range | already migrated as |")
        a("|---|---|---|")
        for e, ident in reimported:
            a(f"| {title_of(e)} | `{src_name}:{e.line}-{e.end_line}` | "
              f"{ident} |")
        a("")
    if heading_shape:
        headings_ok = (n_level3 == len(read.entries)
                       + len(read.cut_headings))
        a(f"**Heading identity:** {n_level3} level-{HEADING_ENTRY_LEVEL} "
          f"headings = {len(read.entries)} entries + "
          f"{len(read.cut_headings)} cut — "
          f"{'HOLDS' if headings_ok else 'FAILS'}. The left side is counted "
          "off the source text WITHOUT the reader, so a heading the reader "
          "walked past shows up as a gap in the sum rather than as nothing "
          f"at all. The {read.total_bullets} top-level bullets are reported "
          f"as two counts and are in neither column: {read.body_bullets} "
          "inside an entry's body, which travel with that entry's line "
          f"range, and {len(read.outside_bullets)} outside any entry, which "
          "nothing carries and which are listed below. "
          + HEADING_SHAPE_UNCHECKED)
        a("")
    else:
        bullets_ok = (read.total_bullets == len(read.entries)
                      + len(read.non_entry_bullets) + len(read.cut_bullets))
        a(f"**Bullet identity:** {read.total_bullets} top-level bullets = "
          f"{len(read.entries)} entries + {len(read.non_entry_bullets)} prose + "
          f"{len(read.cut_bullets)} cut — {'HOLDS' if bullets_ok else 'FAILS'}. "
          "This is the identity that makes 'not migrated' visible: every bullet "
          "in the source is in exactly one of the three columns, so a bullet the "
          "migration simply did not see would show up as a gap in the sum rather "
          "than as nothing at all.")
        a("")
    # lc-206: RE-READ FROM DISK, through the one reader of this identity.
    # This sentence used to render `n_items + n_residue + archive_count ==
    # baseline` with `baseline` assigned from those same three, so it read
    # HOLDS over any input while claiming to have checked the files (law 22).
    # Both figures below now come out of the homes as they stand, exactly as
    # `merge_conservation` re-parses them; a home that cannot be read is the
    # third answer, never a figure.
    try:
        items_now = items_mod.parse(
            ctx.items_path.read_text(encoding="utf-8"))
        done_now = (items_mod.parse(
            ctx.done_path.read_text(encoding="utf-8"))
            if ctx.done_path.exists() else None)
        cons = items_mod.conservation(
            items_now, done_now,
            done_unreadable=f"{ctx.done_path.name} does not exist, so the "
            "identity's closed side could not be counted")
    except (OSError, UnicodeDecodeError) as exc:
        cons = {"ok": None, "why": f"a produced home could not be read "
                                   f"({exc!r})"}
    if cons["ok"] is None:
        a(f"**Conservation (§3.1): COULD NOT VERIFY** — {cons['why']}. "
          "The figures were to be re-read from the produced files and "
          "were not, so no verdict is given; a figure taken from this "
          "run's own counters would be exact by construction.")
    else:
        a(f"**Conservation (§3.1), re-read from the produced files on "
          f"disk:** items {cons['items']} + done {cons['done']} = "
          f"{cons['actual']}; baseline {cons['baseline']} + added "
          f"{cons['added']} − compacted {cons['compacted']} = "
          f"{cons['expected']}. {'HOLDS' if cons['ok'] else 'FAILS'}.")
    a("")
    a("THE RESIDUE IS IN THE CONSERVATION IDENTITY AND NOT IN THE ONE "
      "ABOVE, and the split is the point: a residue item is a BODY in the "
      "carrier, so conservation must see it, and it comes from no SOURCE "
      "ENTRY, so the reconciliation identity must not — folding it in there "
      "would answer COULD NOT VERIFY on every migration after this one.")
    a("")
    a("The bullet count and the archive count use DIFFERENT notions of an "
      "entry, deliberately and not accidentally: the archive count is "
      "`items_mod.archive_entries`, every line opening `- ` in the archived "
      "body, which is the notion the conservation identity uses on both "
      "sides of the migration. The entry count above is the migration's own "
      "notion. Where the two differ over the same file, the difference is "
      "sub-bullets at column zero and is not a lost body.")
    a("")
    a("## The MIGRATION WRITE-RULES (§3.1, blocking and fixed)")
    a("")
    a("**No migrated entry inherits READY.** READY is the desk's judgment "
      "that a fresh context could execute an item now, made about a carrier "
      "that no longer exists. Every entry below is written NEW.")
    a("")
    a("**Every migrated OPEN entry carries a TYPED blocker.** The typing is "
      "the rule, not a detail: \"every migrated item is blocked\" is "
      "satisfied by prose, and prose sits in nobody's court — which is the "
      "entry that ages out silently. The three branches:")
    a("")
    a("| branch | blocker | why |")
    a("|---|---|---|")
    a("| old READY / RECORD | `decision` | the grade returns to the desk for "
      "a re-grade; it is not inherited |")
    a("| PARKED carrying its named missing evidence | `decision` | the tool "
      "cannot compose an evidence predicate that can fire, and the literal "
      "`false` it used to write is a softlock `item check` reports; the desk "
      "is asked to state the evidence as a predicate, then re-grade |")
    a("| slot-incomplete (everything else) | `decision` | NEW with a decision "
      "naming what the desk must supply — never `NONE` |")
    a("")
    bt = blocker_types(read.entries)
    a("**Blockers written, PER TYPE.** A total is the number that hides the "
      "untyped one, so there is no total here:")
    a("")
    a("| blocker type | entries |")
    a("|---|---|")
    for typ in ("decision", "evidence", "item-id", "NONE", "untyped"):
        a(f"| `{typ}` | {bt.get(typ, 0)} |")
    a("")
    # lc-210: THE OLD SENTENCE CALLED A NON-ZERO `untyped`/`NONE` "A FINDING"
    # AND NOTHING CONVERTED ONE. `blocker_types` feeds only these tables, and
    # `migration_blocker` can emit no blocker that classifies as `item-id`,
    # `NONE` or `untyped`, so those rows are 0 by construction: a check no
    # input can falsify is deleted (law 22), and a claim in prose beside a
    # mechanism that does not exist is held by nothing (law 26). The rows stay
    # as arithmetic; the finding claim does not.
    a("The `item-id`, `NONE` and `untyped` rows are 0 BY CONSTRUCTION: the "
      "write-rules emit only `decision`-led blockers, so no input can put an "
      "entry in them. They are printed as arithmetic over what the rules "
      "emit, NOT as a check — nothing here turns a non-zero into a finding. "
      "Under the closed goal vocabulary nearly every migrated open item is "
      "slot-incomplete anyway, so the `decision` count will LOOK like \"all\" "
      "— which is precisely why the criterion is stated per type.")
    a("")
    a("**The done home holds no blocker.** The write-rules are about OPEN "
      "items; a blocker in the closure home is a shape finding, not a "
      "migration output. This migration writes nothing into the done home but "
      "the verbatim archive, so the property holds by construction — and it "
      "is CHECKED by the done home's own shape check rather than assumed.")
    a("")
    if heading_shape:
        a("## How an entry is GRADED in the `heading` shape")
        a("")
        a("The SECTION — the level-1/2 heading an entry sits under — is this "
          "carrier's only grading statement, so it alone decides. The body's "
          "lead word is not read for a grade and the title is not scanned "
          "for a closure word: the titles are prose headings, in which a "
          "closure word is ordinary language.")
        a("")
        a("| the section's first word | disposition |")
        a("|---|---|")
        a("| one of the closure headings read | archived VERBATIM to the "
          "done home, body included |")
        a("| a section §4 row 1 CUTS (`"
          + "`, `".join(CUT_SECTIONS) + "`) | cut — counted, not migrated |")
        a("| UPPER-CASED, a word in the rule table below | that word's rule, "
          "unchanged |")
        a("| anything else | ungraded |")
        a("")
        a(f"**Closure heading(s) read:** "
          + ", ".join(f"`## {s}`" for s in read.closure_sections)
          + f" — {read.closure_sections_why}.")
        a("")
        a("The heading is stated rather than assumed because the two "
          "failures look identical from outside: \"no entry sat under a "
          "closure heading\" and \"this run looked under a heading this "
          "carrier does not use\" both produce a zero here.")
        a("")
    else:
        a("## What a CLOSED entry is (lc-18, lc-19, lc-21)")
        a("")
        a("A source carrier states a closure in three shapes, and this run read "
          "all three. A closure written back into the open carrier is the one "
          "migration defect that is SILENT — the entry lands looking exactly "
          "like work nobody has started.")
        a("")
        a("| shape | disposition |")
        a("|---|---|")
        a("| a CLOSURE GRADE WORD at the bullet start (`"
          + "`, `".join(items_mod.GRADES_CLOSED)
          + "`) | archived verbatim to the done home |")
        a("| an entry under the carrier's own CLOSURE HEADING | archived "
          "verbatim to the done home |")
        a("| a closure word standing alone LATER in an ungraded title | "
          "**REFUSED** — reported, never written either way |")
        a("| an OPEN grade word under the closure heading | **REFUSED** — the "
          "word says open and the section says closed |")
        a("")
        a(f"**Closure heading(s) read:** "
          + ", ".join(f"`## {s}`" for s in read.closure_sections)
          + f" — {read.closure_sections_why}.")
        a("")
        a("The heading is stated rather than assumed because the two failures "
          "look identical from outside: \"no entry sat under a closure heading\" "
          "and \"this run looked under a heading this carrier does not use\" "
          "both produce a zero here.")
        a("")
        a("**The SECTION decides before the TITLE does, and the order is the "
          "rule.** An ungraded entry under a closure heading carries no grade "
          "word precisely BECAUSE the heading already said it. Scanning its "
          "title for a closure word first would refuse every one of them as "
          "ambiguous — a guard firing on legitimate work, which is the repair "
          "that trains a reader to discount the warning that will one day be "
          "real.")
        a("")
        a("**A date-led bullet with no grade word — `2026-08-23 — title` — is "
          "the same precedence, admitted under this same rule.** It is neither "
          "bold at the start nor grade-word-led, so outside a closure heading it "
          "reads as prose; under one it is the heading's own idiom for a closed "
          "entry and archives verbatim like any other (lc-72).")
        a("")
    a("**Closure bodies are archived VERBATIM, at a named line range, and "
      "are never re-rendered as items.** A closure's body is the author's "
      "own record of what closed and why; re-rendering it into slots would "
      "be a paraphrase of a body nobody reads twice. This is a DRY RUN, so "
      f"the source in `{src_name}` is untouched and the range still "
      "resolves.")
    a("")
    a("## Grade-word rules (design §4 row 1, §3.1)")
    a("")
    if heading_shape:
        a("IN THIS SHAPE THE SOURCE WORD IS THE SECTION'S FIRST WORD, "
          "upper-cased — `Ready` reads as `READY` — and no word is read from "
          "a bullet. The table is the same one, whole.")
        a("")
    a("These classify the SOURCE word — which entries are entries, which are "
      "closures, and which are unclassifiable. An OPEN grade is then "
      "overridden to NEW by the write-rules above; the mapping is kept "
      "because it decides UNCLASSIFIED, and because a reader needs to see "
      "which word each entry carried.")
    a("")
    a("| source grade word | §4 row 1 says | after the §3.1 write-rules |")
    a("|---|---|---|")
    for word, (grade, why) in RULES.items():
        if grade in items_mod.GRADES_CLOSED:
            a(f"| `{word}` | {grade} | **CLOSED** — {why} |")
            continue
        shown = "NEW" if grade == "PARKED?" else grade
        a(f"| `{word}` | {shown} | NEW — {why} |")
    a(f"| (ungraded) | {UNGRADED_RULE[0]} | NEW — {UNGRADED_RULE[1]} |")
    a("| (ungraded, under a closure heading) | — | **CLOSED** — "
      f"{SECTION_CLOSURE_RULE} |")
    a("| anything else | — | **UNCLASSIFIED**, reported with its grade word "
      "and line number (D-f). Never guessed. |")
    a("")
    a("## Outcome per class")
    a("")
    counts: dict = {}
    for e in read.entries:
        key = e.grade_word or "(ungraded)"
        if e.closure:
            target = "CLOSED → the done home"
        else:
            target = e.grade or "UNCLASSIFIED / AMBIGUOUS"
        counts.setdefault((key, target), 0)
        counts[(key, target)] += 1
    a("| source grade word | → | entries |")
    a("|---|---|---|")
    for (word, target), n in sorted(counts.items(), key=lambda kv: -kv[1]):
        a(f"| `{word}` | {target} | {n} |")
    a("")
    a("## Entries by source section")
    a("")
    a("| section | entries |")
    a("|---|---|")
    for name, n in read.sections.items():
        a(f"| {name[:90]} | {n} |")
    a("")
    if read.non_entry_bullets:
        a("## Non-entry bullets — prose, not migrated")
        a("")
        a("Top-level bullets that are neither bold nor led by a "
          "grade-shaped word. They sit in the carrier's PROSE sections and "
          "are listed here so that 'not migrated' is a visible decision "
          "rather than a silent omission.")
        a("")
        for lineno, section in read.non_entry_bullets:
            a(f"- `{src_name}:{lineno}` — section: {section[:70]}")
        a("")
    if not heading_shape and read.other_marker_lines:
        a("## Lines under another list marker — NOT read as entries")
        a("")
        a("Top-level lines opening with `* ` or `+ `. The bullet shape reads "
          "`- ` as the bullet, so each of these joined the entry above it "
          "and is no `- ` bullet: it sits OUTSIDE the bullet identity above. "
          "Listed so that an entry somebody wrote under another marker is a "
          "line a reader can go and look at rather than a silent omission.")
        a("")
        for lineno, section in read.other_marker_lines:
            a(f"- `{src_name}:{lineno}` — section: {section[:70]}")
        a("")
    if heading_shape and read.outside_bullets:
        a("## Bullets outside any entry — not migrated")
        a("")
        a("Top-level bullets under no level-3 heading: a section's own "
          "preamble, or the body of a heading that was cut. In this shape a "
          "bullet is never an entry, so these are carried by nothing — "
          "listed so that 'not migrated' is a visible decision rather than "
          "a silent omission.")
        a("")
        for lineno, section in read.outside_bullets:
            a(f"- `{src_name}:{lineno}` — section: {section[:70]}")
        a("")
    if heading_shape and read.cut_headings:
        a("## CUT by §4 row 1 — headings in a cut section")
        a("")
        a("\"`## Grades` prose declarations, `Closure-home:` line, declared "
          "extra words | CUT — the tool owns the vocabulary\". Each heading "
          "below sits in such a section; it is counted and not migrated, and "
          "its body belongs to no entry.")
        a("")
        for lineno, section in read.cut_headings:
            a(f"- `{src_name}:{lineno}` — section: {section[:70]}")
        a("")
    if read.cut_bullets:
        a("## CUT by §4 row 1 — the grade-vocabulary declarations")
        a("")
        a("\"`## Grades` prose declarations, `Closure-home:` line, declared "
          "extra words | CUT — the tool owns the vocabulary\". The bullets "
          "below DESCRIBE the old carrier's grade words; they are not work "
          "items, and the successor's vocabulary is the tool's closed five. "
          "Listed rather than dropped in silence — the first run of this "
          "migration migrated them as items, which is what a cut nobody "
          "prints looks like from the other side.")
        a("")
        for lineno, section in read.cut_bullets:
            a(f"- `{src_name}:{lineno}` — section: {section[:70]}")
        a("")
        a(f"The successor's closure home is named by "
          f"`.claude/lifecycle.json`'s `closure-home` key, not by a "
          f"`Closure-home:` line in the carrier: one fact, one home, and the "
          f"declaration is where every reader already resolves it.")
        a("")
    a("## Closures routed to the done home")
    a("")
    closures_back = [e for e, _ in reimported if e.closure]
    if not closures and closures_back:
        # NOT THE ZERO BELOW. That one says the source STATES no closure;
        # here it states some and the archive already holds every one.
        a(f"**None routed by this run.** `{src_name}` states "
          f"{len(closures_back)} closure(s), and `{ctx.done_path.name}` "
          "already carries each one's own marker from an earlier run of this "
          "migration. They are counted as re-imports above and were not "
          "archived a second time.")
    elif not closures:
        a(f"**None — zero.** No entry in `{src_name}` carried a closure grade "
          "word and none sat under "
          + ", ".join(f"`## {s}`" for s in read.closure_sections)
          + ". The zero is stated because an omitted line reads as \"checked "
            "and clean\" whichever of the two it was.")
    else:
        a(f"{len(closures)} entry/ies. Each body is in "
          f"`{ctx.done_path.name}` VERBATIM, under the archive heading, "
          "preceded by a comment naming its source line range and the rule "
          "that routed it.")
        a("")
        a("| line | source grade word | section | rule |")
        a("|---|---|---|---|")
        for e in closures:
            a(f"| `{src_name}:{e.line}-{e.end_line}` | "
              f"`{e.grade_word or '(ungraded)'}` | {e.section[:40]} | "
              f"{e.rule[:110]} |")
    a("")
    a("## UNCLASSIFIED and AMBIGUOUS — findings for the desk")
    a("")
    if not unclassified:
        a("**None — zero.** Every entry read matched a rule or a closure "
          "shape.")
    else:
        a(f"{len(unclassified)} entry/ies match no rule, or are AMBIGUOUS "
          "about whether they are closed. Each is reported with its line "
          "number and its reason and was NOT written to either successor "
          "home. This is a finding for the desk: a guessed mapping is a "
          "design decision taken by the migration and invisible afterwards, "
          "because it looks exactly like a rule. **The entries themselves "
          "are quoted in the RUN's output, not here** — this file is "
          "generated into a tree that may be public and it describes rather "
          "than republishes.")
        a("")
        a("| line | grade word | section | why |")
        a("|---|---|---|---|")
        for e in unclassified:
            a(f"| `{src_name}:{e.line}` | `{e.grade_word}` | "
              f"{e.section[:40]} | {e.unclassified_why} |")
    a("")
    a("## What this migration does NOT carry, named rather than discovered")
    a("")
    a("- **`goal`, `done-criterion` and `evidence` have no rule in §4 row "
      "1.** Only the write-set does (\"write-set absent → UNKNOWN\"). A slot "
      "cannot be empty, so `goal` is written `UNKNOWN`, and so are the "
      "`write-set` and `done-criterion` of an entry that does not state them "
      "under their literal label (`--entry-shape heading` only; counts "
      "below), at the same width the design gives the write-set. "
      f"`evidence` carries the source line range in `{src_name}`. The design "
      "gap is reported, not closed here.")
    for slot, c in slot_outcomes(read.entries).items():
        a(f"  - `{slot}` — filled from the entry's own label: "
          f"{c['filled']}; left `UNKNOWN`, no label: {c['unlabelled']}; "
          f"left `UNKNOWN`, labelled in more than one paragraph: "
          f"{c['repeated']}")
    a("- **The PARKED branch of §4 row 1 is unreachable over this carrier.** "
      "\"PARKED→PARKED with a typed blocker or NEW\" turns on a typed "
      "blocker, and the old carrier has no blocker slot; no rule in the "
      "design derives one from a body. Every PARKED entry therefore takes "
      "the NEW branch, and the parked-ness — which court the item waits in "
      "— is not carried across. That is the largest single information loss "
      "in this migration and it is a decision for the desk, not for the "
      "tool.")
    if heading_shape:
        a("- **A level-3 heading under ANY section migrates as an item, "
          "because §4 row 1 states no rule that stops it.** A section whose "
          "first word is no rule-table word grades its headings as ungraded, "
          "and an ungraded entry becomes a NEW item. Only `## Grades` is CUT "
          "by name. The per-section table above is where this is visible, "
          "and whether a narrative section's headings are wanted as items "
          "is the desk's call, not a rule this tool may invent.")
    else:
        a("- **A NARRATIVE section's bold bullets migrate as items, because §4 "
          "row 1 states no rule that stops them.** The rule list covers grade "
          "words and \"ungraded\", and a handoff paragraph's bullet is ungraded — "
          "so it becomes a NEW item. Only `## Grades` is CUT by name. The "
          "per-section table above is where this is visible: a section whose "
          "heading is a status narrative rather than a queue contributed entries, "
          "and whether that is wanted is the desk's call, not a rule this tool "
          "may invent.")
    a("- **Live entry BODIES are not carried.** An item's slots are one line "
      "each; the old entries are paragraphs. In this DRY RUN the bodies stay "
      f"in `{src_name}`, and git keeps them either way — but a later act "
      "that retires the old carrier drops them to history, and that is worth "
      "deciding rather than discovering.")
    a("")
    a("## Working the migrated carrier — what its first sessions meet cold")
    a("")
    a("Each line below is a fact the first re-grade lanes on a freshly "
      "migrated carrier each had to rediscover. Stated once, here, because "
      "this report is what a newly governed repo reads.")
    a("")
    a("- **A migrated blocker clears by RE-GRADING the item, not by a ledger "
      "answer.** Read the source body the `evidence:` slot points at, fill "
      "the slots it decides with `item amend <id>`, then set the blocker the "
      "body really has (`--blocked-by NONE`, or a typed one) or `item close "
      "<id> --drop`. Each minted question names its own item, so an answer "
      "written anyway clears that item only.")
    a("- **Read an item through `item slots <id>`, never by grepping the "
      "carrier.** An amendment is APPENDED and supersedes the slot line "
      "above it, so a raw `blocked-by:` match reads the value that is no "
      "longer in force.")
    a("- **An `evidence <predicate>` exits 0 when the evidence has ARRIVED, "
      "1 while it has not, 2 or more when the predicate is broken.** That is "
      "the reverse of a check's 0-clean, so a check wrapped as a predicate "
      "needs its codes remapped, could-not-verify to broken included.")
    from . import verbs as verbs_mod
    a(f"- **The verbs commit what they write, with the attribution in "
      f"`{verbs_mod.COMMIT_TRAILER_ENV}`.** Unset, it names the session from "
      f"`{verbs_mod.SESSION_ID_ENV}`, and carries none where that is unset "
      "too. A block holding only its co-author half is dropped whole, on "
      "purpose.")
    a("")
    a("## The migration's own RESIDUE, booked as `tend` items (§3.1b)")
    a("")
    a("A migration leaves consumers of the OLD carrier still pointing at it, "
      "and nobody is scheduled to notice — the assumed-delivery class, where "
      "a write with no committing actor ACCUMULATES and the only detector is "
      "a count of what piled up. The migration is the one party that knows "
      "its residue exists at the moment it creates it, so it books it: a "
      "`tend` item (the plugin-reserved meta-goal — self-work advances no "
      "DOMAIN goal and could not otherwise be booked at all), PARKED on the "
      f"decision \"{RESIDUE_DECISION}\".")
    a("")
    if readers_why:
        a(f"**COULD NOT VERIFY — {readers_why}.** The tracked files were not "
          "searched, so nothing was booked. This is not the same answer as "
          "\"no consumer is left\", and the two would print the same zero.")
    elif not readers:
        a(f"**None — zero.** No tracked file outside the migration's own "
          f"outputs names {src_label or 'the source carrier(s)'}. The zero is "
          "stated HERE rather than booked as an item: an item saying \"none\" "
          "would be a permanent parked lie on every session's banner, and an "
          "omitted line reads as \"checked and clean\" whichever of the two "
          "it was.")
    else:
        a(f"**{len(readers)} tracked file(s)** still name "
          f"{src_label or 'the source carrier(s)'} — one item, its "
          "`write-set` and `evidence` naming every one of them:")
        a("")
        for path in readers:
            a(f"- `{path}` — {readers[path]}")
        a("")
        a("SEARCHED: the files git TRACKS (`git grep -n -I -F` over the work "
          "tree), fixed-string so a `.` in a basename cannot match any "
          "character. EXCLUDED: the source carriers, the successor homes and "
          "this report — each of which names the old carrier by "
          "construction, so a search without those exclusions would book a "
          "residue item for the migration's own output in every repo it ever "
          "ran in. An UNTRACKED file naming the carrier is out of scope: it "
          "is not a consumer the migration broke.")
    a("")
    a("**What is NOT booked here, each for a stated reason.** The frozen "
      "ARCHIVE rides the `done bodies` kind's declared COMPACTION exit (the "
      "retire lane, R20/R22) — R22 withdrew every size cap, so there is no "
      "line-count tripwire in this system and none is invented here; booking "
      "it would re-add a banned cap and double the retire lane. The "
      "un-decomposed METHOD FILE rides the FILE SWEEP (§4): no universal "
      "marker exists for a tool to key on. No class is claimed twice.")
    a("")
    a("## Where these findings WENT (R3)")
    a("")
    a("**A finding in an audit nobody routes is a finding nobody acts on.** "
      "§3.8c bullet 8 sends this report's findings into the carrier as ITEMS "
      "via intake, and has the report point at the item ids rather than "
      "carrying the findings itself. The table below is READ FROM THE "
      "CARRIER at report time — items whose `evidence` slot cites this file — "
      "so it cannot go stale against it, and an empty table means the routing "
      "has not happened rather than that there was nothing to route. There "
      "is a third reading, and it is not an empty table: the carrier could "
      "not be read at all, which is rendered as COULD NOT VERIFY.")
    a("")
    routed = routed_items(ctx, report_rel)
    if routed is None:
        a(f"**COULD NOT VERIFY — the routing home `{ctx.items_path.name}` "
          "exists and could not be read** (unreadable or not valid UTF-8), so "
          "which findings are routed to items is unknown. This is not the "
          "first-run case and not an empty table.")
    elif not routed:
        a("**None yet.** On the FIRST run of a migration this is expected and "
          "says so: the items are added after the report exists, and "
          "`lifecycle migrate --report-only` re-renders this section once "
          "they do. On any later run an empty table is the finding.")
    else:
        a("| item | grade | blocked-by | requirement |")
        a("|---|---|---|---|")
        for it in routed:
            a(f"| `{it.ident}` | {it.grade} | "
              f"`{it.slots.get('blocked-by', '')[:40]}` | "
              f"{it.slots.get('requirement', '')[:150]} |")
        a("")
        a(f"{len(routed)} finding(s) routed. Each is an ITEM with a typed "
          "blocker, so it sits in a named court and the retire lane can see "
          "it age — which is the whole difference between a routed finding "
          "and a paragraph in a file.")
    a("")
    a("## Ledger")
    a("")
    if ledger_count is None:
        a(f"COULD NOT VERIFY — {lwhy}")
    else:
        a(f"`{ctx.ledger_path.name}` holds {ledger_count} line(s). Nothing "
          "migrates into the ledger (§3.6, §4 row 1); the acceptance "
          "criterion is that this number is zero, and it is printed as a "
          "number because \"nothing migrated\" and \"nothing was counted\" "
          "read the same in prose.")
    a("")
    return "\n".join(L) + "\n"
