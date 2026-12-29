# Gradmaxxing · timetable and campus view

Use one neutral, standalone HTML document. Start from assets/report.html. Never send transcript data to asset or review tools. Use scripts/build_report.py with a private JSON file and a private output path. Keep the packaged template blank. Do not install a student-specific report as a skill.

## Timetable and registration

Use the target academic year in the public NUSMods endpoints `https://api.nusmods.com/v2/{year}/moduleInfo.json` and `https://api.nusmods.com/v2/{year}/modules/{code}.json`. Check teaching weeks, linked groups, travel time, commitments and exams in Singapore time. Verify offerings and instructor assignments with the faculty. For compatible inputs run `python3 scripts/optimize.py input.json` with top-level integer `term` and `counts.transferMinutes`. Check the returned links against actual class groups. Preserve saved timetables. Offer single substitutions and full backups where feasible.

Check current [CourseReg dates and rules](https://www.nus.edu.sg/coursereg/). Separate course selection from tutorial balloting. If useful, explain [snake ranking](https://www.reddit.com/r/nus/comments/otspw1/) as a student suggestion. List one verified first choice per course, then compatible backups in reverse order. Avoid promises of priority or availability.

## Presentation

Build with `python3 scripts/build_report.py input.json new-output.html`. Lead the audit with unresolved conditions. Use rounded horizontal bars, slate for earned units, muted blue for plans and amber for unconfirmed allocations. Include exact values. Avoid green. Use highlighted links with arrow icons and no underlines. Keep codes and titles together. Compact grid blocks reveal full linked names on selection.

Display a horizontal week next to the map. Connect class selection to time, venue, floor, lecturer, prerequisites and exam. Include workload, semester timeline, alternatives, registration dates and provisional future courses. Keep all information in one artifact.

## Data contract

Supply a JSON object with courses, plans, counts, registration and profile. Arrays should be nonempty where used. Generate a separate data block for each published term. For multiple published terms put the generated views in a single document with clearly labelled term navigation. Never fabricate future sessions.

- **courses** contains code, title, url (NUSMods HTTPS), units (number), role, hours (nominal weekly hours including private study), profs (names), topics, review, reviewUrl, prereqs (array of linked code, title, url), prereqText (explain compulsory vs alternatives), exam (weekday and date, middle dot, Singapore time range), examMinutes, and lessons. Distinguish unpublished from no exam. For a course without a timed exam omit the duration in the renderer.
- **lessons** are objects with day (Mon to Sun), type (LEC or TUT), group (string preserving leading zeros), start and end (minutes after midnight), venue (exact code), weeks (human-readable range). Supply every eligible choice. Include no groups the student cannot attend.
- **plans** are ranked objects with name, reason, groups (course code to tutorial group string), lectures (course code to lecture group string, defaults to 1), url (HTTPS NUSMods share link), days (number), gap and longestGap (minutes). Include the best plan, single substitutions and two complete replacements if possible. Verify tutorial and lecture groups against live data for each share link. Treat any seat as unconfirmed.
- **counts** gives total combinations, threeDays (number of three-day options) and transferMinutes. Explicitly state travel buffers as assumptions. The included Python optimizer is for one fixed lecture and one single-meeting tutorial per course, contiguous weeks and no cross-group constraints. It conservatively treats meetings as weekly. Check exams separately. For labs, lectures with multiple meetings, linked classes, rotating weeks, blocked times, variable lectures or multiple campuses adapt the solver AND presentation before using it. Do not silently drop meetings.
- **registration** contains steps with label, date, body, url and sources with name, url. snake.url is a student source. snake.example starts with each scheduled course code once as objects with a code field, in order of tutorial scarcity. Suggested ranking covers one group per course then reverse order of conflict-free fallbacks. Generate only when relevant. Review all mixes for feasibility, including travel. Snake ranking is an informal 2021 student suggestion, never an official course bidding tactic. Recheck NUS published dates, priorities, rules and current limits each term.
- **profile** contains heading, subtitle, trip, regdate, asOf, timeline (strings), degree, focus, auditLabel, checks (pairs of requirement name and progress), warning, sources (pairs of HTTPS URL and label) and next with label, summary, courses (linked code, title, url and role). Omit empty future sections. Optional image is the actual NUSMods screenshot for plan A as a PNG/JPEG data URL. Keep caveats about unmatched electives, unknown offerings and minimum load waivers visible.

For the audit, supply profile.actionTitle and profile.actions as a heading and a list of [short action, explanation] pairs covering every outstanding condition. Otherwise the warning is shown. Use "earned → projected / target" or "earned / target · note" for check values and "period · units" for timeline entries, earned first. Other check formats display as text. Do not add overlapping requirement bars together.

## Map and attribution

The included offline map is a local excerpt of Kent Ridge with no built-in room pins, not a complete campus survey. The venue layer uses [NUSMods reference pins](https://github.com/nusmodifications/nusmods/blob/master/website/src/data/venues.json). Use only verified building, floor and room data. Pins are approximate. For other venues, obtain the correct NUSMods positions and extend the map coverage and bounds before promising location support. Otherwise provide venue links and explicitly mark unsupported locations. Preserve the attribution and indicate illustrative heights.

For each private report, supply an optional top-level `venues` object keyed by exact lesson venue. Each entry needs verified numeric `lat` and `lon`, a `room` label and an integer `floor` or null. Optional `offset` is a pair of pixel offsets for the label. Missing and out-of-bounds pins fall back to venue links. Keep these details in local input only.

Building and road geometry © OpenStreetMap contributors, [ODbL 1.0](https://www.openstreetmap.org/copyright). The adapted geometry is in the template as the footways, streets and buildings arrays under the same license. [Geographic extent and source](https://api.openstreetmap.org/api/0.6/map.json?bbox=103.7670,1.2922,103.7769,1.3009).

## Acceptance

Check all selectable plans, excluded tutorials, walking buffers, cross-course conflicts, exam timings and registration dates. Test hover, tap, keyboard selection, shared pins, zoom, reset and a narrow display. Capture a screenshot of the final HTML and embed the real NUSMods schedule if available. Use the linked full name under the grid for compact timetable blocks. Keep the result a manual projection unless the exact proposed courses appear in a completed simulation.

The template embeds adapted projection, pointer and spring code from [Hairline 0.5.1](https://github.com/lucasmarkes/hairline) and Geist. Preserve both inline licenses. Match muted course colors across the timetable, selection and map. Respect reduced motion. Inspect embedded screenshots separately for private details before building.

If proposed allocation is conditional, set the third element of that check to true. It renders the proposed increment in amber. Use profile.auditNote to explain overlaps. Reconcile earned and proposed credits to the overall minimum, distinguishing current gaps from projected gaps.
