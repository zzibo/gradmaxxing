"""Enumerate potential NUSMods lecture and tutorial schedules using only the Python standard library.

Reusable with any matching schedule JSON where each lecture/tutorial group meets once
per week on contiguous teaching weeks. Reject unsupported shapes. Verify group links,
fixed commitments, seat availability and actual transfer times separately.
"""
from itertools import product
from collections import defaultdict
import json, sys

def options(courses, min_transfer=20, blocked=(), term=2):
    """Yield schedules and full-week gap metrics. blocked accepts (code,type,group) tuples."""
    if term not in (1, 2, 3, 4) or min_transfer < 0:
        raise ValueError('Check term and transfer minutes')
    bins = defaultdict(list)
    for c in courses:
        if {l['type'] for l in c['lessons']} != {'LEC', 'TUT'}:
            raise ValueError('Expected lectures and tutorials only')
        for l in c['lessons']:
            bins[(c['code'], l['type'])].append(l)
    for k, ls in bins.items():
        if len(set(l['group'] for l in ls)) != len(ls):
            raise ValueError("Multiple meetings per group need linked handling")
        bins[k] = [l for l in ls if (*k, l['group']) not in blocked]
    for picked in product(*bins.values()):
        byday = defaultdict(list)
        links = defaultdict(list)
        groups, lectures = {}, {}
        for (course,t), l in zip(bins,picked):
            byday[l['day']].append(l)
            links[course].append(t+':'+l['group'])
            if t=='TUT':
                groups[course]=l['group']
            else:
                lectures[course]=l['group']
        gaps = []
        feasible = True
        for day, ls in byday.items():
            ls.sort(key=lambda l: l['start'])
            for x,y in zip(ls,ls[1:]):
                dt = y['start']-x['end']
                if dt < (min_transfer if x['venue']!=y['venue'] else 0):
                    feasible = False
                    break
                gaps.append(dt)
        if feasible:
            url = f'https://nusmods.com/timetable/sem-{term}/share?'+'&'.join(c+'='+','.join(sorted(links[c])) for c in sorted(links))
            yield dict(groups=groups,lectures=lectures,url=url,days=len(byday),gap=sum(gaps),longestGap=max(gaps,default=0),shortestGap=min(gaps,default=0))

def ranking(plan):
    return plan['days'], plan['gap'], plan['longestGap'], -plan['shortestGap'], plan['url']

def recommend(courses, min_transfer=20, blocked=(), term=2):
    pool=sorted(options(courses,min_transfer,blocked,term),key=ranking)
    if not pool:
        return []
    best=pool[0]
    alts=[best]
    for code in best['groups']:
        candidate=next((p for p in pool if p['groups'][code]!=best['groups'][code] and p not in alts),None)
        if candidate:
            alts.append(candidate)
    full_backups = [best]
    for _ in range(2):
        candidate=next((p for p in pool if all(p['groups'][code] not in {q['groups'][code] for q in full_backups} for code in best['groups']) and p not in alts),None)
        if candidate:
            alts.append(candidate)
            full_backups.append(candidate)
    return alts

if __name__=='__main__':
    with open(sys.argv[1]) as f:
        data=json.load(f)
    print(json.dumps(recommend(data['courses'], data['counts']['transferMinutes'], term=data['term']),indent=2))
