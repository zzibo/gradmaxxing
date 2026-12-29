# Gradmaxxing

**Plan your NUS degree around the week you actually want.**

Gradmaxxing is a skill for Codex, Claude Code and Gemini CLI. Give it your degree requirements and priorities. Get one interactive report with course choices, alternative timetables, campus directions and a breakdown of what’s left to graduate.

[**Download the interactive demo**](https://github.com/zzibo/gradmaxxing/raw/refs/heads/main/docs/demo.html) · [Install](#install) · [Read the skill](SKILL.md)

[![Fictional dashboard with Monday and Friday classes, a campus map and an exam panel](docs/dashboard.png)](https://github.com/zzibo/gradmaxxing/raw/refs/heads/main/docs/demo.html)

## What if your first choice fills up?

Save the [demo HTML](https://github.com/zzibo/gradmaxxing/raw/refs/heads/main/docs/demo.html) and open it in a browser. No sign-in or installation required. All courses, times, room pins and credit totals in the demo are fictional.

1. **Select a class.** The map highlights its room. The panel below shows its time, prerequisites and exam.
2. **Open Compare.** Expand *First choice full?* and exclude the first tutorial. The two-day week disappears.
3. **Pick a backup.** Plan B keeps two weekdays free. Plan C replaces every tutorial and finishes Friday two hours earlier.
4. **Open Degree audit.** See why a proposed elective still needs confirmation even when the progress bar looks full.

## Install

Choose your assistant and run the matching command. If you already have a copy installed, back it up first.

**Codex or Gemini CLI**

```sh
git clone https://github.com/zzibo/gradmaxxing.git ~/.agents/skills/gradmaxxing
```

**Claude Code**

```sh
git clone https://github.com/zzibo/gradmaxxing.git ~/.claude/skills/gradmaxxing
```

Start a new session. Use `$gradmaxxing` in Codex, `/gradmaxxing` in Claude Code, or ask Gemini CLI to use Gradmaxxing by name.

## Try a prompt

| Goal | Ask Gradmaxxing |
| --- | --- |
| Choose a minor | “Can I add this minor without an extra semester? Show which courses overlap and which rules allow it.” |
| Protect work hours | “Keep Wednesday afternoons clear. Compare the shortest commute week with the shortest gaps. Include a backup for each tutorial.” |
| Compare workload | “Which electives teach practical skills? Compare projects and exams using recent reviews for the actual teaching team.” |
| Check graduation | “Reconcile my completed courses with my audit. Which requirements are still open, and what changes if I swap an elective?” |

For a timetable, start with your courses, term and fixed commitments. For graduation planning, add your admission cohort, degree, declared programmes and redacted records.

## How the checks work

- **Credits.** The [credit checker](references/credit-audit.md) matches individual completions to audit allocations. It counts a split credit once and flags mismatches even if the totals agree.
- **Schedules.** The [optimiser](scripts/optimize.py) ranks combinations by campus days and breaks, allowing time between different venues. It supports one weekly meeting per lecture and tutorial group. Check labs, linked classes, alternating weeks and vacancies separately.
- **Graduation.** The report separates completed requirements from proposed courses. Test the plan in [EduRec](https://myedurec.nus.edu.sg/) when What-If is available. If it fails, use the [troubleshooting guide](references/edurec-what-if.md). Only NUS can confirm eligibility.

**Keep student records private.** The Python tools run locally. Website access and data handling depend on your assistant. Use redacted files, keep generated reports outside this repository and never share credentials.

<details>
<summary><strong>Run the examples and tests</strong></summary>

Python 3.10+ with the standard library is enough. From the repository root run

```sh
python3 scripts/demo.py
python3 scripts/check_units.py examples/credits.json
python3 scripts/optimize.py examples/week.json
python3 -m unittest discover -s tests
```

Open the generated `demo.html` locally. The builder refuses to overwrite an existing file. See the [report data format](references/report-format.md) to adapt it. The smaller optimiser fixture uses fictional groups, so its generated timetable links illustrate the format only.

For contributions, use invented records and cite official cohort rules for policy changes. If you change the template, regenerate the published demo from `scripts/demo.py` and run the tests.

</details>

## Licence

[MIT](LICENSE) for original code and documentation. The template includes notices for Hairline, the bundled font and OpenStreetMap geometry. Gradmaxxing is an independent project unaffiliated with NUS.
