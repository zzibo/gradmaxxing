"""Build a private local Gradmaxxing dashboard from validated structured data."""
from pathlib import Path
import json,sys,re

def build(data):
    if re.search(r'(?i)\bgpa\b|grade.point.average|"\w*gpa\w*"\s*:|"(?:grades?|cap|cumulative_average_point)"\s*:',json.dumps(data)):
        raise ValueError('Remove grades and grade averages before rendering')
    template=(Path(__file__).resolve().parents[1]/'assets'/'report.html').read_text()
    courses=data['courses']
    if not courses or not data['plans']:
        raise ValueError('Need confirmed classes and schedule options')
    for c in courses:
        if not c['url'].startswith('https://nusmods.com/courses/'):
            raise ValueError('Missing NUSMods link')
        if {l['type'] for l in c['lessons']}!={'LEC','TUT'}:
            raise ValueError('Adapt the renderer for this class structure')
        for l in c['lessons']:
            if not 0<=l['start']<l['end']<=1440 or not isinstance(l['group'],str):
                raise ValueError('Invalid lesson time or group')
    for plan in data['plans']:
        selected=[]
        for c in courses:
            for t,g in [('TUT',plan['groups'][c['code']]),('LEC',plan.get('lectures',{}).get(c['code'],'1'))]:
                group=[l for l in c['lessons'] if l['type']==t and l['group']==g]
                if len(group)!=1: raise ValueError('Group must have one verified meeting')
                selected.extend(group)
        for i,a in enumerate(selected):
            for b in selected[:i]:
                gap=max(a['start']-b['end'],b['start']-a['end'])
                if a['day']==b['day'] and gap < (0 if a['venue']==b['venue'] else data['counts']['transferMinutes']):
                    raise ValueError('Conflict or insufficient transfer time')
    value=json.dumps(data,ensure_ascii=False,allow_nan=False,separators=(',',':')).replace('<',r'\u003c')
    return template.replace('id="data">{}</script>','id="data">'+value+'</script>')

if __name__=='__main__':
    if len(sys.argv)!=3: raise SystemExit('Usage: build_report.py input.json output.html')
    result=build(json.loads(Path(sys.argv[1]).read_text()))
    with Path(sys.argv[2]).open('x') as f:f.write(result)
