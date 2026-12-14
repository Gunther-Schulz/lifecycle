# lifecycle — ledger
#
# On-disk ledger for this repo. From the schema wave on, the TOOL owns the
# region above the archive heading: one fixed-slot line per decision event
# (`superseded:` / `rejected:` / `dropped:` / `decision:`), written by
# `lifecycle ledger add` for the slots and by the SESSION for the reason
# prose. `lifecycle ledger check` grades it, and the gated readers —
# `ledger rejected --for <item>`, the intake join's rejected-line print —
# are what it exists for.
#
# The comment block you are reading is licensed by the schema wave (§3.8c):
# before it, the first non-blank line had to BE the version, so a carrier in
# a public repo could not say what it was for.
#
# **Consumer:** any session working in this repo — read before re-deriving
# something that may already be settled. Boundaries: work items go to
# `ITEMS.md` (via `lifecycle item add`), standing rules to `CLAUDE.md`,
# incidents and their lessons to `JOURNAL.md`, maintenance notes to
# `dev-notes/`.

schema: 6
decision: the sixth kind stage under R22: keep the key spelled `bound` or replace it → replace it with `growth`, closed to bounded-by-exit/compacted/unbounded-with-reason; `bound` IS the cap concept R22 withdrew and a key whose body has moved is a label that misleads (§3.0b invariant 2 already says growth control)
decision: where the laws SIZE and SCOPE are reported once the 60-line cap is withdrawn → in `lifecycle audit`, not `kind check`: `kind check` validates the DECLARATION, and a prose-content finding inside it left the verb unable to answer CLEAN over a healthy repo
decision: whether `item close` leaves the blocker on the moved body → no: it CLEARS it, so no blocker survives in the closure home; only a `decision` blocker is recorded as `blocker-moot:`, since item-id and evidence blockers are not left hanging by a close
decision: how the plugin declares the git hooks it ships, given `hooks` in plugin.json → under `git-hooks`: measured on this machine, `hooks` is Claude Code's harness hook map (ai-bureau's manifest is the live example), so a git hook declared there breaks the plugin at install time
decision: what a repo with NO legacy closure home passes to `migrate` → `--from-done NONE`, an explicit statement by the caller; an absent file stays COULD NOT VERIFY, because a stated absence and an unread file are different answers
decision: where the plugin's own pre-tool prose ledger lives now that the tool owns LEDGER.md → below an `## Archive (pre-migration)` heading, the same mechanism the carrier already uses; held verbatim, counted apart, and `ledger add` writes ABOVE it
decision: whether `producer:plugin-drift-scan` may be named as a reader before wave 3 → no: a `producer:` reference resolves against the producers this declaration's kinds name as writers, and naming one the machine has no home for is law 23's own case
decision: does init seed the declared carriers on a bare repo → Yes: init creates every carrier the declaration names, empty and schema-stamped, so no later verb assumes a file init never made. Ruled by the judgment desk at wave 2 under the operator's standing delegation; design text saying otherwise is amended (3.8b). Recorded wave 3 step 0, 2026-08-27.
superseded: lc-15 by lc-28 — write-set omitted the call site; lane C found it (2f interim, 2026-08-27)
decision: who builds lc-17 merge mode, after two lanes were briefed for it → B2 builds. Lane B was STOPPED (TaskStop) and is absent from the agent listing; its uncommitted work was saved to scratch and reverted; nothing of it is reused. B2 is the only writer in this copy. Dispatcher error, contained, no commit entered history. 2026-08-27.
decision: does the stated reason in lifecycle cbfaee6 hold: that lane opus-lifecycle-bundle's mailbox had failed → NO, refuted 2026-08-27 by the lane's own transcript: all four messages delivered in ONE batch at a turn boundary after its report. The commit and the stop stand on other grounds (uncommitted work in a shared tree); only the reason is withdrawn. Class: dispatch-guards 6822924.
decision: does the item BODY change (rewrite the path out of it) or does the foreign-path class scope change (corpus -> source) to honour the declaration → moot (closed by lc-35)
decision: does the 2026-08-26 line no remote, and none is to be created still bind → SUPERSEDED. The operator created the public remote 2026-08-27 (bar commit 70bc93c, .git/config 22:04:54, gh repo view PUBLIC), the very act that line reserved. Push authority is separate and open at the judgment desk; lifecycle commits stay unpushed until it lands (wave 5, C4)
decision: lc-64 close omitted --ref; where is its payload ref recorded → lc-64 payload 9e2debc, close 6f7660e; the close-ref was not given at close time and closed bodies are immutable, so it is recorded here (the close commit itself also names lc-64)
decision: re-confirm: drop cross-cutting reasoning, or give it a declared home → drop stands; cross-cutting reasoning that must persist is a JOURNAL incident cited by each law it justifies, no reference tier re-introduced (operator as-you-recommend 2026-08-28; design 3.3 amended)
decision: is merge-of-N-carriers a real path worth the dedup, or is --merge-twice out of scope → real path: --merge re-runs legitimately as new source entries appear (cf-328 intake-additions), so a second run must not double-book residue; build the dedup on residue identity (operator as-you-recommend 2026-08-28)
decision: the coordination mechanism SHAPE: typed cross-repo edge (recommended) vs a declared coordination kind vs both → typed cross-repo edge (blocked-by <repo>:<id>) plus the cross-repo detector home and roll-up as one coordination layer, not a separate kind: the dependency is an edge between existing items (operator as-you-recommend 2026-08-28, design 3.1 amended)
decision: re-confirm: drop cross-cutting reasoning, or give it a declared home → moot (closed by lc-69)
decision: the scanner is a byte-identical copy of claude-code-cache-fix's and both copies move together, so the widening lands there first → moot (closed by lc-9)
dropped: lc-9 — OVERTAKEN. The source-scope foreign-path class shipped 2026-08-26: absence-scan.mjs:611-612 declares scope 'source', and this item's own done-criterion ran as a two-arm pair at f09e32d (clean exit 0 / FINDING exit 2). Full basis in the amended evidence slot.
decision: whether the lock is released by deletion or covered by the .gitignore init writes → moot (closed by lc-11)
dropped: lc-11 — OVERTAKEN. The lock is covered: .gitignore:9 is '*.lock', git check-ignore -v ITEMS.md.lock returns a match, and init.py:143 writes that line for a declaring repo, so the done-criterion's second branch holds. Full basis in the amended evidence slot.
dropped: lc-25 — OVERTAKEN. item add commits its own write: executed at f09e32d on a scratch copy, 'item add --join new' printed 'committed: lifecycle: add lc-76', moved HEAD 6f3601b to cf775e4, and left a clean tree. Full basis in the amended evidence slot.
dropped: lc-26 — OVERTAKEN. item amend clears a typed blocker (executed: 'amended-blocked-by: NONE', committed), and ledger-derived unblocking ships. The residual, matching an answer by substance rather than verbatim text, is carried by lc-62. Full basis in the amended evidence slot.
dropped: lc-27 — OVERTAKEN. item amend ships and answers all three recorded sightings (clear a blocker, amend a body, correct a slot). It appends a dated superseding line rather than rewriting in place, which is the recorded-edit shape this item specified. Full basis in the amended evidence slot.
dropped: lc-39 — OVERTAKEN. item promote ships: executed at f09e32d, it wrote 'grade: READY' plus promoted-by and promote-reason on a slot-complete unblocked item and committed, and it refuses over an UNKNOWN slot or a standing blocker. That is law 10's judged act. Full basis in the amended evidence slot.
dropped: lc-54 — DUPLICATE of lc-24, merged there. Same failing test and same red, re-measured at f09e32d as 62/61/1. lc-54's baseline note and its must-not-move arm are carried in lc-24's amended evidence slot.
dropped: lc-57 — DUPLICATE of lc-16, merged there. Both book the missing goal-scoped read, and this body names lc-16 as its own source. Its red-first shape is carried in lc-16's amended evidence slot.
dropped: lc-59 — DUPLICATE of lc-13 plus lc-14, merged into both. It restates the lane-declaration arrow those two already carry, which lc-43's evidence sorts as ONE arrow. Its executed confirmations are carried in both amended evidence slots.
dropped: lc-1 — OVERTAKEN. The named decision was answered by the build: the scanner gained a source-scoped foreign-path class (absence-scan.mjs:611-612, widened 2026-08-26), and the exact input this entry measured as clean now fires, shown against its clean twin. Basis inlined in the evidence slot.
dropped: lc-2 — OVERTAKEN. Both halves of the named decision are answered by the build: 'item check' is the shipped spelling, and plugin.json's git-hooks.pre-commit entry states that the wiring is the plugin install step and why. Basis inlined in the evidence slot.
dropped: lc-4 — OVERTAKEN. The named decision was answered by the build: 'lane register' ships and owns the roster. Executed with --dry-run, it printed that it would append the repo to ~/.config/lifecycle/repos and that the roster goes from 0 to 1. Basis inlined in the evidence slot.
dropped: lc-5 — OVERTAKEN. Both branches of the named either/or shipped: items.py:103 makes blocker-moot and superseded-by real DONE_ONLY_SLOTS, and 'item check' prints its own done-home verdict with a stated scope. Basis inlined in the evidence slot.
dropped: lc-6 — OVERTAKEN. The ledger parser gained the comment-preamble rule (ledger.py:88). Exercised on a scratch copy: a three-line prose header planted above 'schema:' gives 'ledger check: CLEAN, 0 shape finding(s), 0 unreadable line(s)', which answers both halves. Basis inlined in the evidence slot.
decision: where do the 16 line-number citations into BACKLOG.md resolve once the legacy-backlog kind takes its declared delete exit → at the deleting commit's parent 5c257ec, pinned in CLAUDE.md's Role files section; the classification of every entry is the fold-in commit 5c257ec, whose message carries the per-entry triage, and the removing commit is this one
decision: wave-2 R1: dispatcher verification before publishing the lane's six commits → Verified at the artifact, cleared: c6a47e1 5c257ec 2c77eee 0d07304 46261f0 f27e15f. item check CLEAN (55+25, conservation 80), ratio 2.88:1 from 6.09:1, --test 73/73, unittest 326 OK, absence-scan clean, pin proven at 5c257ec:32. Push under this repo's standing carve-out.
decision: anchor on the source blob sha plus range, or on the entry headline text, or declare the pointer approximate and have readers search near it → SOURCE BLOB SHA PLUS RANGE, pinned to the blob the pointers were DERIVED against, not the current file. Drainage desk 2026-09-12, derivable: lc-86 already requires citations to carry the pinned blob inline, so the other options contradict a made decision. Measurement: lc-38 evidence.
dropped: lc-20 — Never a live defect rather than one since fixed: init.py:185 prints the laws branch with the evidence read, unconditionally, and that print landed in 96bb599 (20:19) BEFORE this item own booking commit 40b9c36 (21:31) the same evening. Dropped not DONE: no fix commit exists.
decision: which source establishes visibility, since the tool must not guess: a gh remote read at init time, an explicit required flag, or writing no key at all and letting the consumer treat absence as could-not-verify → moot (closed by lc-84)
dropped: lc-84 — Duplicate of lc-81, same defect at the same construct: init.py:223 hardcoding public false. lc-81 is kept as the earlier id and is decision-complete where this entry left an open blocker. Its motivating case, dispatch-guards public with its declaration corrected by hand, is merged into lc-81.
decision: anchor on the source blob sha plus range, or on the entry headline text, or declare the pointer approximate and have readers search near it → moot (closed by lc-38)
decision: does park APPEND an amended-blocked-by line so its write governs, or REFUSE when a later amendment exists and name item amend --blocked-by as the fix; appending collides with amend's own requirement that every amendment carry a --reason, refusing is cheaper but makes park partial → moot (closed by lc-87)
dropped: lc-87 — Duplicate of lc-112, which survives (a lane is building against it). lc-87 is older and better-scoped; its st-33 field incident and scope read are MERGED into lc-112's evidence. Its parked decision is ANSWERED: park REFUSES. The pair exists because lc-112 asserted --join new without searching.
decision: does item park APPEND an amended-blocked-by line so its write governs, or REFUSE when a later amendment exists and name item amend --blocked-by as the fix → REFUSE, realized by lc-112. Grounded in the file, not taste: render_amendment is the only place the amendment shape is spelled and always emits amend-reason, which cmd_item_amend refuses to default. Appending would make park invent that reason. lc-87's close logged this 'moot'; it is ANSWERED.
decision: prove-rows and concurrent writers (lc-100): reservation, or clone-by-default? → Clone by default; an explicit flag to mutate the invoked tree. The reservation already failed stale once and still depends on being read, which five instances in one day show nobody does. Desk's call, write-set is tools/. Evidence and rejected design: lc-100.
decision: lc-81's unresolved public value: false as shipped in f326fb7, or true as the desk ruled? → True where a remote exists and gh cannot answer; false where there is no remote, as a derivation. Both severity claims were wrong: public gates only check_origin (verbs.py:201), never the leak scan. The direction survives on silent-versus-loud. Built at 704a45d, on top of f326fb7.
decision: two pushed commit subjects name idents the carrier does not match: rewrite the history, or correct the record? → Correct the record. Real mapping: lc-118 unguarded subprocess, lc-119 exit-code decision, lc-120 closure-record repair; lc-121 never existed. Bodies are right, idents off by one, so rewriting pushed history costs more. Cause: idents derived by arithmetic, not read back.
decision: widen the carrier check to match the write side, narrow the write side, or declare the asymmetry intentional with its reason at both sites → widen the carrier check to match the write side: item check also refuses a blocker naming a DROPPED target. The write side already encodes the judgment; the carrier check exists to catch what slipped past it by hand (operator, all-as-recommended via judgment desk 2026-09-13)
decision: does the full body travel into the slot, or does the slot declare itself TRUNCATED with its range → the full body travels into the slot, no truncation: once a source carrier is retired the migrated copy is the ONLY copy, so truncation is silent loss the conservation identity cannot see; carrier size is git's problem, not a reader's (operator, all-as-recommended via judgment desk 2026-09-13)
decision: does every carrier verb COMMIT, or do the read-only-ish ones (desk state, item head) fall outside the invariant, and is migrate exempt because its whole output is a dry-run artifact → every carrier-WRITING verb commits its write or prints NOT COMMITTED (the lc-25/lc-56 contract made uniform); genuinely read-only verbs are outside by construction; migrate's dry-run artifacts are exempt, its carrier writes are not (operator, all-as-recommended via judgment desk 2026-09-13)
decision: whether init seeds the three carriers on a greenfield repo, or the design assigns that act elsewhere → init SEEDS the three carriers on a greenfield repo: empty bodies, headers only, skip-if-present; the seeding act belongs to init, no separate verb. Unseeded carriers answer COULD NOT VERIFY forever (operator, all-as-recommended via judgment desk 2026-09-13)
decision: a procedural note in the Verify section, or narrowing the scan so it does not assert over its own checkout root → narrow the scan so it does not assert over its own checkout root: mechanized, not a note. The measured harm was a lane about to fix a correct instrument; false fires train the override reflex (operator, all-as-recommended via judgment desk 2026-09-13)
decision: whether a DECLARED CUSTOM with a named consumer becomes a fourth disposition beside the sweep's three, or whether every tracked file must resolve to a registered kind with no fourth and the CLAUDE.md consumer note is documentation rather than a disposition → DECLARED CUSTOM is the fourth disposition; the sweep itself verifies the repo CLAUDE.md names the file AND its consumer, and the sweep joins the audit walk (operator, all-as-recommended via judgment desk 2026-09-13)
decision: the verb's spelling and output form: a new item slots verb versus a flag on item ready, plain lines versus a machine-readable mode, and whether it reports one item or the whole carrier. This repo has been bitten by an unspelled verb before (the dropped lc-2), so the spelling is the desk's call → a new verb `item slots <ident>`: plain lines default, --json for machines, one item per call; whole-carrier mode waits for a consumer. No flag on item ready (operator, all-as-recommended via judgment desk 2026-09-13)
decision: the kind's slot schema and closed grade vocabulary, and where the LEGACY segment lives: a marked section inside the same file, or the repo's done home → schema = OBSERVATIONS-FORM.md's four slots; closed grades APPLIED and DISCARDED, one-line reason each; LEGACY is a marked section inside the same file, never the done home (operator, all-as-recommended via judgment desk 2026-09-13)
decision: whether growth-exempt is a FOURTH value in the growth vocabulary or a separate declared flag beside the existing three, and whether the exemption is per kind or per segment (the done-home archive is a segment inside a kind, not a kind) → a FOURTH vocabulary value, closed-history, per KIND, with a segment qualifier the owning kind declares for the done-home-archive case; no separate flag (operator, all-as-recommended via judgment desk 2026-09-13)
decision: which of the three readings is right: (1) the audit should know a deletion record's shape and pass it, (2) the record belongs in a home the audit does not scan, or (3) the finding is correct and a retired repo simply carries it, in which case the entry closes as DROPPED with that reason → reading (1): the audit learns the deletion record's shape and passes it. Sanctioned output that fires a check forever trains the discount reflex; (2) relocates the problem, (3) ratifies it (operator, all-as-recommended via judgment desk 2026-09-13)
decision: does an unresolved declaration value belong in init's EXIT CODE, or is the emitted COULD NOT VERIFY line the whole contract? → the exit code: init exits could-not-verify, not CLEAN, when a declared value was guessed. A machine reading the code cannot see the prose line; scripted callers handling nonzero is the point (operator, all-as-recommended via judgment desk 2026-09-13)
decision: the verb's spelling and output form: a new item slots verb versus a flag on item ready, plain lines versus a machine-readable mode, and whether it reports one item or the whole carrier. This repo has been bitten by an unspelled verb before (the dropped lc-2), so the spelling is the desk's call → moot (closed by lc-77)
decision: if CODEX credits run out while the Claude pool is capped, do this repo's drain lanes fall back to Claude tiers → NO. Clean close instead: lanes integrated or backed out, tree clean, all pushed, closable verdict to the judgment desk, resume at credit reset. A credit-killed lane is a stalled lane, never re-dispatched to Claude. Operator, via dotfiles f749dd2, opened here. Tell: an exit-0-shaped EMPTY run.
decision: does the codex delegation survive the Claude credit reset, or was it interim → STANDING, not interim. Sonnet-class lanes (discovery, brief-covered implementation, verify) stay on certified codex: luna reads, terra implementation and verify. Reviews, desk roles, uncertified cells stay on Claude. The sunset clause is void. Operator, dotfiles 96c9e88, opened here.
decision: what becomes of wave 2's three in-flight codex lanes (lc-34, lc-119, lc-79) at the drain desk's clean close → BACKED OUT, not integrated: mid-red-first when the close landed, and their clones are disposable. Nothing applied, tree clean, all work pushed. The three items stay READY with premises re-grounded this session, so the next desk redispatches from the carrier. No state lost.
decision: what landed in wave A of the lifecycle drain, and under which shas → lc-128 d99d62e; lc-22 1caa4dc a065459 18681de; lc-55 90518a9 da727f6; desk repair e66cb93. Closes b1782ee 43f10f6 f9d7b54, adds 5ce80fa 9839f46 eedb8ca. Opus lanes, guard-checker-bau class. Bodies and evidence in ITEMS-DONE.md.
decision: did the desk's specified design for lc-55's answered case survive measurement → NO. 'Write no blocker-moot line' holds only for a BASE-slot blocker; an amended-blocked-by line survives the close and left the answered blocker undischarged in the done home. The lane diverged with evidence; da727f6 adds a third record form. Detail in lc-55's closure body.
decision: should lc-55's ANSWERED body record carry the answer text and the ledger line number → NO. A line number in a body slot pins a coordinate into a live append-only file (the pointer-rot class this repo pins blobs for), and the answer text would be a second home for a fact the ledger holds, against invariant 3. The record names THAT it was answered.
decision: why does e66cb93 exist, when no item asked for it → Closing lc-22 reddened the battery: two ItemSlotsOverTheRealCarrier arms pinned live idents (lc-22, lc-7) in ITEMS.md, so a legitimate close raised StopIteration. The verb is correct; the anchors were not. Both re-anchored to a property, no-subject as a named skip.
decision: was the basis on which lc-22 was held sound → NO, recorded wrong rather than dropped. The claim that no fixture placed the marker mid-line was refuted at failures=4: the predicate reads the LINE and the slot rendering already prefixed it. The desk's confirmation had reproduced the original framing, not tested it. Real defect: one control.
decision: what becomes of 7d9a0fc, written after lc-125 closed and the lane's grant ended → KEPT, not reverted: desk-verified correct (566 OK, 85/85 CLEAN, exit 3 and counts unchanged), and the lapse was caused by the desk's own close message reanimating the lane. Reverting sound work over a desk-caused fault is destructive. Recorded here since lc-125's closure cannot know of it.
decision: did the NOT-CLUSTERED sentence mislabel anything besides venue → YES, predating lc-125: the other-repo bucket (the path-at-repo foreign form from lc-66/lc-67) has counted as unreadable since lc-123 while being read fine. Repaired in the same commit, not split into its own item, because one sentence carried one defect and splitting after the repair is fiction.
dropped: lc-137 — DUPLICATE of lc-55, which closed at 90518a9 on 2026-09-15 at 14:04, about 2.5 hours before this was booked from a 2026-09-14 body carried across on a venue decision without re-reading this repo. Full account on the dropped body.
decision: drain wave 3: is the lc-120 lane CLOSED or HELD? The desk sent both answers and a later reader meets the earlier one first → HELD, not closed. The directive supersedes the earlier 'write grant over'. Grant is six paths, effective on the desk's signal once the lc-148/lc-145 and lc-146 lanes close. The lane writes nothing meanwhile and re-grounds before building. Body and the two ruled design calls: lc-120's evidence.
decision: Should law 24 keep growing by enumerating realizing surfaces, and does the lane-reported FIFTH surface belong in it? → No to both. Restate at PREDICATE altitude, surfaces demoted to examples; the fifth is read-or-execute overlap and stays lc-139's class. Ruled by dotfiles-89. Booked as lc-152 and HELD: opus-lc120 is live, reads this law, and is building the verb it governs.
decision: does prove-rows mutate a COPY, or does an open window become detectable and make --test answer COULD NOT VERIFY? → prove-rows mutates a COPY (the _coverage_over_copy pattern): the marker adds a refusal and a new way to be wrong, where the copy removes the hazard outright (judgment desk lifecycle-6f, 2026-09-18, on this desk's reproduction)
decision: what is the home for a critique-pass obligation outside a dispatch? → moot (closed by lc-160)
dropped: lc-160 — answered in the negative: the critique pass mechanism is a second party with different information, not a form, so a solo session has no equivalent to build. The mechanizable slice is already taken by red-first proof and prove-rows. Reasoning on the body.
decision: is desk/peer one-directional checking or two asymmetric information holders? → TWO ASYMMETRIC INFORMATION HOLDERS. Operator ratified first-hand 2026-09-19 (directive D1). Basis: docs/audits/2026-09-18-desk-peer-catch-study.md, 103 events over 9 sessions, cross catches 8:1 peer-to-desk, 21:4 artifact over prose; counts are FLOORS, no scorer positive control. Unblocks lc-158.
decision: should the lc-161 absorption pass run over the same sample as the catch study or a fresh one? → SAME 9-session sample as the catch study, not a fresh one. Operator ratified first-hand 2026-09-19 (directive D2). Basis: the extractor exists and is positive-controlled, the sample is already characterized, and absorption needs no control arm since a stall is observable. Unblocks lc-161.
decision: lc-157 mechanism #4, per-write record lint: build it now or hold it? → HELD. Operator decision 2026-09-19 (directive D3). RE-OPEN EVENT: when lc-156 checker has a fire record. Widening it to fire per-write rather than only at close is unjustified while nothing records that the close-time form fires at all. Recorded here so the hold survives lc-157 closure.
decision: lc-157 mechanism #5, class-recurrence counter over the corrections carrier: build it now or hold it? → HELD as a HYPOTHESIS, mechanism bar UNMET: same-class is judgment-shaped, so a mechanism would over- and under-fire and train the override reflex. Operator decision 2026-09-19 (directive D3). RE-OPEN EVENT: only on a computable class marker. Recorded here so the hold survives lc-157 closure.
decision: lc-157 mechanism #3, idle-is-answerable: build it now or hold it? → HELD. Operator decision 2026-09-19 (directive D3). RE-OPEN EVENT, an event not a time-word: when finds carry a defect-class tag, since the query has a defect-class find closed without its carrier swept is not computable without one. Recorded here so the hold survives lc-157 closure.
dropped: lc-208 — MERGED INTO lc-150: same refusal row migration_ledger_nonzero, identical write-set, opposite directions of one predicate. lc-150 now carries both as separately-proven red-first arms, with this body evidence and its RELAYED marks carried across verbatim.
decision: regrade: this was READY under the old carrier, and READY is judged rather than inherited → READY, judged by the driving desk cachyos-setup-b3 under the operator standing delegation of 2026-09-19. Rider discharged at the artifact: lc-78 read at 40b610f, its shape call has NOT landed, so lc-8 takes its second branch and its criterion carries the provisional shape naming lc-78.
decision: head-rule: declare a third READY grade, a lead goal, or neither, given 105 schedulable items and a head that is source order? → NEITHER. The third grade fires on outgrowing what the repo will ever schedule, and the drain record contradicts it: 107 closed, ratio 2.10 CLEAN. A lead goal cannot order a set where 92 of 115 share one goal. Grounds and re-opens: docs/head-rule-decision-2026-09-19.md
decision: lc-224 reader-WHEN: a sub-field of the existing reader stage, or an eighth kind stage? → SUB-FIELD, per reader ENTRY. ARITY decides it, not cost: 13 of 26 kinds are MIXED (a session reader beside a verb/hook reader), so a per-KIND eighth stage could name only one of two read moments. Owes its own numbered bump; the dotfiles apply is a boundary halt. Basis: lc-224 evidence slot.
decision: the eight declared repos left at schema 2 under floor 3: migrate them, or declare them out of governance? → MIGRATE ALL EIGHT. TEN repos carry a declaration, 8 sit at schema 2, all degraded (26 kinds lack the required trigger stage). None has grounds to exit governance. lc-218's every-declared-repo clause is false at the artifact: recorded as a correction, NOT reopened, residue to the migration item.
decision: lc-239 staging: pilot-then-what for the remaining seven repos? → Operator first-hand, round desk: TWO BEATS. 1: CachyOS authoring pass at round close; continue-or-redesign gate read off the pass's own findings, no soak. 2: on CONTINUE, one parallel wave - 6 repo-disjoint lanes + dispatch-guards/skill-craft diagnose-first. Body: lc-239 requirement slot.
decision: begehung rounds 3-4 over the built mechanism set: verified and booked? → Booked at the round desk 2026-09-19. Lane commits baa5ad6, eed4ade, 12037b0 verified: docs-only, assigned paths, TSVs NF=6, findings re-tested at true HEAD. 12 findings ready-to-land in the r3/r4 TSVs; exits are the design round's to assign. Report: 4 parts, complete.
decision: what is the probe sampling plan: which historical commits are sampled, how many, and chosen how? → Per calendar day changing len(refusals.ROWS): that day's LAST such commit; thinned to 10 keeping first/last; HEAD always. One detached worktree per sample, removed after. Join on row ident; renames = COULD-NOT-TRACK, never regressed. Riders 1-2 bind. Body: docs/2026-09-19-round-decisions.md
decision: arc: new registered kind, or the existing lane mechanism widened? → NEW KIND. Lanes are stateless router rows; arcs are stateful carriers; widening lanes rebuilds the item carrier inside the router. Reuse: exits via evaluate_trigger, deadline observers ARE lanes. Multi-arc ordering inside lc-231 design. Body: docs/2026-09-19-round-decisions.md
decision: does the schema get a general third-answer mechanism, and what shape? → YES, scoped: the REGISTERED-CLOSED-VOCABULARY contract. Each registered vocabulary carries a typed out-of-vocabulary arm, distinct rendering; recorded OOV reasons are the widening signal. Dissolves 8 of 17 members; rest route bespoke; (m) named non-goal. Red-first f1+f4. Body: round-decisions doc
decision: where does lc-236's consolidation token live? → The waves verb's OWN OUTPUT, quoted by the route line: a prose convention unfed by a mechanism under-fires. lc-236 blocked-by lc-173 (a collapsed join makes any token wrong); (f)'s could-not-discriminate arm folds into lc-173's design. Body: docs/2026-09-19-round-decisions.md
decision: which missing edges from the round map build this arc? → Build: D-3 contract, f2 wiring (deploy gated on lc-234 result), E10 shelf-life slot, D-7 bucket, f5 widening plus sibling sweep, D-9 default. Fold: E12/E13 into arc-kind design. Decline: E3 (duplicate home lc-97), E4 (mechanism bar). Park: E11 (re-open named). Body: round-decisions doc
decision: the map as declaration data: this arc or booked? → BOOKED, blocked-by the arc kind's build. Edges reference kinds and seams D-2/D-3 are about to move; a data model cut before them is rework by construction. Design input: docs/2026-09-19-round-map.md plus frame point 4.
decision: does blocker_slot_census gain a third bucket, against lc-175's MUST-NOT-MOVE? → YES: PREDATES-THE-MECHANISM, population computed against lc-175's build epoch as a recorded constant; the count line splits; zero new findings, so MUST-NOT-MOVE holds exactly. Basis: Begehung f4 executed evidence plus the census docstring's own three-answer insistence.
decision: what expresses a blocker on an event this repo cannot test? → Mint the real member: type external <event>, evaluated by nothing, cleared by hand or desk with the event named. Six recorded specimens clear D-3's own widening bar (recorded instances, never guessed members). Specimens re-typed at the contract's build.
decision: what supplies LIFECYCLE_COMMIT_TRAILER by default: a session-env export in dotfiles, or verb-side derivation from harness-supplied env → Neither whole: the plugin supplies its own default via the desk-state kind (hook writes at session start, verbs read; env var overrides; unmarked-with-warning stays the honest fallback). The plugin owning both ends is the pit-of-success form. lc-52 unparks with this direction.
decision: lc-237 disposition after its premise died? → Evidence amended to HEAD facts (4 call sites, one in declaration.py via read_moments). The retire-the-mode repair is dead; surviving direction: never-run vs runs-quiet become distinct states, a D-3 contract instance. Re-point blocked-by to the D-3 item at its booking.
decision: D-9 re-ruled: what supplies the commit trailer default, after the attack round killed the plugin-owns-both-ends premise? → The SESSION side: a dotfiles session-env export (the original option A), booked cross-repo; lifecycle keeps its warning fallback. Premise death measured: no plugin hook surface, desk-state carries neither trailer half, candidate-uniqueness cannot identify the CALLER. Body: wave-designs v2.
decision: D-7 mechanism revised: how is the predates-the-mechanism census bucket computed, after V1/V2 killed the date-epoch form? → FORWARD-ONLY door stamp: the blocker-admission door writes a dated none-yet mark from now on; the bucket = items carrying neither an exercise record nor the stamp. Opportunity = passage through the stamping door. Ruling unchanged, mechanism replaced. Body: vocabulary-contract v2.
decision: E10 form correction: slot marker or evidence-mark member (attack W-7, the unrecorded supersession)? → The evidence-MARK member (PERISHABLE with re-derive command) STANDS, recorded as superseding D-5's slot-marker wording: marks are what the admission door already checks, so presence enforces free; the narrowing is accepted and stated. W-7's finding was the silence, repaired by this line.
decision: is an ARC a new registered kind, or the existing lane mechanism widened to carry these stages? → NEW KIND - D-2 unchanged; restates the D-2 line with the asker's own question text so decision_for resolves the edge. Body: docs/2026-09-19-round-decisions.md
decision: P1 roster row (V6/AV1): admissible under law 22? → NO - law 22: its fire arm needs a registry no repo input can produce. Invariant stays unit-layer. Replacement: a malformed-arm row - fire on an undated cannot-express grade, control on the well-formed one. Ruled at cachyos-setup-43. Body: docs/2026-09-19-vocabulary-contract-design.md
decision: lc-242's write-set names plugin/hooks/pre-commit (astra-a6): does the hook half ship with the reach act? → NO - the hook half moves WHOLE to lc-231 with the arc-shape checker it routes to, and the staged-arc-shape red-first moves with it. lc-242 is the SCHEMA reach act and is complete without it. Ruled at cachyos-setup-43. Body: docs/2026-09-19-arc-kind-design.md
decision: the arc INDEX sits inside the arcs kind's own home glob, so four readers must skip it by name: which way out? → THIRD KIND at arcs/INDEX, extensionless: invariant 1 - a file inside another kind's home resolves to the wrong one. Exclusions removed from three arc readers; generic walker untouched. Deviates from the locked two-kind design. Ruled at cachyos-setup-43. Body: docs/2026-09-19-arc-kind-design.md
decision: has the design round closed, fixing the design of record the sweep grades against? → CLOSED 2026-09-19 - round complete: 10 decisions, 4 locked designs, 2 attack rounds, 7-item build wave DONE and pushed (head d1374ed). Desk cachyos-setup-43. Body: docs/2026-09-19-round-decisions.md. The design of record this sweep grades against is now fixed.
decision: has the design round closed, fixing the trigger vocabulary these 26 kinds are authored against? → CLOSED 2026-09-19 - round complete: 10 decisions, 4 locked designs, 2 attack rounds, 7-item build wave DONE and pushed (head d1374ed). Desk cachyos-setup-43. Body: docs/2026-09-19-round-decisions.md. The trigger vocabulary is fixed; D-3's cannot-express arm covers the kind no form fits.
decision: has the design round closed, settling whether the index is a new kind, a widened digest, or a declaration field? → CLOSED 2026-09-19 - round complete: 10 decisions, 4 locked designs, 2 attack rounds, 7-item build wave DONE and pushed (head d1374ed). Desk cachyos-setup-43. Body: docs/2026-09-19-round-decisions.md. SHAPE still open - this answers the round, not the new-kind/digest/field question.
decision: when does the next design-arc decision round run, relative to the two designed probes (erosion, drift-trigger baseline) → operator GO 2026-09-20, first-hand: probes first, round after, consuming their results; added agenda: the WHEN/reader-trigger stage (O6) and lc-250. Lanes: docs/directives/2026-09-20-drift-baseline-sweep-brief.md and this date's dispatch record
decision: run the drift probe treatment arm? → YES (operator 2026-09-20, answering the numbered round). 5 governed-repo sessions or 4 weeks; demand block + grading: docs/directives/2026-09-20-drift-treatment-arm-directive.md, log docs/audits/drift-treatment-log.tsv. Slot admission gated on its outcome.
decision: open the O6 WHEN/reader-trigger design arc now or after the treatment arm? → NOW (operator 2026-09-20): erosion probe HEALTH cleared the instrument-accumulation objection; goal-question slot admission stays gated on the treatment arm. Arc delegated to peer desk lifecycle-ef; kickoff docs/directives/2026-09-20-o6-when-stage-arc-kickoff.md.
decision: O6 surfacing round D1-D4: default moment, carrier, read verb, written record? → ALL FOUR as recommended (operator 2026-09-20): derived moments (verb=its run; session=home written), surfacing in the acting verb output, a recorded read verb, nothing new written. Binding copy: docs/directives/2026-09-20-o6-surfacing-design.md. lc-252 precedes counters.
decision: lc-260: the 2026-09-18 audit arms that never returned - finish or drop? → DROPPED: self-initiated L2 part 3 and L4 (study consumed as-is by answerable-not-felt GATE 1; no arm moves it) and robustness Lane 2 run (output lost); Lane 2 QUESTION re-booked as lc-268. Basis and per-arm reasons in lc-260 done body. Operator GO 2026-09-24.
decision: correction: the 2026-09-24 decision line headed lc-260 (6fff837) - which item does it dispose? → lc-261 (the four unreturned audit arms). lc-260 is the desk/peer control-arm gap and is untouched. The mislabel came from a desk status summary; audit citations fixed at 2f18c8e, a mistaken lc-260 close was reverted uncommitted.
decision: finish the outstanding arms or record them dropped → moot (closed by lc-261)
rejected: lc-267 — extend the unaccounted-surplus wording to arcs.py second conservation branch (closed counter vs closed files) — declined, ground: no incident. Different invariant with no duplicate population to subtract, and no arcs/ directory exists in any repo here, so the branch has never fired. Raised by the lc-267 lane as gap (c)3.
decision: spend an opus review lane on the Lane 2 lens → YES - operator GO 2026-09-24 (go all on decisions), first-hand in session 09020605; dispatched the same day, result lands in the answerable arc.
decision: fundamentally re-evaluate lifecycle, or keep draining the backlog as before? → FREEZE-AND-REFOCUS (operator YES 2026-09-24, session 09020605): no new mechanism except fixing found defects; reach first (lc-273); one design round on demand-at-moment + seam trigger (lc-276, lc-277); outcome measure lc-161.
decision: is a command-group trigger ever legal, or always a finding → always a finding (operator, first-hand in session lifecycle-d9 kickoff 2026-09-24: "lc-279: a command-group trigger is NOT legal, always a finding"); the message names the name as a GROUP and lists its actions (lc-279 done-criterion)
decision: refocus round R4: build resume read-back now, or park it → PARK until the drift treatment arm reports (desk decision, d9, derivable: a read-back is the goal question at the resume seam and the arm decides whether an environment-fired restatement does anything; docs/directives/2026-09-24-refocus-design-round.md R4)
decision: refocus round R5: when does /standort fire → manual; each run writes a ledger decision line whose question starts "standort: <scope> position check", and a trigger is decided after 4 runs from how many changed a verdict or booked an item (desk decision, d9: the arc-advance demand was unbuildable, ledger lines carry no date slot; R5)
decision: refocus round R6: does lc-282 build freshness fingerprints → no new mechanism: directives are covered by the existing judgment-register row once retire pass 2 runs, audits stay exempt as history, prose status claims stay judgment; lc-282 is re-pointed to making pass 2 run (desk decision, d9; R6)
decision: who judges the refocus round open questions and future ones from desk lifecycle-d9 → session lifecycle-64 is the judge (operator, first-hand in lifecycle-d9 2026-09-24: "pos all open quetsions and fuure ones to @lifecycle-64 it will be teh judge"); binding once the operator states it in lifecycle-64 itself; irreversible and outward acts stay the operator's
decision: refocus round R1 and R2: proceed now under the freeze as defect repairs → YES (judge lifecycle-64 under the operator delegation stated first-hand in its session 2026-09-24): R1 keys on the declared-reader predicate with the arc-open positive control kept, tier-2 and lc-276 falsifier kept; R2 absent env writes session=absent; R2 lands with or before R1
decision: refocus round R3: move the drift treatment arm trigger to the verbs → YES after the lc-161 stage-2 baseline is recorded and R2 is live; the LEDGER:130 arm, window and grading stand (judge lifecycle-64 (operator delegation); conditions in docs/directives/2026-09-24-refocus-design-round.md section 7)
decision: refocus round R7: freeze exit for the ledger add near-match gate → NARROW exit for R7 only, once the stage-2 baseline is recorded and b4 wave is 7 of 7 desk-verified; the general freeze stays (judge lifecycle-64 (operator delegation); conditions in docs/directives/2026-09-24-refocus-design-round.md section 7)
decision: refocus round: admission bar for new mechanisms → YES: no new mechanism without a pre-registered probe (falsifier, window, hard negatives where drift-shaped); defect repairs exempt; a no-probe-possible claim is its own question (judge lifecycle-64 (operator delegation); conditions in docs/directives/2026-09-24-refocus-design-round.md section 7)
decision: has the refocus design round (lc-276, lc-277) settled what lifecycle enforces at a moment, so rules can be classed as already-enforced or mechanizable → YES: lifecycle enforces at ACTS by refusal (measured); notice-borne enforcement is untested and is no class. Class (a) a refusal enforces the rule today, (b) an act lifecycle owns could carry a refusal, (c) otherwise (refocus round R9)
decision: is the lc-161 BEFORE baseline recorded for the refocus round → YES at 3de8ef7: docs/audits/2026-09-24-lc161-baseline.md, 5.75 operator messages per 100 turns over 394 sessions, 58.6% refocus targets (3.37 per 100); the gate for R3 and R7 (judge rulings 2 and 3) is met on this half
decision: when does desk lifecycle-d9 report to the judge lifecycle-64 on the answerable arc → every dispatched build or wave reports to lifecycle-64 at completion at the latest; blockers, decisions and milestones earlier; batched otherwise (operator at lifecycle-64, relayed there first-hand 2026-09-24)
decision: is the lifecycle-64 judge role and the reports-to-lifecycle-64 cadence still live after the 2026-09-24 close → SUSPENDED at the close (operator, via lifecycle-64): completion reports land as ledger lines for the operator; the judge role exists again only when the operator re-delegates it in a live session
decision: what does the NEXT lifecycle session open with, before any other work → lc-291 then lc-292, BEFORE the lc-161 after-measurement - both defect/hygiene repairs inside the freeze (operator direction 2026-09-24, first-hand at lifecycle-64); the bodies are on the items. lc-289 and lc-290 stand behind them.
decision: is the lifecycle-64 judge role live again for the d8 execution queue (supersedes the 2026-09-24 SUSPENDED line) → YES - operator re-delegated first-hand in session lifecycle-d8 2026-09-25: lifecycle-64 drives the queue lc-291, lc-292, lc-289 ship set, grades reports, rules escalations; freeze and admission bar stand. Kickoff: docs/directives/2026-09-25-d8-execution-queue-kickoff.md
dropped: lc-197 — lc-292 pass (c): overtaken by lc-251 at 6213abf, which folded capture_dominated verdict instead of mutating the zero guard; capture_dominated PROVEN in prove-rows at ddb5938 (d8, 2026-09-25); judge lifecycle-64 approved
dropped: lc-100 — lc-292 pass (c): overtaken by lc-163 at f4db0ec - prove-rows mutates a COPY, the checkout is never written (tools/prove-rows.py:1461-1462 at f02cd76); d8 2026-09-25
dropped: lc-113 — lc-292 pass (c): overtaken by lc-130 at b23ad25 - mint-time predicate lint refuses an evidence blocker whose predicate cannot work (verbs.py _predicate_lint, FINDING blocker_predicate_broken); d8 2026-09-25
dropped: lc-121 — lc-292 pass (c): overtaken by lc-177 at a473b5f - the archive region IDS are read into archive_idents and feed the allocator and duplicate lane (items.py:850-857, 1588); d8 2026-09-25
dropped: lc-151 — lc-292 pass (c): overtaken by lc-170 at 1dbdfe9 - an unresolvable home answers COULD NOT VERIFY, never an empty count (retire.py:244-250); d8 2026-09-25
decision: operator: grant a freeze exception for the third READY grade and its demote and return triggers → YES - narrow exception: the grade, READY reserved for the scheduled head, computable demote (outgrowing the schedule) and return (head draining faster than it fills) triggers (operator, first-hand at lifecycle-64 2026-09-25, per recommendation; binding in d8 per the final delegation)
decision: queue extension and standing rule for the answerable arc → YES - lc-281 is item 4, lc-294 item 5; decisions in this arc go per lifecycle-64 recommendations; carve-out floor unchanged (operator, first-hand at lifecycle-64 2026-09-25)
decision: does the operator final delegation bind in session lifecycle-d8 → YES - operator, first-hand in lifecycle-d8 2026-09-25: lifecycle-64 drives the answerable-arc queue AND its extensions; its ledgered directives incl. queue items and freeze exceptions bind; carve-out floor stays the operator. Supersedes a68c71b scope
decision: does the 2026-09-25 third-grade freeze exception reverse LEDGER:104 (2026-09-19, NEITHER) → YES - 104 rested on item ratio 2.10 CLEAN; lc-291 (809e206) showed that verdict false (net +68 over 7 days) and the lc-292 pass left 85 READY over a head of about 3. Recorded separately because ledger add --absence persists nowhere (d8, 2026-09-25)
decision: when does the unblocked answerable decision round convene? → at the operator's NEXT lifecycle pickup, not tonight (operator first-hand 2026-09-29, deferring while tired: 'not right now but next time'). The round desk grounds per the directive's Addendum 9 handoff and meets tonight's evidence in Addendum 11
decision: Where does the substitution prior-art research land? → docs/audits/2026-10-04-substitution-prior-art-research.md +4 notes (operator GO; purpose.md SUBSTITUTION cc93b49). Rules-inert and independent-checks legs measured; seam-demand, read-backs, reset-vs-compaction unmeasured anywhere, so lifecycle is the candidate first measurement.
decision: refocus round 2 D6: does anything from round 2 ship before the lc-161 AFTER arm for the 2026-09-24 ship set → NO. AFTER-1 runs first: the handoff order assumed no prior ship set, R1-R3 exist, and the freeze keys on the after-measurement. Amended by judge tmp-ad 2026-10-04 under the operator delegation; COULD NOT VERIFY discharges the gate question without releasing anything
decision: which demand at which moment converts a surfaced due read into an act, or is surfacing withdrawn → The VERB retrieves the matching record entries and refuses until disposed in writing; a notice does not convert. Notice leg COULD NOT VERIFY BY STARVATION: 1246 runs, 1 surfacing, 0 kind reads (09-25..10-04). Round 2 D1+D2, judge tmp-ad; docs/directives/2026-10-04-refocus-design-round-2.md
decision: join disposition of LEDGER:166 beside LEDGER:132 → new: LEDGER:132 decided the SURFACING half (D1-D4, 2026-09-20) and deferred the demand leg (D4 b); this line answers that deferred leg on the post-ship measurement
dropped: lc-256 — Round 2 D2 (judge tmp-ad, its own booking): the surfacing channel is starved after R1 - 1 informative surfacing in 1246 verb runs, 2026-09-25..10-04 (tools/fire-window-tally.py) - so a named window over it measures nothing. The malformed-line finding is re-booked alone.
decision: does the lc-161 AFTER-1 measurement for the 2026-09-24 ship set show the drop the freeze release asks for → NO. AFTER-1 (2026-09-25..10-04): 11.64 operator messages per 100 turns against 5.75 (session-bootstrap 95% intervals 7.40-16.60 vs 4.26-7.36); no drop, so nothing is released. Five sessions carry 311 of 514 messages; class shares not comparable. docs/audits/2026-10-04-lc161-after1.md
decision: join disposition of LEDGER:169 beside LEDGER:165 → new: LEDGER:165 ordered the measurement; this line records its result. It is deliberately NOT worded as the freeze-release blocker question, which only the operator answers
decision: refocus round 2 D3: build the decision-blocker ledger join at the door (item add, park, amend) → DECLINED, with D4, no comparator repair spent (judge tmp-ad): replay 9 TRUE vs 25 FALSE of 179 exercisable; token overlap is the wrong retrieval for blocker-to-ledger. Bought: seam rate 3.4% (1.7% strong) and 3 specimens with commit refs. docs/audits/2026-10-04-d3-decision-blocker-replay.md
decision: join disposition of LEDGER:171 beside LEDGER:63, LEDGER:65, LEDGER:140 → new: the matched lines share only the verb names park, amend and build; none decides a ledger join for decision blockers. Round 2 D3 was proposed and probed today for the first time
decision: which form do the later arms of lc-161 take, given that AFTER-1 showed an all-sessions before/after cannot grade a mechanism of this size → PER-ARC COMPARISON: like work against like, mechanism on and off; not all-sessions before/after, not a longer machine-wide window. Operator decision 2026-10-04, first-hand at the driving desk tmp-ad, relayed here under the delegation on this desk record. Basis: docs/audits/2026-10-04-lc161-after1.md
decision: join disposition of LEDGER:173 beside LEDGER:104, LEDGER:169 → new: LEDGER:169 records the AFTER-1 result; this line records the decision that result prompted. LEDGER:104 is unrelated (the third READY grade)
decision: what is the per-arc form of lc-161: the arc, the assignment, the delivery proof and the criterion → Crossover inside each declared arc: verb-assigned ON/OFF from the session id, OFF logs what it withheld, delivery proven before effect, defied refusals counted apart; verdict over 6+ arcs, else COULD NOT VERIFY. Graded by judge tmp-ad. docs/directives/2026-10-04-lc161-per-arc-design.md rev 2
decision: join disposition of LEDGER:175 beside LEDGER:173 → new: the earlier line of this date records the operator choosing the per-arc form; this line records the graded design that realizes it
decision: what releases a frozen or future mechanism now that the per-arc form leaves no single lc-161 after-measurement verdict → PER MECHANISM: each releases on its own pre-registered probe pass plus the operator narrow exit at ship time, arm switch in the ship set. No blanket release. Ruled by judge tmp-ad under a session-scoped operator delegation stated first-hand at that desk 2026-10-04; per-arc design s7 Q3
decision: join disposition of LEDGER:177 beside LEDGER:173, LEDGER:175 → new: LEDGER:173 and LEDGER:175 fix the form of the measurement; neither says what releases the parked mechanisms, which the design left open as section 7 question 3
decision: how seam content reaches a session whose callers filter verb output: a channel the caller cannot discard, a demand in place of the print, or the print withdrawn → SHIPPED 50ffc11: goal line last on stderr, stdout flushed first, arm switch in the ship set. Probe PASS: 22/22 seam calls, 60/75 write-verb calls, control 3/22. Narrow exit pre-granted by the operator first-hand at judge desk tmp-ad 2026-10-04 (its session record); graded there, round 2 D5 lifted
decision: join disposition of LEDGER:179 beside LEDGER:71, LEDGER:75, LEDGER:80, LEDGER:166 → new: LEDGER:166 decides what converts a due read; none of the four decides the delivery channel of the goal line, which LEDGER:145 left open and lc-306 asked
decision: integrate the lc-307 lane commits bda8f6b0b4b2, 458f3e2 and 035765aed9a8 (dispatched from wan2gp-6d) into main → YES - fast-forward from bce7dbc, verified in main 2026-10-05 (unittest 1157 OK, --test 138 of 138, prove-rows held, leak scan clean). Read as a defect repair inside the 2026-09-24 freeze; desk reading, surfaced to the operator, unanswered. lc-307 verbs logged to scratch, not the live fire log
decision: join disposition of LEDGER:181 beside LEDGER:57 → new: LEDGER:57 cleared the wave-2 R1 lane of 2026-08; this is a different lane, lc-307, built 2026-10-05, with its own commits
decision: does lc-307 need an operator freeze exit → NO - LEDGER:147 exempts defect repairs from the admission bar and LEDGER:177 keys release per mechanism with a pre-registered probe; lc-307 repairs a silent misread in carrier tooling, beside lc-303 and lc-304. Derived at the wan2gp desk; the operator word overrides
decision: join disposition of LEDGER:183 beside LEDGER:146, LEDGER:159 → new: LEDGER:181 recorded the integration with its freeze reading left unanswered; this line answers that reading from the record
decision: where does a migrated entry body travel when it is a multi-paragraph body that one slot line cannot hold without flattening → INTO ITS OWN RECORD FILE, verbatim, the item pointing at it; an entry that fits one line still travels whole into the slot (LEDGER:70 stands for those). Refines LEDGER:70, keeps its no-loss reason. Derived at the wan2gp desk 2026-10-05, the operator unable to judge; their word overrides
decision: join disposition of LEDGER:185 beside LEDGER:70, LEDGER:86 → new: LEDGER:70 chose between the whole body in the slot and a TRUNCATED mark, for bodies that fit a slot; it never asked what happens to a body with paragraphs, tables and code that a single line destroys. LEDGER:86 concerns lc-55 answered-body records, a different subject
decision: integrate the lc-308 and lc-311 lane commits 728bbcd and df1380c (dispatched from wan2gp-e3) into main, inside the 2026-09-24 freeze → YES - defect repairs in the migrator, exempt under LEDGER:147. Verified in main 2026-10-05 (unittest 1177 OK, --test 138 of 138, prove-rows held, leak scan clean), pushed as fc7e3d9; evidence in both closed-reason lines. Desk reading at wan2gp-e3, the operator word overrides
decision: join disposition of LEDGER:187 beside LEDGER:169, LEDGER:181 → new: LEDGER:181 integrated the lc-307 lane; this is a later lane with its own two commits and items. LEDGER:169 records a measurement, a different subject
decision: does lc-36 still gate the wan2gp migration now that every migrated citation is blob-pinned → NO - the body is recoverable from the pinned blob, so lc-36 loss premise (2026-08-27) predates lc-86. wan2gp migrated 2026-10-05 at its 599f6c7 and cut the 78 bodies into docs/items/ with a repo-side script. lc-36 stays STANDBY: a record home in the migrator is a new mechanism under the freeze
decision: lc-36 after the wan2gp re-grade trial: does lifecycle build a per-item record file for a migrated body → NO (operator, first-hand at wan2gp-e3 2026-10-05, on the desk recommendation): the slot declares itself TRUNCATED with its source range, no per-item record home. 4 of 4 trial lanes took such a file apart into existing kinds. Supersedes LEDGER:185; narrows LEDGER:70 to what fits a slot
decision: join disposition of LEDGER:190 beside LEDGER:86, LEDGER:99, LEDGER:185, LEDGER:189 → new: LEDGER:70 and LEDGER:185 were decided before any consumer repo had tried a per-item file; this is the decision after the trial measured it
decision: does lifecycle get a deadline observer for a parked item whose own text sets a time window → NOT NOW (operator, first-hand at wan2gp-e3 2026-10-05, on the desk recommendation): one instance, wan2gp w2-47, 28 days past its own one-week rule, and a re-grade caught it at pickup. A new mechanism under LEDGER:147, so it would need a probe first; reopen on a second instance
decision: gap sweep T7: are the migrator lane commits 4dd0d22 and 898a97c accepted into main? → ACCEPTED 2026-10-05, lifecycle desk: booked from the lane closing report, verified at the artifact (both false-clean carriers exit 3 and write nothing; suite 1226 OK, --test 139 rows, prove-rows held). Body: docs/audits/2026-10-05-gap-sweep-trials.md, wave 1 results.
decision: join disposition of LEDGER:193 beside LEDGER:181, LEDGER:187 → new: a booking of two lane commits made today; no earlier line names 4dd0d22 or 898a97c, the near-matches share only the words migrator and commits
decision: is the lane commit 3a4647c (a blocker cleared by amendment on a PARKED item commits; the head names the promotion owed) accepted into main? → ACCEPTED 2026-10-05, lifecycle desk, under the operator delegation to fix defects at once. Verified by the desk at the checkout and end to end under the commit hook. Body: docs/audits/2026-10-05-gap-sweep-followup-trials.md, Leftovers.
decision: join disposition of LEDGER:195 beside LEDGER:71, LEDGER:181, LEDGER:187, LEDGER:193 → new: LEDGER:181, :187 and :193 each book other lane commits (lc-307, lc-308/lc-311, the migrator pair); none names 3a4647c or the cleared-blocker defect, read at those lines
decision: is the lane commit fe25c51 (arc advance retires the deadline lanes of a stage whose name has several words) accepted into main? → ACCEPTED 2026-10-05, lifecycle desk, a defect repair under the operator delegation. Reproduced before and re-run after by the desk with the real verbs; suite 1243 run, 0 failed, 1 skipped; --test CLEAN. Body: docs/audits/2026-10-05-gap-sweep-followup-trials.md, Leftovers.
decision: join disposition of LEDGER:197 beside LEDGER:68, LEDGER:193, LEDGER:195 → new: LEDGER:181, :187, :193 and :195 book other lane commits; none names fe25c51 or the stage-word defect, read at those lines
decision: is the 2026-09-24 freeze released for the close statement and the deletion-side carrier check? → YES for those two only (operator, 2026-10-05, first-hand in session lifecycle-b5: "yes" to that question). Kept on everything else trialled. Numbers: docs/audits/2026-10-05-gap-sweep-followup-trials.md, last section.
decision: join disposition of LEDGER:199 beside LEDGER:151, LEDGER:169, LEDGER:187 → new: no earlier line decides a release for these two mechanisms; LEDGER:169 refused a release on a different measurement
decision: are the close statement and the deletion-side check accepted into main as built by the lane (9c4c5c5, 3063fd1, 36126b5)? → YES (desk lifecycle-03, 2026-10-05, on LEDGER:199). Desk re-ran suite, --test, prove-rows, the history replay (18 of 1389, 0 tool-written) and both under the real commit hook: commit b781cba. Beyond the brief: a conditional slot rewritten in place is exempt (36126b5).
decision: join disposition of LEDGER:201 beside LEDGER:193, LEDGER:195, LEDGER:197, LEDGER:199 → new: LEDGER:199 decides the release; no line accepts the built commits or names their shas
decision: standort 2026-10-06 (laptop, session lifecycle-69): where does lifecycle stand and does the approach still hold → TWEAK; kill condition 1 is the leg to re-evaluate (LEDGER:169 no drop, per-arc form ungraded). Suite, --test and leak bites re-run green here. Booked lc-314, lc-315. Phases 2 and 4 COULD NOT VERIFY on this machine: transcripts and state carriers sit on the building machine
decision: which of the three repair directions this repo takes: pathspec-scoped commit, refuse-on-dirty, or document the contract → REFUSE-ON-DIRTY (desk 2026-10-07, operator direction to drain on desk recommendations). A pathspec is file-granular and cannot split a hand hunk from the verb line in one file; a documented contract leaves the hazard. The hand edit is committed first, under its own message. lc-138
dropped: lc-233 — Overtaken: blocker_unstorable (8a5d664, lc-49) already refuses the separator at item add, park and amend, each exit 2, control exit 0; measured by wave C lane C3 at 63712a8, 2026-10-07. The standing population is unmeasured and not in this criterion.
dropped: lc-122 — Overtaken, 2026-10-07: half (a) not reproduced by wave C lane C6 at 63712a8 (blocker-moot after a wrapped value is credited); half (b) repaired today by lc-50 at 96b0a4c (closed-ref stores the full sha).
decision: what did the 2026-10-07 drain desk land under the freeze, and on whose authority → Operator, first-hand at this desk: drain on the desk own recommendations. Four waves of defect repairs: 55 DONE, 2 DROPPED, 13 booked; nothing frozen built. Two lane repairs reverted on cross-repo measurement (lc-194, first lc-62). Briefs: docs/directives/2026-10-07-drain-wave-a..d.md
decision: is the 2026-09-24 freeze (LEDGER:138) lifted in general, not per mechanism → YES - operator, first-hand at the drain desk 2026-10-07: "yes lift it", answering that lifting opens the standby stock. Supersedes the general freeze of LEDGER:138 and the no-blanket-release of LEDGER:177. Each item keeps its own done-criterion; laws and the carve-out floor are untouched.
decision: does law 2 reach the could-not-verify answer (lc-216) → YES, scoped by EXIT: a site that RETURNS could-not-verify is a refusal and registry-bearing; a printed could-not-verify line beside another verdict is not. The coverage check states its channels and COUNTS unadmitted exit-3 sites; no row is added to settle it. Desk ruling 2026-10-07.
decision: how the kill test is run: which moment, which work, and who grades the loss → RETROSPECTIVE FIRST: sessions the environment ended mid-work (usage limit, crash, no close) and their successors, from the transcripts; the environment picks the moment. A sonnet lane grades loss from both transcripts. A staged kill only if under five specimens exist. Desk ruling 2026-10-07.
decision: whether to spend sessions running comparable work WITHOUT the desk/peer split to create a control arm → DECLINED - operator, first-hand at the drain desk 2026-10-07, per the desk recommendation: the arm costs operator attention, which is what the split exists to save, and the catch study already shows the split pays through independent artifact reads (about 21 of 25 cross catches).
dropped: lc-117 — Overtaken: the prover has mutated a copy since lc-163; wave E lane E5 polled a scratch clone through a single-ident run, 0 dirty states of 183 with a positive control showing 1.
decision: standort quick 2026-10-08 (building machine, session lifecycle-b7): where does lifecycle stand after the drain and the freeze lift, and does the approach still hold → TWEAK, unchanged from LEDGER:203: kill condition 1 still has no measurement (lc-161 READY, no grading run). Five of ten governed repos remain on schema 2 and red on kind check (lc-239, lc-315). Phases 1, 3, 7 only; nothing new booked
decision: join disposition of LEDGER:213 beside LEDGER:203 → new: a dated position check; LEDGER:203 answered the same question for 2026-10-06, before the drain and the general freeze lift of LEDGER:208
decision: does the 2026-10-08 drain wave run before the premise is tested → NO - operator doubt first-hand 2026-10-08 (is the goal reachable at all; repos differ in standing docs). Desk decision: repairs held; first a fresh-repo kill trial in three arms (bare, lifecycle init, plus corpus) and a source-attributed classification of operator messages
decision: join disposition of LEDGER:215 beside LEDGER:83, LEDGER:84, LEDGER:92, LEDGER:213 → new: no earlier line orders repairs against a premise test; LEDGER:207 and :213 record drains and a position check
decision: is the heavy layer of lifecycle frozen after the 2026-10-08 premise discussion → YES, frozen in place (operator, 2026-10-08, premise discussion at lifecycle-99): roster, prover, schemas, migrations, trials, the answerable arc. Memory core stays live. Repair wave and drain dropped as superseded. Record: investigation record lifecycle--premise-doubt-2026-10-08.md
decision: join disposition of LEDGER:217 beside LEDGER:215 → new: the 2026-10-08 premise discussion is new; no earlier line freezes the heavy layer by kind (LEDGER:138 froze new mechanisms, lifted by LEDGER:208)
decision: what re-opens the 2026-10-08 freeze, and which arc is outside it → New model generation or felt breakage; computable proxies: kind-check red count rising, a hook false-fire logged, conservation breaking. Not frozen: drift-trigger closes by graduation into the asker repo. Record: investigation record lifecycle--premise-doubt-2026-10-08.md
decision: what happens to the five schema-2 repos under the 2026-10-08 freeze → schema-2 repos: migrate per lc-239 brief (own sessions; skill-craft LEDGER head repair first), then frozen. Nothing migrates from the lifecycle desk. Record: investigation record lifecycle--premise-doubt-2026-10-08.md
decision: what did the 2026-10-08 premise discussion find the gap to be, and on what evidence → IGNITION, not judgment. Strong basis: the-loop O6, adherence split 5 of 6, close-slot trial (decisions 2/2 vs 0/2), 2026-09-29 specimen. Weak: message classification single-rater same-author n=3; research sweep same-author, 3 IDs unreplicated. Record: lifecycle--premise-doubt-2026-10-08.md
decision: join disposition of LEDGER:221 beside LEDGER:215, LEDGER:217 → new: the 2026-10-08 premise discussion is new; no earlier line freezes the heavy layer by kind (LEDGER:138 froze new mechanisms, lifted by LEDGER:208)
superseded: LEDGER:215 by LEDGER:217 — trial dropped: the 2026-10-08 premise discussion resolved against trials; replaced by the freeze and the asker build
decision: is the 2026-10-12 rule-adherence brief (diagnose under-firing afresh, begehung over the adherence axis) run at this desk → NO (operator, 2026-10-12, first-hand at lifecycle-b6). The ignition verdict (LEDGER:221) stands, the freeze (LEDGER:217) is not lifted. The brief's contrast case is parked as item D8 in the interruptor repo, which holds the rest
decision: why does the operator still have to be the trigger for a what-did-I-miss review, and where does the fix live → No computable event selects that moment (closure before 5 of 32 such questions vs 136 of 1162 other messages); lifecycle reviews never self-start; item close asks what was met, not what is open. Fix: interruptor C1 on a commit cadence. Record: interruptor docs/specimens/2026-10-21-c1-moment
decision: join disposition of LEDGER:225 beside LEDGER:151 → new: LEDGER:151 shares only the words still/live. The related line is LEDGER:221 (gap is ignition); it never tested whether an event exists at the completeness moment, nor placed a completeness trigger
decision: Are lc-239 and lc-315 terminal after the close-the-system arc W3? → YES, closed DONE at f81af6953ac3776bfdf4f4c81322bd0f70bd0567 by lane sonnet-lc-close (dev-a2 desk): every governed declaration at schema 6, 0 kind_stage_undeclared, 0 dangling_reference; skill-craft un-governed. Desk-verified at the artifact.
decision: where the fix lives (global corpus rule vs lifecycle mechanism) and its form → moot (closed by lc-340)
dropped: lc-340 — moved to dotfiles df-314: operator decision 2026-11-03, the fix lives in the global corpus
decision: Does the 2026-10-08 freeze of the heavy layer (LEDGER:217) still hold? → NO, thawed to remove and shorten (operator, 2026-12-14, at the exploring desk: 'lets unfreeze and do the necessary changes'). Parked mechanisms stay parked, each needs its own reason. Plan: dotfiles docs/directives/2026-12-14-unhobble-arc.md, D
decision: join disposition of LEDGER:230 beside LEDGER:203, LEDGER:213, LEDGER:217 → new: LEDGER:217 set the freeze; no later line lifts it
superseded: LEDGER:217 by LEDGER:230 — thawed by the operator 2026-12-14, for removal only

## Archive (pre-migration)

Everything below is this repo's ledger as it was written BEFORE the tool
owned this file: prose entries, one per bullet, in the corpus's on-disk-ledger
form. Held verbatim and not graded — it will never satisfy a fixed-slot shape
and was never meant to, and deleting it to make the parse clean would be the
exit that leaves no trace. `ledger check` prints how many lines it did not
read rather than reporting a clean parse over the part it did.

## Entries

- **2026-08-26 — repo born.** `git init -b main`, laid out to
  dispatch-guards' convention (root `.claude-plugin/marketplace.json`
  + `CLAUDE.md`/`LEDGER.md`/`BACKLOG.md`/`dev-notes/`/`tools/`;
  `plugin/` holding `.claude-plugin/plugin.json`, `cli/`, `skills/`).
  Basis: the wave-1 dispatch brief D-a, itself resting on
  carrier-rework-design-2026-08-26 §3.8. **No remote, and none is to
  be created** — publishing a new public repo is the operator's act.
- **2026-08-26 — the leak scan precedes the first commit.**
  `tools/absence-scan.mjs` and `test/absence-scan.test.mjs` are
  byte-identical copies of claude-code-cache-fix's (`cmp` silent on
  both), armed as `.git/hooks/pre-push` -> `tools/git-hooks/pre-push`
  before this repo's first commit, per design §3.3/§5. Rejected
  alternative: porting the 1,127-line node scanner to python to match
  the CLI. Rejected because it would re-derive a red-proven
  instrument for no requirement the design states; `lifecycle` shells
  out and reports its exit code, and a missing node runtime is
  COULD-NOT-VERIFY, never a pass.
- **2026-08-26 — two transitive dependencies came with the copy.**
  `tools/tmpdir.mjs` and `test/fixtures/cc-transcript-shape-snapshot.json`
  are imported by the bite file; without them it does not load, and a
  bite file that cannot execute is not a bite file. Both copied
  byte-identically, both `cmp`-silent.
- **2026-08-26 — FINDING, open: the design's named firing input for
  the "leak scan on the plugin repo" refusal row does not fire.**
  §3.9 names "a planted `/home/<user>/…` path in a template"; the
  scanner has no such class (its classes are `b64-run`,
  `nested-payload`, `live-timestamp`, `capture-uuid`, `raw-content`,
  `capture-key-prefix`). Measured: a planted absolute home path
  naming a SIBLING repo under the operator's dev tree (the literal is
  not reproduced here — this repo is built to be published and the
  path is exactly the class the scan exists to catch; the concrete
  string is in the desk's internal notes, and `git log -S` over this
  file's history resolves it for anyone who needs the original
  measurement) in a markdown file scans CLEAN, exit 0; the same
  planted line under the SOURCE-scope class shipped 2026-08-26 fires
  `foreign-path`, exit 2 — which is what closed this gap. A planted
  `s-`+8-hex token in
  the same file fires `capture-key-prefix`, exit 2. The row was
  red-proven with the second input; the first is reported to the
  judgment desk as a design-vs-instrument gap, since closing it means
  either a new scanner class or an amended row — both design
  decisions, not this repo's to take.
- **2026-08-26 — declaration schema decisions** (stage 2; the
  brief's D-h assigns the VALUES for claude-code-cache-fix, the key
  spellings are this schema's). `head-rule` is structured
  (`{"lead-goal": "mitigate"}`) rather than the prose sentence "a
  MITIGATE-goal item leads whenever one is complete", so the head
  picker can read it and the prose is its rendering rather than a
  second body. `exit` is an object (`action` + `recording-act`, plus
  an optional `detail`) so that "a registry row missing `exit`" and
  "an exit without its recording act" are both mechanically visible;
  the other five stages are strings with shape rules.
  `schema` is a required integer with a floor, mirroring `ITEMS.md`'s
  own version line — the Begehung's "the registry no reader,
  `ITEMS.md` no version" findings are the reason a declaration
  without a version is not acceptable here.
- **2026-08-26 — `lifecycle item check` exists because the shape
  check needed an entry point.** §3.9 names a "pre-commit shape
  check" over `ITEMS.md`; the brief's D-c verb list
  (`item add|ready|park|close|ratio`, `ledger`, `lane list`, `kind`,
  `migrate`, `--test`) gives it none. Surfaced to the desk as a gap;
  spelled `item check` here so stage 3 can deliver the check it owes.
- **2026-08-26 — `git check-ignore -v` does NOT answer "is this
  ignored".** Measured here after this repo's own pair test went red on
  its control. `-v` changes the EXIT SEMANTICS, not just the output:
  without it, 0 = ignored and 1 = not ignored; with it, 0 = "some
  pattern had an opinion", which a NEGATION also satisfies. One scratch
  repo, one invocation apart: without `-v`, a negated path → 1, a
  genuinely ignored sibling → 0, an untouched path → 1; with `-v`, the
  negated path → 0 and the ignored sibling → 0, indistinguishable. The
  first draft of `ignored_by_git` used `-v` and would have fired on
  every repo whose negation was correct. Second property, kept
  deliberately: `check-ignore` skips TRACKED paths (exit 1) unless
  `--no-index`, which is the right answer to the question actually
  asked — a tracked file reaches every clone whatever the ignore rules
  say. **Consequence for wave 1 stage 9:** the brief's verifier item 6
  expects `check-ignore -v .claude/lifecycle.json` to exit non-zero
  with no output after the negation lands. That holds only once the
  file is TRACKED. Run against the working tree BEFORE the commit it
  exits 0 and prints the negation line, which reads like a failure and
  is not one.
- **2026-08-26 — FINDING, open: cache-fix's declared laws file is 243
  lines against a cap of 60.** Measured (`wc -l CLAUDE.local.md`). So
  `kind check` on cache-fix's real declaration will fire
  `laws_over_cap` at stage 9. That is the checker working, not a
  defect: the decomposition that brings the file under cap is wave 2's
  (design §3.3, laws to the declared file under a 60-line cap).
  Recorded so the stage-9 desk does not read the red as a stage-9 bug.
- **2026-08-26 — DEVIATION: the plugin version moves during
  construction, against the brief's "no version bump anywhere".** The
  machine's global pre-commit blocks a plugin payload change without a
  version bump. Its premise is an installed copy that could go stale;
  for a plugin never released, with no remote, installed nowhere, that
  premise is false and the guard over-fires. Its repair (a declared
  exemption in the guard's own data) lives in the dotfiles repo, which
  this dispatch may not write. Rejected alternative: `--no-verify` —
  it disables EVERY lane in that hook rather than the one that fired,
  and trains the override habit that kills a guard. So: 0.1.0 birth,
  0.1.1 stage 2, 0.1.2 stage 3. Open for the desk: reset to 0.1.0 at
  release, or get the never-released case declared in the guard.
- **2026-08-26 — FIXED, shipped defect: `ignored_by_git` omitted
  `--no-index`, so `kind check` reported CLEAN over a TRACKED ignored
  declaration** — which is every declaration a real repo has once it
  is committed. Found by W1a in its own shipped code, confirmed at the
  source by the execution desk, fixed here. Measured before the fix,
  one repo, one path: PLANT (tracked, negation absent) exit 0 CLEAN,
  no findings; CONTROL (tracked, negation present) exit 0 CLEAN — the
  two INDISTINGUISHABLE, which is what makes it a defect rather than a
  gap. After: plant exit 2 `declaration_ignored`, control exit 0. The
  four `git check-ignore` arms: tracked+absent `--no-index`→0 / bare→1;
  untracked+absent `--no-index`→0; untracked+present `--no-index`→1 —
  so the flag closes the tracked case and leaves the existing row's
  pair intact. The docstring paragraph justifying the omission ("a
  tracked file reaches every clone whatever the ignore rules say") is
  DELETED rather than amended: it is true and answers a different
  question than the hazard, which is a declaration one `git rm
  --cached` away from vanishing silently. Correct-sounding prose left
  beside a corrected line is how the next reader restores the bug.
- **2026-08-26 — FINDING on the neighbouring line, fixed in the same
  commit: `ignore_pattern` needed `--no-index` too.** Probed rather
  than reasoned about, per the brief. Measured on a tracked, genuinely
  ignored path: `check-ignore -v` without the flag prints NOTHING and
  exits 1, while with it it prints `.gitignore:1:.claude/*`. So the
  moment the verdict call gained `--no-index`, the two calls were
  asking about different universes of paths and the newly-covered
  tracked finding would have carried "(pattern could not be resolved)"
  in place of the line that caused it. The `-v` exit-semantics hazard
  does not reach this call: it reads STDOUT only, never the exit code,
  and runs only after the verdict is already True.
- **2026-08-26 — the roster's row→finding-row mapping is DECLARED, not
  derived.** `Row.finding_row` (default None = same as `ident`) replaces
  `row.ident.split("_missing_")[0]` in `test_refusals.py`. Two roster
  rows now prove two firing inputs of ONE refusal
  (`declaration_ignored`, tracked and untracked), which the string
  surgery could not express. The derivation was also unsound in the
  general case: a split on a magic substring silently returns the whole
  ident for every ident that does not contain it, which reads as "no
  mapping needed" whether or not one is. The assertion also tightened
  from a prefix match (`[name`) to the full token (`[name]`).
- **2026-08-26 — DEVIATION: stages 4, 5 and 6 land in ONE commit, not
  three.** The brief's commit plan says one per stage; D-d's stage
  ORDER cannot be honoured as a commit order because stage 4 depends on
  both later stages. §3.2's intake join must print matching `rejected:`
  ledger lines (stage 6's reader) and its `supersede` disposition must
  move a body to the done home (stage 5's move). Reconstructing three
  commits would mean committing two states that fail their own
  verifier, in an order the work never had. Reported to the desk as an
  ordering defect in D-d rather than resolved here.
- **2026-08-26 — the join is TWO-PHASE because a CLI has no dialogue.**
  §3.2 says "the caller answers merge-into / supersede / new". An add
  that finds candidates and carries no `--join` REFUSES (exit 2) and
  prints them with their `rejected:` lines; the caller re-runs with the
  answer. Rejected alternative: write first and report candidates
  afterwards — that is an insert with a report attached, and the whole
  point of §3.2 is that the question precedes the write.
- **2026-08-26 — the join's matching rule, and why the two halves
  differ.** Write-set: EXACT equality over comma-separated normalized
  entries, `NONE` and `UNKNOWN` never matching (§3.2 states UNKNOWN;
  NONE is the same argument one level over — two items realizing
  nowhere are not thereby related). Deliberately not substring or
  prefix matching: `tools/x.py` and `tools/x.py.bak` share a prefix and
  are different write-sets, and a substring test is a prefix match in
  an equality's costume. Requirement: >= 2 shared tokens
  (`MATCH_MIN_TOKENS`), token = a >=4-char word minus a short stopword
  list. One token would match nearly every pair in a repo whose
  vocabulary is its own domain, and a join listing forty candidates is
  one nobody reads — the over-firing guard that trains the reflex to
  skip it.
- **2026-08-26 — the cost test needs `--hunks` and says so rather than
  clearing.** The tool can count the write-set's files; it cannot see
  hunks, so the caller states the count. A one-path write-set with no
  `--hunks` is COULD NOT VERIFY (exit 3), never a pass: a cost test
  that silently cleared every add it could not evaluate would clear
  exactly the adds worth vetoing. Veto = one path + one hunk + a
  non-operator source. `--source operator` skips the VETO and never the
  join (§3.2), because whether a thing is already booked is a question
  about the carrier and authority does not answer it.
- **2026-08-26 — `--absence` is required for EVERY `new`, candidates or
  not.** §3.2 puts the named absence on `new` itself, not on the
  contested case; the join only decides whether `new` is the right
  disposition. Rejected alternative: require it only when candidates
  exist — that would make the uncontested add, which is most adds, the
  one path with no cost question at all.
- **2026-08-26 — `merge-into` writes NOTHING to the carrier.** That is
  what makes a detector safe to run twice (§3.2's own reason for the
  disposition): the second sighting of one problem is the same problem,
  and any carrier write would make it two. The event is recorded in the
  fire log (`detail=merge-into <id>`) — an id, never a body, so the
  fire log's no-payload rule holds.
- **2026-08-26 — the move's COMMIT belongs to the caller, not to
  `move_to_done`.** §3.1's "append, delete, commit" is three steps, and
  the third one's FILE SET depends on the act: a plain close commits
  two files, a drop and a supersede commit three (the ledger line).
  Committing the pair inside the move would leave the ledger line
  recording a move that the same commit did not contain. Commits are by
  PATHSPEC — the index is shared with whatever else runs in the work
  tree, so `git add` then commit would carry a co-writer's staged paths
  out under this message.
- **2026-08-26 — FINDING, fixed: the conservation identity told the
  LOSS story over the RECOVERABLE case.** One message for both signs of
  the delta. Found by the interrupted-move test, not by review: the
  crash window leaves two copies, so `actual − expected` is +1, and the
  message read "a body left the carrier by a path that is not a
  closure — a hand deletion". A reader following it would hunt for a
  deletion that never happened, next to a DUPLICATE line saying the
  opposite. Now two rows: `conservation_short` (delta < 0, a real loss)
  and `conservation_surplus` (delta > 0, ordinarily an interrupted
  close, recoverable, cross-referencing the duplicate line).
  **`conservation_surplus` is NOT a §3.9 row** — the table names only
  "conservation short". Surfaced to the desk.
- **2026-08-26 — FINDING about the INSTRUMENT: comparing exit codes
  alone does not discriminate between two refusals.** `tools/prove-rows.py`
  first compared each row's plant by exit code. It reported
  `parked_without_typed_blocker` unproven: disabling `item park`'s own
  typed-blocker guard left the code at 2, because the shared
  `_check_blocker` catches the same input under a DIFFERENT row's name.
  Every finding in this system is a 2, so a code comparison separates
  something-happened from nothing-happened when the question is WHICH
  refusal fired. The verdict signature is now `code` + whether the
  row's own name appears in its output, and the row proves cleanly
  (`2/named -> 2/unnamed`).
- **2026-08-26 — `item ready` answers COULD NOT VERIFY on an `evidence`
  blocker, deliberately.** §3.1 says an evidence predicate is
  "evaluated like a trigger", and trigger evaluation plus its policy is
  §3.3/§3.4 — `lane list`, stage 7, which is W1c's. Building a second
  evaluator here would put two bodies behind one contract and they
  would disagree about the `>=2` BROKEN case first. So the blocker's
  state is reported as unknown, which is not the same as still blocked.
  Open for W1c: `item ready` should call stage 7's evaluator once it
  exists.
- **2026-08-26 — `item ratio` has no stage in D-d.** W1a's
  `NOT_YET_BUILT` mapped it to stage 5, but D-d's stage 5 is
  `item ready|park|close` and the W1b brief's scope repeats that list
  without ratio. Left unbuilt rather than given a stage this desk did
  not assign; the refusal message now says so instead of naming a stage
  that would have been contradicted the moment stage 5 shipped.
- **2026-08-26 — FINDING: `foreign_origin_item` was in NEITHER the row
  list nor PROSE_REST before stage 4.** §3.9 names it ("public repo,
  foreign-origin item"), and the roster's whole contract is that a row
  it cannot fire is LABELLED. A row in neither list is the one state
  the two lists exist to make impossible. Now an executable row.
- **2026-08-26 — the declaration names the closure home TWICE and the
  disagreement is a finding.** Top-level `closure-home` and the `done
  bodies` kind's `home` are two spellings of one fact. Resolution runs
  through `closure-home`; a `done bodies` home that differs is
  `closure_home_split`, refused rather than tie-broken. A reader
  resolves through whichever it happens to open, and the two diverge
  from the moment they disagree. Also not a §3.9 row — surfaced.
- **2026-08-26 — `item check` now answers for the whole carrier
  SYSTEM, so its answer can be COULD NOT VERIFY where it was CLEAN.**
  It runs the single-file shape check, then the cross-home duplicate
  check, then conservation. A repo whose done home is absent now gets
  exit 3 rather than 0 — correct under the three-answer rule (an unread
  done home contributes 0, and 0 is a number shaped like a pass), but
  it is a behaviour change to a verb stage 3 shipped. Stage 3's own
  unit tests are unaffected: they call `items.check_file` directly.
- **2026-08-26 — `lane list` reads a roster FILE under XDG config, one
  repo path per line.** `$XDG_CONFIG_HOME/lifecycle/repos`, default
  `~/.config/lifecycle/repos`; `#` comments and blanks ignored. §3.3
  names the path and not the format, so the format is this decision.
  Rejected alternative: a directory of per-repo files — it makes the
  roster's ORDER unstated and the "roster count" figure the design asks
  for becomes a listing rather than a read. Not under `~/.claude/`, for
  the fire log's reason. **Nothing creates this file in wave 1**: it is
  outside every write boundary this dispatch was given, so on this
  machine `lane list` answers `roster_absent` today — correctly, and it
  is a real gap for the desk rather than a defect.
- **2026-08-26 — a lane's `Trigger:` is parsed; the other three parts are
  reported by PRESENCE.** §3.3 gives a lane four parsed parts. The router
  needs one of them, and `Decides:`/the decision table/`Ends:` are wave
  2's along with the one-screen cap. The run says so in its own output
  rather than implying it read the whole lane — an assurance wider than
  its predicate is what this arc keeps finding.
- **2026-08-26 — ONE trigger evaluator, and the blocker mapping is not the
  identity** (W1b's open item, closed). `item ready`'s `evidence` blocker
  calls `lanes.evaluate_trigger`, the same function `lane list` calls. A
  trigger FIRES when its condition holds, and for a BLOCKER the condition
  holding means the evidence ARRIVED — so 0 is UNBLOCKED, 1 is the
  machine's court, and >=2 is a FINDING rather than a wait. Folding BROKEN
  into "still blocked" would leave the item waiting forever while the
  board showed ordinary waiting; the summary line therefore says "its
  blocker is BROKEN — not schedulable, and NOT waiting either".
- **2026-08-26 — the emit-site coverage check found SIX refusals the code
  was already emitting under no registered row** (assigned item B).
  `unknown_item`, `unknown_source`, `new_without_typed_blocker`,
  `move_uncommitted`, `ledger_shape`, `unregistered_kind` — each had no
  plant, no control and no line in §3.9's snapshot, so the roster's green
  said nothing about them. All six are executable rows now. The check
  derives its sites from the SOURCE (a literal bracketed row name,
  `Result.add("…")`, `problems.append(("…"))`) rather than from a list,
  so a site added tomorrow is found without anyone updating anything, and
  it names its own limit in its output: it cannot catch a refusal the
  PROSE requires and the code LACKS.
- **2026-08-26 — the coverage scan read its OWN documentation as data.**
  Its first run reported a row called `name`, from the three doc-comment
  lines describing the patterns it matches. Repaired by rewording the
  comments, NOT by exempting the file: an exemption would have blinded
  the scan to `emit_site_unregistered`, the one finding this module
  really emits.
- **2026-08-26 — `migration_reconciliation` was REMOVED rather than
  registered.** Every entry is either written or reported unclassified by
  construction — the two sets partition the read entries — so no INPUT
  falsifies the check. A predicate no input can falsify is unprovable
  rather than unproven, and registering it would have put a row in the
  roster that can never go red. The arithmetic is still checked; its
  answer is COULD NOT VERIFY on the run's own counts, which carries no
  row ident at all.
- **2026-08-26 — an `item add` missing a slot ENTIRELY never reaches
  `new_without_typed_blocker`.** `slot_value_problem` refuses the empty
  slot first and the run exits under `item_shape`, so the only input that
  reaches the typed-blocker refusal is `--write-set UNKNOWN` — the
  migration's own marker, present and non-empty and not filled. Found by
  that row's CONTROL going red, which is what a control is for.
- **2026-08-26 — prove-rows' "exactly one row changed" widened to "every
  changed row proves the SAME refusal".** Forced by `declaration_ignored`
  and `declaration_ignored_tracked`: two roster rows, one refusal, one
  decision site — so the honest mutation darkens both and the old
  assertion could not tell it from a careless one. The family is DERIVED
  from the roster's `finding_row` mapping, never hand-listed; for a row
  with no sibling the assertion is unchanged. Measured: of 41 mutations,
  exactly one exercises the widening.
- **2026-08-26 — CLOSED (backlog entry, was READY): `tools/prove-rows.py`
  covers 41 of 41 rows.** Was 16 of 28. The 12
  stage 1-3 rows assigned as item C, plus the 13 rows stages 7-9 added.
  Each mutation folds one VERDICT into another rather than removing
  machinery; two needed a non-obvious shape and both are recorded at
  their entries (`declaration_absent` and `laws_absent_could_not_verify`,
  where deleting the branch lets an exception produce the SAME
  could-not-verify and the row would not move).
- **2026-08-26 — `item close` RECORDS a moot decision blocker and does not
  refuse** (assigned item E). Closing is the desk's act and a guard there
  would fire on legitimate work — the ordinary case is exactly this: the
  question stopped mattering because the item shipped. So the fact is
  recorded in both places a later reader looks: `blocker-moot: <question>`
  on the moved body, and a `decision: <question> → moot (closed by <id>)`
  ledger line. Only a `decision` blocker qualifies; an item-id blocker
  resolves on its target's DONE and an evidence one is re-evaluated each
  pass, so neither is left hanging by a close. Where the question carries
  a ledger separator the body annotation still lands and the ledger half
  is COULD NOT VERIFY — never an ambiguous line, and never a refused
  close.
- **2026-08-26 — KNOWN GAP: the done home's blocks are never
  shape-checked**, so `blocker-moot:` and the pre-existing
  `superseded-by:` are UNKNOWN SLOTS that nothing reports. `item check`
  runs `check_file` over the LIVE carrier only; the done home is parsed
  for conservation and duplicates, whose callers ignore `parsed.problems`.
  Surfaced to the desk rather than repaired here: either the annotations
  become real slots or the done home gets its own shape check with them
  exempted, and both are design decisions.
- **2026-08-26 — the migration CUTS the `## Grades` section, and this was
  found by running it.** §4 row 1 says so ("`## Grades` prose
  declarations … CUT — the tool owns the vocabulary"), and the first real
  run over claude-code-cache-fix migrated that section's two bullets —
  which DESCRIBE the old grade words — as items `cf-1` and `cf-2`. The
  cut is data (`CUT_SECTIONS`) and the report PRINTS what was cut: a cut
  nobody prints is indistinguishable from a section that held nothing.
- **2026-08-26 — the migration's entry rule is "a top-level bullet that is
  BOLD or led by a grade-shaped word".** Not "starts with `- **`": the
  real carrier holds two entries written as plain `- DONE …` bullets,
  which that rule would have dropped in silence. The grade word is
  matched with a trailing guard against a following lowercase letter, so
  `OPEN-BOOKED` does not collapse onto `OPEN` and `MITIGATE-goal` is not
  a grade word at all — a prefix match in an equality's costume would
  silently give an entry another word's rule. A bullet that is neither is
  PROSE and is listed as non-entry content; the report carries the
  identity `bullets = entries + prose + cut`, so a bullet the reader did
  not see leaves a gap in a sum rather than no trace.
- **2026-08-26 — §4 row 1's PARKED branch is UNREACHABLE over
  claude-code-cache-fix's carrier.** "PARKED→PARKED with a typed blocker
  or NEW" turns on a typed blocker; the old carrier has no blocker slot
  and the design states no rule for deriving one from a body. So all 58
  PARKED entries take the NEW branch and the parked-ness — which court
  the item waits in — does not cross. That is the largest single
  information loss in the migration. Extracting a blocker from prose
  would be a classification rule invented at this tier, which D-f
  forbids; surfaced to the desk with the rule text recorded per entry.
- **2026-08-26 — `goal`, `done-criterion` and `evidence` have no
  migration rule.** §4 row 1 names UNKNOWN for the write-set alone, and a
  slot cannot be empty. `goal` and `done-criterion` are written UNKNOWN
  at the same width the design gives the write-set; `evidence` carries
  the source line range, which is the evidence a migrated entry actually
  has. Reported as a design gap, not closed here.
- **2026-08-26 — `LEDGER.md` cannot carry a prose header.** The ledger
  parser requires the FIRST non-blank line to be `schema: <n>`, and any
  other line is either a shape finding (before the schema line) or an
  unreadable line (after it). So a repo's ledger is exactly `schema: 1`
  until its first decision — a carrier in a public repo that cannot
  explain itself. Surfaced; the fix is a comment-line rule in the parser
  and that is a design decision.
- **2026-08-26 — the fire log lives under XDG state, never
  `~/.claude/`.** `$XDG_STATE_HOME/lifecycle/fire.jsonl` (default
  `~/.local/state/lifecycle/fire.jsonl`). Basis: on this machine
  `~/.claude/` is protected by path shape, so tool data kept there
  costs a permission dialog on every read and write — for the
  operator and for every dispatched agent — and one such prompt
  denied mid-task has already lost a session's work.

- 2026-08-26 — **G10, in the W1c lane's words, landed by the integrating desk
  because its write grant had ended.** A row whose firing input does not exist
  cannot be red-proven. Design §3.9's replacement row "a kind grew without an
  exit event" names `lifecycle retire` as its firing input; that verb is in no
  D-c list and no D-d stage. Registering it today would put an UNPROVABLE row
  in the roster — not an unproven one — the same shape the lane removed
  `migration_reconciliation` for two hours earlier in the same dispatch. Two
  instances of one class inside one lane, and the strongest single argument
  for giving the no-caps correction its own brief rather than folding it in.
  Basis: the lane's addendum; JOURNAL J16.

- 2026-08-26 — **G11, same provenance.** `bound` → the growth-control
  vocabulary (`bounded-by-exit` / `compacted` / `unbounded-with-reason`) is a
  SCHEMA change with every declaration as a dependent, landing on a dispatch
  that had already committed a declaration under the old stage. The migration
  would have to run over both the schema and the artifact it produced. A wave
  boundary, not a patch. Cheapest NOW rather than later: exactly one
  declaration exists today (claude-code-cache-fix's dry-run one), and two exist
  tomorrow. Basis: the lane's addendum.
- **2026-08-28 — wave 5, item G: the shared grammar module, and the
  silent-corruption defect it uncovered.** Lane `opus-lc40-grammar`
  (opus; peer desk `dotfiles-a7` dispatching, grading and integrating;
  judgment desk `claude-code-cache-fix-14`). Four commits, booked here
  because the pre-push gate rightly blocks a marked subagent commit
  whose sha sits in no record carrier: `0c11b7f` bump 0.3.20 -> 0.3.21
  alone and FIRST (the bump-first plan, measured this wave in a scratch
  clone: payload without bump REFUSED, payload+bump in one commit
  ACCEPTED, and with the bump committed-but-unpushed a second payload
  commit ACCEPTED, because the guard compares against origin and not
  against the parent) · `a146b62` `grammar.py` NEW plus six modules,
  +301/-65 · `ec1ab60` `test_verbs.py` +134 · `c03399e` the third id
  spelling the lane's own first sweep missed. THE MODULE owns the
  `## <id>` heading, the slot line, ARCHIVE_HEADING, the id forms, the
  ledger separators and `check_prose`, and REGRADE_BLOCKER — the
  minting form now beside the predicate that judges it; old names
  re-exported so every existing reader keeps one source.
  THE SECOND RED, not in the brief and worth more than the refactor:
  `verbs._set_slots` FOUND a block with `^##\s+(\S+)\s*$` and ENDED it
  with `startswith("## ")`. Those disagree on a tab-separated heading,
  and where they disagreed the write loop ran past its block into the
  next item — `item park` and `item promote` the two callers, exit 0,
  no finding, both blocks still well-formed. Red against a whole-repo
  `git archive` of 66bd2af whose own self-check was green first:
  `AssertionError: 'PARKED' != 'READY' : xx-2 was parked by a call that
  named xx-1`. Both ends now come from `grammar`.
  EXISTING DATA IS CLEAN, measured before the fix was trusted rather
  than assumed: 551 `##` headings across all six live carriers
  (dotfiles, lifecycle, cache-fix ITEMS.md + ITEMS-DONE.md), every one
  `'## '` with exactly one space, zero anomalies — with a planted-file
  control that flagged tab, double-space and no-space while ignoring
  the good headings and a real `###` body line, so the zero is an
  absence and not a dead pattern. Blast radius future-only; no repair
  owed.
  VERIFIED AT THE ARTIFACT by the peer desk, bytecode caches deleted
  first: `Ran 281 tests … OK` (275 baseline + 6), 0 failed 0 SKIPPED;
  `--test` `rows: 73  73 passed, 0 failed, 0 raised, 0 skipped`,
  identical to baseline; `prove-rows` `63 of 73`, same ten named rows,
  none newly dark. Booked from the lane's honest residue: lc-63
  (`item promote` inherits the fix through the shared helper and has no
  executed arm of its own). One basis correction fed back: `ends_block`'s
  docstring says a block's body lines never begin with `##`, which is
  false — `cache-fix/ITEMS-DONE.md:2509` is a `###` line inside a body
  — while the predicate is anchored at exactly two hashes and is
  therefore correct. The code holds; the sentence justifying it was
  wider than what it establishes.
2026-09-20: fact (lifecycle-d9, baseline arm of the drift-trigger probe RETURNED): 7 operator goal-question events over the local corpus 2026-08-04..2026-09-20 — 7/7 goal-reads CORRECT (rider-1 wrong-restatement class EMPTY), course change 6/7 (5/7 strict), confound measured: 5/7 asks signed, unsigned cell n=2 → COULD NOT VERIFY on trigger-sufficiency; treatment arm stays the discriminator. Result + corrected instrument-limit reasoning: docs/audits/2026-09-20-direction-drift-trigger-probe-design.md (THE BASELINE ARM HAS RUN); evidence artifacts in dotfiles-private claude/records/drift-baseline-2026-09-20/. Sweep by delegated desk lifecycle-ef, rows verified here at the raw records. Basis: the TSV and both report parts, graded at this desk.
2026-09-20: fact (correction to the preceding fact line, caught by lifecycle-ef before the operator acted on it): "dotfiles-private" is not a repo name — no such checkout exists; the evidence artifacts sit in the operator's PRIVATE repo `dotfiles` at claude/records/drift-baseline-2026-09-20/, pushed (66b0d7e), byte-identical to the lane's originals (sha256-verified by the lane), 0 full UUIDs. Basis: the lane's measured checks, and the design doc's pointer corrected in the same commit as this line.
2026-09-20: fact (lifecycle-d9, erosion probe RETURNED — the second of the two ledgered pre-round probes): verdict HEALTH on the pre-registered criterion — 797 previously-proven row-pair transitions across a roster growing 41->127, ONE rider-1 erosion instance (0.13%, amend_nothing_to_amend since 55591ec), one arrangement-break (capture_dominated since a533253), no rising rate, no silent roster drops. Both live regressions booked as lc-251 (READY). Result: docs/audits/2026-09-19-erosion-probe-design.md (THE PROBE HAS RUN) + docs/audits/erosion-survival-2026-09-20.tsv. Basis: lane table re-derived independently at this desk from the TSV, cell-for-cell agreement. BOTH PROBES ARE NOW IN — the ledgered decision round is unblocked.
2026-09-20: fact (correction to the 608-line erosion fact above, found grading the lc-251 lane): today's erosion run was the SECOND — lc-234 ran the probe 2026-09-19 (6 samples, docs/audits/2026-09-19-erosion-probe-results.md, verdict HEALTH issued at that round desk, item closed on it). The design doc's header and the-loop.md M6 still read "not run", and this desk composed the wave from those labels without listing docs/audits/ — the stale label cost a lane; the runs converge on everything (HEALTH, both casualties, fa6ea7e as the erosion instance's causal commit — NOT 55591ec, which is just run 2's first sample after it; and capture_dominated was never proven — its 8 PROVEN samples were a prove-rows scoring defect fixed at 0737205). Labels repaired in the same commit as this line. lc-251's evidence and write-set carry the refuted hypothesis and await amendment from the lane's halt report.
2026-09-20: fact (lifecycle-d9, booking for the pre-push gate): lc-255's build spans two lane commits — bbc013e (verb+wiring+refusal row+arrangement+12 tests) and ce7edfe (wording fix, report deviation d7); the closure ref carries ce7edfe and this line books bbc013e. Desk re-runs at the artifact: suite 1002 OK, --test 128/128 CLEAN, prove-rows pair PROVEN, live exits 2/0/3 with read=items in the fire log.
2026-09-29: fact (operator-commissioned transcript study, this desk + one sonnet extraction lane): fresh operator-as-trigger specimen from the live cachyos-setup-71 freeze arc — 0 unprompted completeness enumerations vs 9 operator-fired catches over ~16h in a fully governed session (banner, ledger, items, investigation record all present and used); the arc's first WRITTEN coverage enumeration exists only as the answer to the operator's anchor question ("we keep improving triggered by me asking questions"), and the operator's very next question surfaced a method gap whose deciding fact sat ledgered and unapplied (the O6 moments-of-application shape, out-of-repo sibling). Evidence for the DEMAND leg over PRESENCE; gate-2's named worst case observed live. Analysis + figures + instrument note (a type=="user" filter is blind to queued_command interjections, 5 of 17 operator messages): docs/audits/2026-09-29-operator-trigger-specimen-cachyos-setup-71.md. Basis: lane citations re-read at this desk (transcript lines 2562/2628/2649/2367), counts re-run at the artifact.
