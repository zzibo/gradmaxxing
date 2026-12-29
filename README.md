# Gradmaxxing

An open-source skill for NUS students planning courses and checking graduation requirements. It turns cohort rules, course listings and a redacted degree audit into one local HTML report.

## What it helps you decide

| Question | What the report shows |
| --- | --- |
| What do I still need? | Outstanding requirements, credits counted once and allocations to confirm with your faculty |
| Which courses fit? | Prerequisites, workload, assessment formats and recent instructor reviews when available |
| Which timetable works? | Class and exam clashes, travel time, campus days and alternative groups |

Gradmaxxing distinguishes earned credit from projected credit. Check proposed courses in [EduRec](https://myedurec.nus.edu.sg/) using What-If where available. Only NUS can confirm eligibility. See [What-If troubleshooting](references/edurec-what-if.md) if the programme list is empty.

## Install

Choose the folder for your assistant. If you already have a copy there, back it up before replacing it.

**Codex or Gemini CLI**

```sh
git clone https://github.com/zzibo/gradmaxxing.git ~/.agents/skills/gradmaxxing
```

**Claude Code**

```sh
git clone https://github.com/zzibo/gradmaxxing.git ~/.claude/skills/gradmaxxing
```

Start a new session and invoke `$gradmaxxing` in Codex, `/gradmaxxing` in Claude Code, or ask Gemini CLI to use Gradmaxxing.

> Check my programme requirements against my completed courses. Show which requirements are still open, cite the relevant cohort rules and flag anything you cannot verify.

The skill asks for missing details. For timetable comparisons alone, you can skip academic records. Access to websites and local tools depends on your assistant.

## Try the tools offline

Run these commands from the repository root with Python 3.10 or later. The examples are fictional and require no account or third-party packages.

```sh
python3 scripts/check_units.py examples/credits.json
python3 scripts/optimize.py examples/week.json
python3 -m unittest discover -s tests
```

The [credit checker](references/credit-audit.md) reconciles individual entries with the audit total. The [timetable optimiser](references/report-format.md) checks transfer buffers and ranks available combinations. It supports one weekly meeting per lecture and tutorial group. Verify linked classes, labs, alternating weeks and live vacancies separately.

## Privacy and contributions

Keep personal files and generated reports outside the repository. The Python tools run locally. Anything you give an assistant is subject to its data settings. Never share credentials, transcripts or private reports in issues or pull requests.

Use fictional examples for tests and cite the applicable cohort policy when changing a graduation rule.

## Licence

[MIT](LICENSE) covers original code and documentation. The report template retains the notices for Hairline, the bundled font and OpenStreetMap geometry. This independent project is unaffiliated with NUS.
