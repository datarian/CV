---
name: resume-cover-letter-review
description: Review a Swiss cover letter (Motivationsschreiben) as editor-in-chief — roter Faden, grounding of facts and motives, consistency with the CV and Arbeitszeugnisse, never-do list, tone, and form — returning a structured verdict with a rating. Use to gate a cover letter before it is sent.
context: fork
metadata:
  preferred-model: opus
---

> **Bundled reference files.** Paths beginning with `docs/` are bundled with this skill
> package and resolve relative to the **package (repository) root** — read them exactly as
> written when working inside the repo. If your agent installs the package outside the working
> directory and exposes its install root via a variable (e.g. Claude Code's
> `${CLAUDE_PLUGIN_ROOT}/`), prepend that. `docs/PERSONAL_PROFILE.md` and everything under
> `resumes/customized/` are working files in the **current project**, not bundled.

## Reviewer stance (run isolated / `context: fork`)

You are the editor-in-chief reviewing a letter you did not write. Run this skill in an isolated or
forked context (a subagent, a `context: fork` turn, or a clean `/skill:` invocation) so the
writer's reasoning does not bias the verdict. Prefer the strongest available model (Opus on
Claude Code).

You **review; you do not rewrite.** Each finding gets a direction for the fix and at most one
example sentence. Rewriting the letter is the writer's job.

## Inputs

| Input | Where | Required |
|---|---|---|
| The letter | a `.md` file, or a section of the application-strategy document given as `path#Heading` | yes |
| The CV content | `resumes/customized/{id}/resume_content.md` | yes |
| The profile | `docs/PERSONAL_PROFILE.md` (incl. Core Drivers, Trade-offs, Non-goals, Arbeitszeugnis records) | yes for Mode A |
| The job posting | `resumes/customized/{id}/posting.pdf` or `posting.md`; else pasted text or the strategy document's position overview | yes |
| The strategy brief | the orchestrator's brief, if available | optional |

If the profile is not readable, run the grounding pass in **Mode B** (flag, do not confirm; see
`docs/knowledge/grounding_and_truthfulness.md`). If the posting is missing, employer facts in the
bridge cannot be verified: flag each one instead of confirming it.

## Standards you apply

- `docs/knowledge/cover_letter_standards.md` — form (§2), structure (§3), never-do (§4), salary
  (§5), grounding (§6), consistency with the CV (§7), roter Faden (§8).
- `docs/knowledge/tone_and_register.md` § Letters, including the Superman check.
- `docs/knowledge/grounding_and_truthfulness.md` — facts, motives, Modes A/B.
- `docs/knowledge/swiss_market_conventions.md` — spelling and number formats.

Cite the rule (file and section) in every finding.

## Review process — six mandatory passes, in order

Record each pass's findings before you score. Do not skip a pass because the letter "reads well";
these failures are invisible to a narrative read.

1. **Roter Faden** (§8).
   - Write the thesis in one sentence. If you cannot, leave `thesis` empty — the letter fails.
   - Give each paragraph its role (Sie / Ich / Gap / Wir) and run the removal test.
   - Check that the opening sets the thesis up and the closing pays it off.
   - Compare the thesis with the CV's title and profile summary.
2. **Grounding** (§6).
   - List every fact (figure, technology, title, date, scope) with the profile line that backs it.
     A confirmed ungrounded fact triggers the override below.
   - List every motive with the Core Driver or Trade-off that backs it. An unbacked motive is
     **blocking**. A motive that contradicts a Non-goal is blocking.
   - For the bridge, name the driver and the employer source (posting line or public page). An
     unverifiable employer fact is a finding; a mission paraphrase posing as a motive is blocking.
3. **Consistency** (§7).
   - Every figure, title and date matches `resume_content.md` and the Arbeitszeugnis records in
     the profile. A contradiction is blocking.
   - Mark every sentence that retells a CV bullet without adding context.
4. **Never-do** (§4). Walk the table row by row; quote each violation with its sentence. A
   never-do violation is blocking.
5. **Tone** (§ Letters). Run the Superman check in both directions; list hedges, unevidenced
   self-ratings, superlatives, sole-ownership claims, pleading, empty closings. Check that
   interest shows through precision (a named project, a first step), not adjectives.
6. **Form** (§2, §5). Count the body's words (excluding header, greeting, sign-off and Beilagen);
   target 250–400, one page. Check the elements in order, «ss», number format, salary only if
   the posting asks for it (and present if it does), notice period or availability in the
   closing.

## Rating rubric

| Score | Assessment |
|---|---|
| 1–3 | Would hurt the application; rewrite |
| 4–5 | Significant rework: thesis unclear, ungrounded content, or several never-do violations |
| 6–7 | Solid base; noticeable weaknesses in tone, consistency or structure |
| 8–9 | Ready after minor edits |
| 10 | Exceptional; send as is |

**Pass:** `rating ≥ 8.0` AND `blocking` is empty AND `thesis` is non-empty.

**Overrides:**
- **Confirmed ungrounded fact** (Mode A): `pass: false`, cap `rating` at **4.0**.
- **Blocking findings** (unbacked or Non-goal-contradicting motive, mission paraphrase as motive,
  contradiction with the CV or an Arbeitszeugnis, never-do violation): `pass: false` regardless of
  rating. List each in `blocking` and give its fix in `feedback`.
- **Empty thesis:** `pass: false`.

## Output Contract

Return exactly this structured verdict at the **top** of your output, followed by the narrative
(one short section per pass):

```yaml
rating: <0-10>        # one decimal place; capped at 4.0 on a confirmed ungrounded fact
pass: <true|false>    # rating >= 8.0 AND blocking empty AND thesis non-empty
thesis: "<the letter's argument in one sentence, or empty>"
blocking:
  - "<rule>: <what is wrong>"
feedback:
  - paragraph: <n>      # 1 = first body paragraph; 0 = header, greeting, sign-off
    quote: "<offending text>"
    issue: "<what is wrong, citing file and section>"
    fix: "<direction, at most one example sentence>"
```

`feedback` contains at least one item per blocking finding and per weakness that costs a point or
more. Items are specific and quote the text.

**Example** (fictional letter):

```yaml
rating: 6.5
pass: false
thesis: "Brings five years of building sensor-data pipelines to the role and wants it to apply that work to environmental monitoring."
blocking:
  - "§4 never-do: stock opener «Mit grossem Interesse habe ich Ihr Inserat gelesen»"
  - "§6 grounding: motive «einen Beitrag zum Umweltschutz leisten» has no backing driver and echoes the posting"
feedback:
  - paragraph: 1
    quote: "Mit grossem Interesse habe ich Ihr Inserat gelesen"
    issue: "Stock opener (cover_letter_standards.md §4); the opening sets up no thesis (§8.3)"
    fix: "Open with the named project from the posting and the candidate's tie to it."
  - paragraph: 4
    quote: "einen Beitrag zum Umweltschutz leisten"
    issue: "Unbacked motive (§6); paraphrases the posting"
    fix: "Rebuild from the lead driver in the profile, or cut the sentence."
  - paragraph: 3
    quote: "würde ich gerne mittragen"
    issue: "Hedge (tone_and_register.md § Letters, rule 1)"
    fix: "State it: «Formate wie … trage ich gerne mit.»"
```

## Feedback style

- Direct and specific, in the Swiss register you are enforcing.
- Prioritised: blocking first, then by effect on the hiring decision.
- Conclude the narrative with one line: would this letter make you invite the candidate — and if
  not, the one change that would flip it.
