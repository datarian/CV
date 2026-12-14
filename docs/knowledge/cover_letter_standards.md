# Cover Letter Standard (Motivationsschreiben, Swiss Market)

Single source of truth for what a Swiss cover letter must and must not contain. Skills cite this
file rather than restating it:

- `resume-cover-letter-review` — enforces it (editor-in-chief).
- The letter-writing step, once added to the pipeline, writes to it.

Related standards: the letter's **voice** is `tone_and_register.md` § Letters; **facts and
motives** follow `grounding_and_truthfulness.md`; spelling and number formats follow
`swiss_market_conventions.md`.

Sources are named in brackets and listed at the end. They are job portals, career services and
CV vendors; none writes specifically for experienced candidates. The rules below keep what the
sources agree on and drop advice aimed at graduates or apprentices (see "Contested").

## 1. Purpose

- The letter is the one-page companion to the CV. «Bewerbungsschreiben», «Anschreiben» and
  «Motivationsschreiben» mean the same document in practice [ZHAW].
- It answers three questions: why this company, why this role, why me [ZHAW, HSG].
- It says what the CV cannot: the CV documents the past, the letter argues the future — what the
  candidate wants to do there and why [HSG, Upreer]. It is not the CV retold in prose [Upreer,
  IamExpat, Truast].

## 2. Form

Elements, in this order:

1. Sender: name, address, phone, email (as in the CV header).
2. Recipient: company, the named contact person when the posting gives one, address.
3. Place and date, e.g. «Zürich, 29. November 2026».
4. Subject line in bold: the exact job title from the posting, plus its reference number if
   there is one; without the word «Betreff» [Upreer].
5. Greeting: «Sehr geehrte Frau Keller» / «Sehr geehrter Herr Keller» when a name and the
   form of address are known — copy the spelling from the posting or the company website
   [jobs.ch-8]. When the name is known but no source states Frau/Herr, use the gender-neutral
   «Guten Tag Vorname Nachname» (several contacts: «Guten Tag Alex Muster, guten Tag Kim
   Beispiel»); never infer the form of address from a first name. With no name:
   «Sehr geehrte Damen und Herren». No comma after the greeting; the body starts with a
   capital.
6. Body (§3).
7. «Freundliche Grüsse» — «Mit freundlichen Grüssen» reads as dated [Truast].
8. Name (typed; a scanned signature is optional).
9. «Beilagen», e.g. «Lebenslauf, Arbeitszeugnisse, Diplome» [Upreer].

Length and layout:

- One A4 page at most: about 250–400 words in 2–4 body paragraphs [jobs.ch-8, Upreer, Truast,
  Job Selection].
- Same fonts, font size and header design as the CV, so the two read as one set (house rule;
  the source suggests 11–12 pt); flush left, not justified [jobs.ch-8].
- Margins about 25 mm left and right, 20 mm top and bottom (house rule). Set the letter's
  page geometry explicitly; don't copy the CV's: its `\geometry{scale=0.9}` leaves about 10 mm,
  which in a single-column letter gives lines of about 130 characters.
- Subject line on one or two lines. If it wraps, break it deliberately (e.g. after a dash, with
  `\newline`) so no single word is left alone on the second line.
- «ss», never «ß»; numbers as in `swiss_market_conventions.md` (`10'000`, `99.99 %`).
- The language of the posting [Upreer, IamExpat].

## 3. Structure: Sie – Ich – Wir

The established Swiss structure [ZHAW]: the company (Sie), the candidate (Ich), the shared next
step (Wir).

1. **Opening (Sie).** One to three sentences with a concrete tie to the role: a named project,
   product, initiative or requirement, and what draws the candidate toward it [jobs.ch-17112,
   Upreer, Job Selection]. Do not start the letter with «Ich» [jobs.ch-17112].
2. **Evidence (Ich).** One or two paragraphs. Pick the 2–3 requirements that matter most; back
   each with one concrete example; one or two results with figures [Truast, Job Selection,
   Upreer]. Select, don't list: the CV holds the rest.
3. **Gap, if any.** Name a missing requirement directly, with what is already in place and the
   plan to close it. Raise it before the reader does [Job Selection, Truast]; no apology.
4. **Closing (Wir).** The next step in direct words, plus availability or notice period [HSG,
   Upreer]. Salary only per §5.

## 4. Never do

| Don't | Instead | Source |
|---|---|---|
| Stock openers: «Hiermit bewerbe ich mich…», «Ihr Stelleninserat hat mein Interesse geweckt», «Mit grossem Interesse habe ich…» | A concrete tie to the role (§3.1) | jobs.ch-17112, jobs.ch-8, Upreer, Truast, Job Selection |
| Hedging: «könnte», «hätte», «eventuell», «vielleicht», «Ich würde mich freuen, wenn…», «Ich hoffe auf…» | Indicative statements; a direct next step | jobs.ch-8, Truast, Job Selection |
| Self-ratings without evidence: «teamfähig, belastbar, hochmotiviert», «der perfekte Kandidat» | One episode that shows the trait | Upreer, Job Selection, Truast, jobs.ch-8 |
| Superlatives, exaggerated claims, flowery language | Plain facts and figures | IamExpat, Upreer |
| Retelling the CV | 2–3 selected points plus what the CV can't say | Upreer, IamExpat, Truast, HSG |
| One letter for many postings | One letter per posting | jobs.ch-8, Michael Page |
| «ß» | «ss» | Bundeskanzlei, Upreer |
| Salary when the posting doesn't ask; no salary when it does | §5 | Upreer |
| The employer's mission or slogan as the candidate's own motive | A Core Driver plus a verifiable fact about the employer (§6) | `grounding_and_truthfulness.md` |
| American register: "excited", "passionate", «leidenschaftlich», «ich brenne für» | Interest shown through precision | `tone_and_register.md` § Letters |
| Pleading: «Ich würde mich riesig über eine Chance freuen» | A direct next step | `tone_and_register.md` § Letters |
| Quoting references or Arbeitszeugnisse («laut meinem Zeugnis…») | Show the trait through an episode | `tone_and_register.md` rule 8 |
| Sole ownership of team results | Team wording («gemeinsam mit dem Team…») | Truast; `tone_and_register.md` rule 4 |

## 5. Salary

- State it only when the posting asks; then as annual gross, preferably a range [Upreer,
  jobs.ch-FAQ]. A requested figure that is missing makes the application look incomplete
  [Upreer].
- The figure comes from the strategy brief and market analysis, never from a guess.

## 6. Grounding

- Every fact — figure, technology, title, date, scope — traces to `docs/PERSONAL_PROFILE.md`;
  the rule and its two review modes are in `grounding_and_truthfulness.md`.
- Every motive — why this work, why now, what the candidate wants — traces to a Core Driver or
  Trade-off in the profile.
- **The bridge** (why this employer) is allowed in the letter, unlike in the CV's goal sentence.
  It must combine a driver with a **verifiable** fact about the employer: a line in the posting
  or a public page. The writer keeps the source; the reviewer checks it. An employer fact that
  cannot be verified is cut.
- An unbacked motive **blocks** a letter. (In the CV it is a High-priority weakness; in a letter
  motivation is the core content.)

## 7. Consistency with the CV

- Figures, titles and dates are identical to `resume_content.md` and to the Arbeitszeugnisse in
  the dossier; the reader holds them side by side.
- The letter's thesis (§8) is the CV's positioning: its title and profile summary.
- The letter adds, it does not repeat. A sentence that paraphrases a CV bullet without adding
  context — why it matters for this role, what it led to, what comes next — counts as repetition.

## 8. Roter Faden

The thread is checked, not felt:

1. **Thesis.** A reader can state the letter's argument in one sentence: the candidate fits this
   role because of <evidence> and wants it because of <driver and bridge>. If the thesis cannot be
   stated after one read, the letter fails.
2. **Every paragraph carries the thesis.** Removal test: if deleting a paragraph does not weaken
   the argument, the paragraph goes.
3. **Set-up and pay-off.** The opening sets the thesis up; the closing's next step pays it off.
4. **Same positioning as the CV** (§7).
5. **Transitions.** Each paragraph's link to the previous one is explicit or obvious; the letter is
   an argument, not a list of strengths.

## Contested — not adopted for experienced candidates

- "Show passion; say why you burn for the company" [ZHAW] — written for graduates; conflicts with
  evidence-first and with § Letters in `tone_and_register.md`.
- Name where the posting was found [berufsberatung.ch] — written for apprenticeship applications;
  the other sources treat it as filler.
- Closing with «…würde ich mich sehr freuen» [Job Selection] — conflicts with the no-hedging rule
  (jobs.ch-8, Truast).
- Handwritten letters [IamExpat] — not part of online application practice.

## Sources

Checked 2026-11-29.

- [ZHAW] ZHAW Career Services, *Anleitung Bewerbungsunterlagen* (university career service, for
  graduates): https://www.zhaw.ch/storage/hochschule/career-services/Dokumente/Anleitung_Bewerbungsunterlagen.pdf
- [HSG] HSG Career & Corporate Services, *Motivationsschreiben* (university career service, for
  students): https://hsgcareer.ch/motivationsschreiben/
- [jobs.ch-8] jobs.ch Job Coach, *So bitte nicht! – 8 Dinge, die du in einem Bewerbungsschreiben
  vermeiden solltest* (job portal, 2025): https://www.jobs.ch/de/job-coach/?p=5251
- [jobs.ch-17112] jobs.ch Job Coach, *Der verflixte erste Satz in der Bewerbung* (job portal; author
  a former HR lead, 2025): https://www.jobs.ch/de/job-coach/?p=17112
- [jobs.ch-FAQ] jobs.ch, *Antworten auf die häufigsten Fragen zum Thema Lebenslauf* (job portal,
  2024): https://www.jobs.ch/de/job-coach/wp-content/uploads/2024/06/faq-jobs.pdf
- [Upreer] Upreer, *Motivationsschreiben Schweiz* (CV-tool vendor): https://upreer.ch/de/anschreiben/
- [Truast] Truast, *Motivationsschreiben Schweiz: Aufbau, Tipps & Vorlagen* (template vendor):
  https://truast.ch/bewerbungstipps/motivationsschreiben/motivationsschreiben-schweiz-aufbau-tipps-vorlagen
- [Job Selection] Job Selection, *Motivationsschreiben Schweiz: kurz, konkret und überzeugend*
  (career-advice site with ads): https://job-selection.ch/motivationsschreiben-schweiz-so-wird-es-kurz-konkret-und-ueberzeugend/
- [IamExpat] IamExpat, *Cover letter in Switzerland* (expat portal, affiliate links):
  https://www.iamexpat.ch/career/finding-job-switzerland/swiss-cover-letter
- [Michael Page] Michael Page Schweiz, *Wie schreibe ich ein gutes Anschreiben?* (recruitment
  firm, 2020): https://www.michaelpage.ch/de/advice/karriere-tipps/jobs-und-offene-stellen-suchen/wie-schreibe-ich-ein-gutes-anschreiben
- [berufsberatung.ch] SDBB, *Bewerbungsbrief schreiben* (official career guidance, for
  apprenticeships): https://www.berufsberatung.ch/de/bewerbungsbrief-schreiben
- [Bundeskanzlei] *Leitfaden zur deutschen Rechtschreibung* §1.7 (ss instead of ß)
