"""Build a self-contained example. All inputs are invented here."""
from pathlib import Path
import sys

if __package__:
    from .build_report import build
    from .optimize import options, ranking
else:
    from build_report import build
    from optimize import options, ranking


def course(code, title, topic, day, start, room, tutorials, exam):
    def lesson(kind, group, day, start, room):
        return dict(type=kind, group=str(group), day=day, start=start,
                    end=start + (120 if kind == "LEC" else 60), venue=room, weeks="1–12")

    return dict(code=code, title=title, topics=topic, units=4, hours=10,
                role="Sample course", url="https://nusmods.com/courses/",
                profs=["Example only"], prereqs=[], prereqText="None in this example",
                exam=exam, examMinutes=120, review="No reviews in this example.",
                lessons=[lesson("LEC", 1, day, start, room)] + [
                    lesson("TUT", i, *slot) for i, slot in enumerate(tutorials, 1)
                ])


def sample():
    courses = [
        course("X101", "Urban Ecology", "Map biodiversity across a city.",
               "Mon", 540, "Grove", [("Fri", 660, "Hall"), ("Tue", 720, "Hall")],
               "5 Dec · 09:00–11:00"),
        course("X202", "Visual Storytelling", "Design a short documentary.",
               "Fri", 780, "Studio", [("Mon", 720, "Hall"), ("Tue", 810, "Studio")],
               "7 Dec · 13:00–15:00"),
        course("X303", "Sound Design", "Record and mix field audio.",
               "Mon", 840, "Studio", [("Fri", 960, "Grove"), ("Wed", 660, "Grove")],
               "9 Dec · 09:00–11:00"),
    ]
    pool = sorted(options(courses, term=1), key=ranking)
    # Show contrasting schedules and a complete fallback for unavailable groups.
    plans = []
    for groups, name, reason in [
        ("111", "Two campus days", "Keep Tuesday through Thursday free."),
        ("221", "Lighter Fridays", "Move two tutorials to Tuesday and finish Friday at 17:00."),
        ("222", "Full backup", "Replace every tutorial and finish Friday at 15:00."),
    ]:
        plan = next(p for p in pool if ''.join(p['groups'][c['code']] for c in courses) == groups)
        plans.append(dict(plan, name=name, reason=reason, url="https://nusmods.com/"))

    profile = dict(
        heading="Semester 1", subtitle="Fictional example", degree="Sample degree",
        focus="Illustrative requirements", regdate="Practice only", asOf="Demo",
        auditLabel="Example audit", timeline=["Completed · 48", "Proposed · 12"],
        checks=[["Core", "28 → 32 / 32"], ["Major", "16 → 20 / 24"],
                ["Electives", "4 → 8 / 8", True]],
        actionTitle="Two things to check", actions=[
            ["4 major units left", "Find one more qualifying course."],
            ["Elective pending", "Check whether the proposed course counts."]],
        sources=[], auditNote="All credit values and courses are fictional.",
    )
    registration = dict(
        steps=[dict(label="CourseReg", date="Check dates",
                    body="Look up the official timetable for your cohort.",
                    url="https://www.nus.edu.sg/coursereg/")],
        snake=dict(example=[dict(code=c["code"]) for c in courses],
                   url="https://www.reddit.com/r/nus/comments/otspw1/"), sources=[])
    venues = {name: dict(lat=lat, lon=lon, room="Illustrative pin") for name, lat, lon in [
        ("Grove", 1.2951, 103.7726), ("Hall", 1.2938, 103.7732), ("Studio", 1.2947, 103.7749)]}
    return dict(courses=courses, plans=plans, profile=profile, registration=registration,
                venues=venues, counts=dict(total=8, threeDays=sum(p["days"] == 3 for p in pool),
                                           transferMinutes=20))


if __name__ == "__main__":
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "demo.html")
    with path.open("x", encoding="utf-8") as out:
        out.write(build(sample()))
    print(f"Open {path.resolve()} in a browser.")
