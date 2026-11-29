# LaTeX Code Snippets Library
## Ready-to-Use Code Blocks for CV Development

**Purpose:** Copy-paste LaTeX snippets that follow the established design system  
**Version:** 1.0 | Date: 2025-10-16

---

## Complete Document Boilerplate

```latex
% !TEX TS-program = xelatex
% !TEX encoding = UTF-8 Unicode
%
% [Job-Specific Description]
% Date: YYYY-MM-DD
% Data source: docs/PERSONAL_PROFILE.md
% Target: [Company Name] - [Position Title]

\documentclass[11pt,a4paper,sans]{moderncv}

\moderncvstyle{fancy}                        % MANDATORY for multi-page support
\moderncvcolor{blue}                         % color options 'blue' (default), 'orange', 'green', 'red', 'purple', 'grey' and 'black'

\usepackage[style=iso]{datetime2}

% fonts, language
\usepackage[english]{babel}
% FontAwesome is loaded automatically by moderncv

% geometry, layout
\usepackage{graphicx}
\usepackage[a4paper]{geometry}
\usepackage{rotating}
\geometry{scale=0.88}
\setlength{\hintscolumnwidth}{3.5cm}
\recomputelengths

% custom colors
\definecolor{color0}{rgb}{0,0,0}% black
\definecolor{color1}{HTML}{39a7d0}% light blue
\definecolor{color2}{rgb}{0.3,0.3,0.3}% dark grey

\let\originalrecomputecvlengths\recomputecvlengths
\renewcommand*{\recomputecvlengths}{%
\originalrecomputecvlengths%
\setlength{\quotewidth}{0.7\textwidth}}

\renewcommand*{\sectionfont}{\fontsize{11}{13}\bfseries\upshape}

% ===============================
% PERSONAL DATA
% ===============================

\firstname{\textcolor{color2}{Firstname}}
\familyname{\textcolor{color2}{Lastname}}
\title{Job Title Goes Here}
\address{Musterstrasse 1}{8000 Zürich}
\phone[mobile]{+41~79~000~00~00}
\email{firstname.lastname@example.com}
\social[linkedin][linkedin.com/in/username]{linkedin.com/in/username}
\social[github][github.com/username]{github.com/username}
\extrainfo{Born: DD.MM.YYYY \\ Nationality: Swiss Citizen}

\photo[64pt][0.4pt]{photo.jpg}

%----------------------------------------------------------------------------------
%            CONTENT
%----------------------------------------------------------------------------------
\begin{document}

\makecvtitle

% Add sections here

\vspace{1em}
\begin{center}
\textit{\small Curious how this resume was built? Explore the system at \url{github.com/datarian/CV}}
\end{center}

\end{document}
```

---

## Professional Summary Section

All names and figures below are illustrative placeholders. Real content comes from
`docs/PERSONAL_PROFILE.md`; wording follows `docs/knowledge/tone_and_register.md`.

### ML Engineer Summary
```latex
\section{Professional Summary}
\cvitem{}{\textit{ML Engineer with 6+ years building and operating production ML systems: LLM-based document extraction on Kubernetes (GCP), measured against a reviewed reference dataset. German (native), English (C1).}}
```

### MLOps Summary
```latex
\section{Professional Summary}
\cvitem{}{\textit{MLOps Engineer with 6+ years running ML platforms in production: model serving, CI/CD and monitoring on Kubernetes at 99.9\% availability.}}
```

### Engineering Manager Summary
```latex
\section{Professional Summary}
\cvitem{}{\textit{Engineering lead with 8+ years in data and ML; led a team of 5 engineers through a platform migration while keeping production availability at 99.9\%.}}
```

---

## Technical Skills Section

### Full Technical Skills Block
```latex
\section{Technical Skills}

\cvitem{ML \& LLM}{PyTorch \textbullet{} scikit-learn \textbullet{} LLM APIs (Gemini, OpenAI) \textbullet{} Evaluation on reference datasets}

\cvitem{Backend \& APIs}{Python (FastAPI) \textbullet{} PostgreSQL \textbullet{} MongoDB \textbullet{} REST APIs}

\cvitem{MLOps \& Cloud}{Kubernetes \textbullet{} Docker \textbullet{} GitHub Actions \textbullet{} GCP, AWS \textbullet{} Datadog}

\cvitem{Leadership}{Mentoring \textbullet{} Code review \textbullet{} Onboarding}
```

### Infrastructure-Focused Skills
```latex
\section{Technical Skills}

\cvitem{MLOps Platform}{Kubernetes \textbullet{} Docker \textbullet{} MLflow \textbullet{} Apache Airflow}

\cvitem{Cloud Infrastructure}{GCP \textbullet{} AWS \textbullet{} Pub/Sub \textbullet{} Terraform}

\cvitem{Backend Development}{Python (FastAPI) \textbullet{} PostgreSQL \textbullet{} TimescaleDB}

\cvitem{DevOps \& Monitoring}{GitHub Actions \textbullet{} Datadog \textbullet{} Sentry}
```

---

## Professional Experience Entries

### Current Role (Detailed)
```latex
\cventry{since 01.2022}{Senior ML Engineer}{Company A AG}{Zürich}{}{%
One line of context: what the company does and the team you work in.
\begin{itemize}
\item Built and operate the document-extraction service (GCP, Kubernetes) for 500'000+ documents per month at 99.9\% availability
\item Set up the evaluation on a reviewed reference dataset of 5'000 documents; model releases are decided on it
\item Migrated model serving from Cloud Run to Kubernetes, cutting deployment time from 40 to 8 minutes
\end{itemize}}
```

### Current Role (Condensed)
```latex
\cventry{since 01.2022}{Senior ML Engineer}{Company A AG}{Zürich}{}{%
\begin{itemize}
\item Built and operate the document-extraction service for 500'000+ documents per month at 99.9\% availability
\item Set up the evaluation on a reviewed reference dataset of 5'000 documents
\end{itemize}}
```

### Previous Role
```latex
\cventry{09.2018 -- 12.2021}{Data Scientist}{Company B AG}{Bern}{}{%
\begin{itemize}
\item Built the ETL pipelines (Apache Airflow) for sensor data from 2'000+ devices
\item Developed forecasting models (scikit-learn), improving forecast accuracy by 12\%
\end{itemize}}
```

### Earlier Role
```latex
\cventry{02.2015 -- 08.2018}{Research Associate}{University of Applied Sciences X}{Winterthur}{}{%
Simulation software for an interdisciplinary research project (Java, R, PostgreSQL).}
```

### Early Career Role
```latex
\cventry{08.2010 -- 12.2014}{Software Engineer}{Company C AG}{Basel}{}{%
Linux server operations and PHP web development}
```

---

## Education Entries

### Master's Degree
```latex
\cventry{09.2016 -- 06.2018}{Master of Science in Data Science}{University of Example}{Grade: 5.3/6}{}{%
Time series analysis, Bayesian statistics. Master thesis (grade 5.5/6): demand forecasting}
```

### Bachelor's Degree
```latex
\cventry{09.2011 -- 02.2015}{Bachelor of Science in Computer Science}{University of Applied Sciences X}{Grade: 5.2/6}{}{%
Thesis: anomaly detection in sensor data}
```

### Apprenticeship
```latex
\cventry{08.2006 -- 07.2010}{Informatiker EFZ}{Company C AG}{Basel}{}{}
```

---

## Languages Section

### Full Language List
```latex
\section{Languages}
\cvitemwithcomment{German}{Native}{}
\cvitemwithcomment{English}{Fluent (C1)}{}
\cvitemwithcomment{French}{Intermediate (B1)}{}
```

### Condensed Version
```latex
\section{Languages}
\cvitem{}{German (Native) \textbullet{} English (C1) \textbullet{} French (B1)}
```

---

## Optional Sections

### Open Source Projects
```latex
\section{Open Source Projects}
\cvitem{}{Contributor to [project] (bug fixes, documentation) \textbullet{} Maintainer of [tool]}
```

### Technical Hobbies
```latex
\section{Technical Hobbies}
\cvitem{}{Electronics prototyping \textbullet{} Data visualization side projects}
```

### Sports & Wellness
```latex
\section{Sports \& Wellness}
\cvitem{}{Hiking \textbullet{} Sailing}
```

### Personal Attributes
```latex
\section{Personal}
\cvitem{}{[Two or three attributes the work references (Arbeitszeugnisse) actually state]}
```

---

## Page Management

### Force Page Break
```latex
\newpage
```

### Add Vertical Space
```latex
\vspace{0.5em}  % Small space
\vspace{1em}    % Medium space
\vspace{2em}    % Large space
```

### Footer with GitHub Link
```latex
\vspace{1em}
\begin{center}
\textit{\small Curious how this resume was built? Explore the system at \url{github.com/datarian/CV}}
\end{center}
```

---

## Special Formatting

### Emphasized Text (Italic)
```latex
\textit{This text is italicized}
```

### Bold Text
```latex
\textbf{This text is bold}
```

### Bullet Points in Text
```latex
Skill 1 \textbullet{} Skill 2 \textbullet{} Skill 3
```

### Percentage Sign
```latex
99.99\% uptime  % Note: backslash before %
```

### Plus Sign in Numbers
```latex
3M+ documents
100K+ requests
5+ years
```

---

## Common Date Formats

### Current Position
```latex
since 01.2022
```

### Date Range
```latex
09.2018 -- 12.2021
```

### Multi-Year Range
```latex
02.2015 -- 08.2018
```

---

## Bullet Point Best Practices

Illustrative figures; take real ones from the profile.

### Achievement with Metrics
```latex
\item Built and operate the document-extraction service for 500'000+ documents per month at 99.9\% availability
```

### Scale and Impact
```latex
\item Built an asynchronous processing pipeline (GCP Pub/Sub) for 100'000+ requests per day
```

### Leadership and Mentoring
```latex
\item Led the migration from Cloud Run to Kubernetes with two engineers, cutting deployment time from 40 to 8 minutes
```

### Infrastructure Optimization
```latex
\item Built the ETL pipelines (Apache Airflow) for TB-scale time-series data
```

### Technical Implementation
```latex
\item Moved model releases onto an evaluation against a reviewed reference dataset of 5'000 documents
```

---

## Color Usage

### Name with Custom Color
```latex
\firstname{\textcolor{color2}{Firstname}}
\familyname{\textcolor{color2}{Lastname}}
```

### Inline Color Change
```latex
\textcolor{color1}{This text is light blue}
\textcolor{color2}{This text is dark grey}
```

---

## Photo Configuration

### Standard Photo
```latex
\photo[64pt][0.4pt]{photo.jpg}
```

### Different Photo Sizes
```latex
\photo[72pt][0.4pt]{photo.jpg}  % Larger
\photo[56pt][0.4pt]{photo.jpg}  % Smaller
```

---

## Comment Blocks

### Section Comment
```latex
% ===============================
% SECTION NAME
% ===============================
```

### Inline Comment
```latex
% This is temporarily disabled
%\cventry{...}
```

### Multi-line Comment
```latex
%\section{Old Section}
%\cvitem{}{Content here}
%\cvitem{}{More content}
```

---

## Icons with FontAwesome

### Birthday
```latex
\extrainfo{\faBirthdayCake \enspace DD.MM.YYYY \\ \faGlobeEurope \enspace Swiss}
```

### Custom Icon Usage
```latex
\faEnvelope \enspace Email
\faPhone \enspace Phone
\faLinkedin \enspace LinkedIn
\faGithub \enspace GitHub
```

---

## Custom Geometry Adjustments

### Wider Content Area
```latex
\geometry{scale=0.90}  % 90% of page (10% margins)
```

### Narrower Hints Column
```latex
\setlength{\hintscolumnwidth}{3cm}
\recomputelengths
```

### Custom Quote Width
```latex
\setlength{\quotewidth}{0.8\textwidth}
```

---

## Compilation Commands

### Standard Compilation
```bash
xelatex CV_filename.tex
```

### Full Clean Compilation
```bash
xelatex CV_filename.tex && rm -f *.aux *.log *.out *.fls *.fdb_latexmk *.gz *.toc *.bbl *.blg
```

### Continuous Compilation (latexmk)
```bash
latexmk -xelatex -pvc CV_filename.tex
```

---

## Debugging Snippets

### Add Line Numbers (for debugging)
```latex
\usepackage{lineno}
\linenumbers
```

### Show Frame (for layout debugging)
```latex
\usepackage{showframe}
```

### Verbose Output
```latex
\errorcontextlines=999
```

---

## Quick Fixes

### Fix Photo Not Showing
```latex
% Use absolute path
\photo[64pt][0.4pt]{photo.jpg}

% Or ensure relative path is correct from compilation directory
\photo[64pt][0.4pt]{../resources/photo.jpg}
```

### Fix Compilation Error
```latex
% Always use fancy style (not casual!)
\moderncvstyle{fancy}  % CORRECT
% \moderncvstyle{casual}  % WRONG - causes errors on multi-page
```

### Fix Spacing Issues
```latex
% Recompute after geometry changes
\geometry{scale=0.88}
\setlength{\hintscolumnwidth}{3.5cm}
\recomputelengths  % IMPORTANT
```

---

## Template Selection Guide

### Choose ML Engineer Template When:
- Target role: ML Engineer, Data Scientist, AI Engineer
- Emphasis: Model development, algorithms, production systems
- Skills focus: LLM, ML frameworks, model optimization

### Choose MLOps Template When:
- Target role: MLOps Engineer, DevOps for ML, Platform Engineer
- Emphasis: Infrastructure, deployment, scalability, reliability
- Skills focus: Kubernetes, CI/CD, monitoring, cloud platforms

### Choose Engineering Manager Template When:
- Target role: Engineering Manager, Tech Lead, Team Lead
- Emphasis: Leadership, team building, strategic impact
- Skills focus: Mentoring, project management, cross-functional coordination

---

## Customization Workflow

1. **Copy base template:**
   ```bash
   cp resumes/templates/CV_template.tex \
      resumes/customized/YYYY_MM_DD_company_role/YYYY_MM_DD_company_role.tex
   ```

2. **Update header comment:**
   ```latex
   % Company Name - Position Title - Customized Resume
   % Date: YYYY-MM-DD
   % Target: Company Name - Position Details
   ```

3. **Customize title:**
   ```latex
   \title{Exact Job Title from Posting}
   ```

4. **Tailor professional summary:**
   - Match keywords from job posting
   - Emphasize relevant experience
   - Highlight specific technologies mentioned

5. **Reorder skills:**
   - Most relevant category first
   - Match job requirements order
   - Add/remove technologies as needed

6. **Adjust experience bullets:**
   - Emphasize relevant projects
   - Match achievement types to role
   - Quantify impact relevant to target

7. **Compile and review:**
   ```bash
   cd resumes/customized/YYYY_MM_DD_company_role/
   xelatex YYYY_MM_DD_company_role.tex
   ```

---

**Usage Tips:**
- Copy snippets directly into your .tex file
- Maintain consistent formatting across sections
- Always recompile after changes to verify output
- Use comments to track customizations
- Test different zoom levels in PDF viewer

---

**For full design rationale, see:** `CV_STYLE_GUIDE.md`  
**For quick reference, see:** `VISUAL_DESIGN_REFERENCE.md`
