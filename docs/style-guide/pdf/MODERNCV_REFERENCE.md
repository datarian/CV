# moderncv Technical Reference

Commands, rules and troubleshooting for the `moderncv` class. `resumes/templates/CV_template.tex`
is the source of truth for the preamble; design values (fonts, colours, margins) are in
[CV_STYLE_GUIDE.md](CV_STYLE_GUIDE.md) and copy-paste blocks in
[LATEX_CODE_SNIPPETS.md](LATEX_CODE_SNIPPETS.md).

## Rules for this repository

1. **Style `fancy`, always.** `casual` breaks multi-page CVs with "Unbalanced output routine"
   errors. Never use `casual`, `classic`, `banking`, `oldstyle` or `contemporary`.
2. **`\cventry` takes exactly 6 arguments.** The 5th (grade) stays, even when empty:
   ```latex
   \cventry{dates}{title}{company}{location}{}{description}
   ```
3. **Compile with XeLaTeX, never pdflatex.** Use the scripts, which also clean up:
   ```bash
   python3 skills/resume-render-pdf/scripts/validate_latex.py <file>.tex
   bash skills/resume-render-pdf/scripts/compile_resume.sh <file>.tex
   ```

## Preamble

Order matters: class, style, colour, other packages, then lengths and colour overrides.

```latex
\documentclass[10pt,a4paper,sans]{moderncv}
\moderncvstyle{fancy}
\moderncvcolor{black}

\usepackage[english]{babel}       % ngerman for German CVs
\usepackage[a4paper]{geometry}
\setlength{\hintscolumnwidth}{3.5cm}
\recomputelengths                 % after every change to a length

\definecolor{color1}{HTML}{39a7d0}
\colorlet{sectioncolor}{color1}   % the style copied the old colour, so link it again
```

- **Class options:** `10pt`, `11pt`, `12pt`; `a4paper`; `sans` or `roman`; `draft` marks overfull lines.
- **Colour schemes:** `black`, `blue`, `burgundy`, `cerulean`, `green`, `grey`, `orange`, `purple`, `red`.
- **Encoding:** XeLaTeX reads UTF-8 directly. Do not load `inputenc` or `fontenc`.
- **Icons:** moderncv loads FontAwesome itself (`\faPhone`, `\faGithub`, `\faGlobe`, ...).
- The template patches the column type and `\cventry`; its comments explain why. Keep them.

## Commands

### Personal information

```latex
\firstname{Jane}
\familyname{Doe}
\title{Job Title}
\address{Street 1}{8000 Zurich}
\phone[mobile]{+41 XX XXX XX XX}
\email{jane.doe@example.com}
\homepage{www.example.com}
\social[linkedin]{username}
\social[github]{username}
\extrainfo{Extra line}
\photo[64pt][0.4pt]{../../../resources/photo.jpg}
```

### Content

```latex
\makecvtitle                                    % first line after \begin{document}
\section{Experience}
\cventry{2020--present}{Title}{Company}{City}{}{Description}
\cvitem{Category}{Text}
\cvdoubleitem{Category 1}{Text 1}{Category 2}{Text 2}
\cvlistitem{Bullet}
\cvlistdoubleitem{Bullet 1}{Bullet 2}
\cvlanguage{German}{C2}{Comment}
```

### Page breaks

`\newpage` forces a break. To keep a heading with its first entry, put `\nopagebreak` between them.

### Timeline bars (optional)

`moderntimeline` draws a bar in the date column. The template does not load it.

```latex
\usepackage[firstyear=2015,lastyear=2026]{moderntimeline}
\tlcventry{2020}{0}{Title}{Company}{City}{}{Description}          % end year 0 = present
\tllabelcventry{2016}{2020}{2016--2020}{Title}{Company}{City}{}{Description}
```

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `Unbalanced output routine` | Style is `casual`. Switch to `fancy`. |
| `Argument of \cventry has an extra }`, or text swallowed into the entry | An argument is missing. Add the empty 5th one. |
| `The fontspec package requires either XeTeX or LuaTeX` | Compiled with pdflatex. Use XeLaTeX. |
| `Font ... not found` | The font is not installed. Check with `fc-list`, install it, or drop the font line. |
| `Unable to load picture` | `\photo` is relative to the `.tex` file's folder: `../../../resources/<file>`. |
| `Overfull \hbox` | Text is too wide. Shorten it, widen `\hintscolumnwidth`, or add `\hyphenation{...}`. |
| New column width has no effect | Call `\recomputelengths` after changing it. |
| Section headings keep the old colour | Add `\colorlet{sectioncolor}{color1}` after redefining `color1`. |
| Compilation hangs | Delete the auxiliary files and recompile; then look for a package conflict. |

Package version and updates: `tlmgr info moderncv`, `tlmgr update moderncv`.

Sources: <https://github.com/moderncv/moderncv>, <https://ctan.org/pkg/moderncv>,
<https://ctan.org/pkg/moderntimeline>
