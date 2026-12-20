# lifecycle — working discipline

> **RETIRED 2026-12-20, not live.** Operator decision (dotfiles
> LEDGER, "Is the lifecycle tool retired?"): the governance weight
> no longer paid. No repo declares `.claude/lifecycle.json` any more,
> the hooks that read it were removed, and `~/.local/bin/lifecycle`
> was renamed to `lifecycle.retired`. The repo is kept as history;
> the carriers it wrote stay as plain files in their repos.

A Claude Code plugin: lifecycle management for everything a repo
persists. The primitive is the KIND, not the item — every kind of
thing a repo keeps is registered in that repo's
`.claude/lifecycle.json` with seven declared stages (home, writer,
reader, staleness, exit, **growth**, **trigger**), and a kind with an
undeclared stage is a checker finding.

## Grounding — read before your first write

**The floor is the reading roster** (`.claude/required-reading.json`),
and it is ENFORCED: a gate arms on your first write in this repo. It
carries `docs/purpose.md`, the north star.

**Opened when the work needs them:** `docs/the-loop.md` (the gap map)
for work on a seam or its observer; `docs/answerable-not-felt.md` with
its research companion, which corrects its central framing, for new
mechanisms and schema changes.

**Everything else is found, not listed.** `kind list --digest` is the
index: one line per kind, home and newest member. This block is a
pointer, never a second corpus — a list that grows here is one nobody
reads.

**Growth is controlled by FLOW, never by size (R22).** The sixth stage
takes `bounded-by-exit`, `compacted` or `unbounded-with-reason`; the
alarm is a kind that GREW WITHOUT AN EXIT EVENT, whatever its count.
There are no caps. One schema version per repo, stamped in the
declaration; a carrier whose `schema:` line does not EQUAL it is a
finding. Exempt: a RECORD home is pinned at the version it closed at
(`carrier_homes` names the homes the rule reaches).

Design of record: `carrier-rework-design-2026-08-26.md` in
claude-code-cache-fix (`docs/directives/`), revision 2. Where this repo
and that document differ, the design wins and the difference is a defect
here.

**This file is this repo's declared LAWS file.** Laws bind; they do not
explain themselves. A law that was earned cites a dated entry in
`JOURNAL.md`; a journal entry nothing cites is stale by change-coupling.
Incidents and corrections go there, never beside a law. Its size is
reported, never refused (R22).

## The INVARIANTS — this plugin's definition of "controlled"

Distinct from LAWS (how a session acts in a repo) and from REFUSALS (checks
the tool runs): **invariants are properties that must hold of the workspace at
every moment, whoever worked last, and they do not care who broke them.** They
open these docs because the refusal registry is DERIVED from them — a row
exists to defend an invariant, and a row defending none is a row nobody can
justify. A declaring repo is held to them by the tool, may add its own in its
declaration, and may never subtract.

1. Every persisted thing resolves to a registered kind.
2. Every kind has an owner for every stage: home, writer, reader, staleness,
   exit, growth control.
3. One home per kind; a fact lives in exactly one place.
4. Nothing dangles: every typed reference resolves; every lane has a reader;
   every producer has a disposition; every detector has a home.
5. Every exit is recorded — a move, a compaction, a drop, each with its reason
   and its commit.
6. Every autonomous decision is recorded with its basis before the act, and is
   redirectable.
7. Nothing enters without a reason: an item names its requirement and goal; a
   kind names why it exists; an unbounded kind names why.
8. Growth is controlled by flow, never by size.
9. What the tool cannot enforce is labelled prose-rest, never presented as
   enforced.

## The LAWS

1. **Three answers, always**: clean / finding / could-not-verify. A finding
   and an unreadable input never share an exit code. (J1)
2. **Every refusal is a registry row with the input that fires it, proven red
   first**; one that cannot be fired is labelled PROSE-REST, never deleted.
   (J2, J17)
3. **The registry is the source**; a table of it elsewhere is a snapshot, and
   every site that emits a finding maps to a row. (J2, J3)
4. **A module-load or import error is not a discriminating red.** State which
   side was old and where the expectation came from; baseline green first. (J4)
5. **A check resting on another tool's exit code draws its own red and green
   from that tool first**, in the mode the code will use. (J5)
6. **No hardcoded machine path, login, repo root or XDG root**; boundaries are
   derived at run time. (J6)
7. **The leak scan is armed before the first commit** and runs on every push; a
   clean scan never shown to fire proves nothing. (J7)
8. **The tool is the only writer of its carriers, and their reader**: current
   truth comes from `item slots <id>`, amendment history from the raw block,
   never from a hand-cut slice. A deliberate rewrite is declared under
   `carrier-rewrites`. (J8, J23)
9. **A two-file move is one act**: append, delete, commit. A crash leaves a
   DUPLICATE, never a loss. (J8)
10. **READY is judged, never derived.** Blocker clearance decides
    schedulability only. (J9)
11. **A guard that fires on legitimate work stops the lane**; the repair is a
    declared exemption the guard verifies, never a softened predicate and never
    `--no-verify`. (J10)
12. **Versions climb and never go backwards**; the birth series is `0.1.x`.
    (J10)
13. **The CLI resolves by name through a symlink from the dev checkout**
    (`~/.local/bin/lifecycle`, a link row in dotfiles' `bootstrap/manifest.py`);
    it is not installed as a Claude Code plugin. (J29)
14. **`ITEMS.md` carries a schema line**; the tool refuses above its floor.
    (J8)
15. **Every registered kind declares all its stages**, unimplemented ones
    included; undeclared is a finding. (design §3.0; no incident yet, J29)
16. **Templates carry no project identifiers**; a public repo refuses a foreign
    binding, and a missing declaration means refuse. (design §3.1; no incident
    yet, J29)
17. **Reports are booked from the file, never the summary**, and every figure
    is re-run before it is believed. A console rendering is a summary too: read
    the result object. (J11, J24)
18. **A brief is not amended after dispatch**: the executor re-reads it at HEAD
    before each verifier run, and a correction that matters is a
    stop-and-redispatch. (J12)
19. **An unverified negative that agrees with a suspicion gets the free
    probe.** (J13)
20. **What a push carried is settled at the remote**, never by the reflog or
    the hook's printed range. (J14)
21. **A lane that finds a defect in its own shipped code after its report
    REPORTS it**; its write grant is over. (J15)
22. **A check no input can falsify is deleted, not registered.** (J16)
23. **A design line that names a thing names its home, writer and reader.**
    (J20)
24. **A named verb is placed in a stage and a named refusal has its firing
    input; a write set names the file that REALIZES each change AND every file
    that must move with it.** (J20, J22, J25, J26; worked examples J29)
25. **Every schema change ships its migration, dry-run first, over every
    declared repo. The apply reads back from the artifact before it says
    applied, and afterwards only the new state exists.** (J21, J28; J29)
26. **A design first asks whether the DEFAULT can make the writing
    unnecessary, then what must be WRITTEN whose absence is computable.** The
    slot demands the statement, never the answer. A claim in prose beside a
    mechanism is held by nothing. (J27, J28; J29)

The sections below are OPERATIONAL REFERENCE, not laws.

## The two exit-code contracts — do not unify them

- **A `lifecycle` verb exits** `0` clean · `2` a finding · `3` could
  not verify.
- **A lane's `Trigger:` predicate**, a command `lane list` executes,
  **exits** `0` fire · `1` quiet · `>=2` broken.

`lane list` EXITS under the first while READING the second: a broken
predicate makes it exit `2` because it found something. Which answer wins
when a run holds both is decided in `exits.worst()`, its only home.

## Discipline

- **A check counts only once it has gone RED on the real defect**, with
  the arrangement recorded: disable ONE named condition and watch that
  bite go red.
- **The refusal table is one source for two consumers**, the acceptance
  test and `lifecycle --test`: rows live in
  `plugin/cli/lifecycle_core/refusals.py` as executable firing inputs.
- **The leak scan runs before the irreversible boundary.**
  `tools/absence-scan.mjs` runs on every push through
  `.git/hooks/pre-push`, a symlink to `tools/git-hooks/pre-push`. Where
  `core.hooksPath` is set, the machine-wide `pre-push` chains to it. NOT
  protected: a hooks path that does not chain, and a fresh clone, which
  has no symlink until it is laid down.
- **Nothing crosses the seam.** Templates carry no project identifiers
  upward; a repo file declares and never restates downward.

## Role files

- `LEDGER.md` — one entry per line, append-only. Read its tail before
  re-deriving anything that may be settled.
- `ITEMS.md` / `ITEMS-DONE.md` — the item carrier and its closure home;
  `lifecycle item add` is the only admission path (law 8). A third open
  grade, `STANDBY`, means decision-complete and not scheduled; READY is
  reserved for items an open arc cites. `item bench` and `item promote`
  move between them, each with a reason, and `item ratio` says when a
  pass is owed.
- `BACKLOG.md` — retired 2026-09-12. Citations `BACKLOG.md:<line>`
  resolve at the pinned commit: `git show 5c257ec:BACKLOG.md`. (J29)
- `JOURNAL.md` — incidents behind the laws, and what this file used to
  carry beside them.
- `dev-notes/` — maintenance layer, never loaded by operational files;
  it does not move.
- `tools/`, `test/` — repo-owned checks. `absence-scan.mjs`, its test and
  `tmpdir.mjs` began as copies of claude-code-cache-fix's and are edited
  here; a fix in one copy does not reach the other. (J29)
- `plugin/cli/` — the `lifecycle` entry point and its package.

## The two carrier invariants a reader must not conflate

- **Conservation has a SIGN.** SHORT (`items + done` below `baseline +
  added − compacted`) means a body left without a closure. OVER means the
  homes hold more than was admitted, ordinarily an interrupted close, and
  is recoverable.
- **DUPLICATE is the move's design working.** Delete the LIVE copy once
  the done copy is confirmed complete.

## The router, and the ONE trigger evaluator

`lane list` is generated over `~/.config/lifecycle/repos` and each listed
repo's declaration. It prints every repo's resolution state longhand: an
absent roster is BROKEN, an unresolved repo is NAMED, zero lanes get a
line.

`lanes.evaluate_trigger` is the only evaluator, for a lane's `Trigger:`
and for an `evidence <predicate>` blocker alike. For a blocker the
condition holding means the evidence ARRIVED: `0` is UNBLOCKED, `1` is
waiting, `>=2` is a FINDING, never a wait.

## Verify

```bash
python3 tools/verify-suite.py                              # the CLI suite off the result object:
                                                           # skips are their own count, and a
                                                           # skipped REACH ARM is exit 3, not clean
python3 plugin/cli/lifecycle --test                        # roster + coverage + ROUTE SETS
python3 tools/prove-rows.py                                # every row, red-first
python3 plugin/cli/lifecycle audit                         # the walk, read-only: growth,
                                                           # the laws scope audit, the
                                                           # judgment register's fire-rate
node --test test/absence-scan.test.mjs                     # the leak scan's bites
node tools/absence-scan.mjs --git-range EMPTY..HEAD        # the leak scan itself
```

`python3 tools/verify-claude-md.py` EXECUTES the block above and checks
any count this section states.

`lifecycle --test` runs every row's plant AND control, then checks that
every emit site maps to a row and that each row's text names no more and
no less than the routes the code watches. It reads the SOURCE: a refusal
the prose requires and the code lacks is invisible to it.

`tools/prove-rows.py` disables one named condition per arrangement and
asserts that the named row changes and nothing but its siblings
(`Row.finding_row`) does. Two duties when adding a row: run the new
arrangement also at an INERT anchor, which must FAIL; and re-check every
existing arrangement that mutates the expression your row reads. (J29)

## Carve-outs

**Pushing this repo is standing-authorized (operator, 2026-08-28).**
Their words, first-hand, in answer to a held wave-5 push: *"push, an
doyu can always push"*. So `main` here is commit-and-push like
dotfiles: claim the log as its own command, push as its own command,
no round trip to ask.

Scope: the PUSH to `origin/main` only. Publishing a marketplace entry, a
release or anything else under the operator's accounts stays theirs. The
mechanical guards still bind: the leak scan and the full suite run, and a
marked subagent commit that no record carrier names is BOOKED before the
push, never waved through with `PUSH_UNBOOKED_SUBAGENT_OK`.
