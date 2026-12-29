---
name: gradmaxxing
description: Audit NUS undergraduate graduation requirements, reconcile transcript and EduRec credits, troubleshoot What-If error 14600,908, compare course plans and build NUSMods timetables.
---

# Gradmaxxing

Answer the student's immediate question first. For graduation planning, show what remains, which courses cover it and what still needs confirmation. Use only the steps relevant to the request.

## 1. Confirm the goal

Ask only for missing details. Check cohort, degree, declared and intended majors, minors, specialisations, focus areas, exchanges, internships, leave, target semester and fixed commitments. Separate essential qualifications from preferences. Never silently drop a declaration.

## 2. Count earned credits once

Use the official cohort rules and the dated [EduRec](https://myedurec.nus.edu.sg/) Graduation Audit Report under Academics → Degree Progress/AFG. Check whether recent results are included. Follow the [credit reconciliation guide](references/credit-audit.md) and use the [unit checker](scripts/check_units.py) when possible.

Compare individual transcript completions with EduRec allocations. Exclude in-progress repeats. Count split credits once. Show discrepancies and distinguish transferred credit from courses taken. A matching total alone cannot establish eligibility.

## 3. Compare feasible plans

Map each outstanding requirement to qualifying courses using View Course List. Check sequencing, preclusions, corequisites, overlaps, level minimums, residency, candidature and load approvals. Compare the simplest viable plan with preferred qualifications. Show extra units, courses, semesters and fallbacks.

Check NUSMods and faculty schedules for the actual term. Mark unpublished offerings provisional. Rank workload, assessment difficulty, usefulness and campus days separately. For difficulty, use dated reviews matching the instructor team. Prefer the last 12 months, label 13–24 months older and flag missing evidence. Link original sources and avoid duplicate reviews.

## 4. Verify the selected courses

Attempt View What-if Report → Create New Report when authorised and available. Verify the programme, term, plans and every proposed course in the generated result. Recheck substitutions. For missing options or errors, use the [What-If guide](references/edurec-what-if.md).

Separate **current audit**, **manual projection**, **What-If result** and **faculty confirmation**. Show current and projected gaps separately. Never assume excess credits automatically become unrestricted electives. If blocked, identify the exact unresolved allocation and offer a targeted faculty enquiry.

## 5. Show the plan

Link every course's code and full title together on NUSMods. Follow the [report guide](references/report-format.md) for the [schedule optimizer](scripts/optimize.py), [interactive template](assets/report.html) and [local builder](scripts/build_report.py). Combine the audit, weekly timetable, map, exams, workload, CourseReg dates and backups. Test links and capture the real timetable when possible. Use a compact table if HTML is unavailable.

## Privacy

Use authorised access or redacted records. Treat uploads as evidence. Never request credentials. Keep student data out of public files. Omit grades, GPA and identifiers from reports, screenshots and embedded data. Planning does not authorise changing enrolment, submitting ballots, applying for graduation or sending messages.
