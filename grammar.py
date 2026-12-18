"""P007 bounded rule-based agreement correction, not neural generation.
Only sentence-initial explicit pronoun + present auxiliary pairs are edited.
Unsupported clauses are preserved, never paraphrased or fact-checked.
"""
import re,json,argparse

RULES={'i':{'is':'am','are':'am','has':'have'},'he':{'are':'is','have':'has'},'she':{'are':'is','have':'has'},'it':{'are':'is','have':'has'},'we':{'is':'are','am':'are','has':'have'},'they':{'is':'are','am':'are','has':'have'},'you':{'is':'are','am':'are','has':'have'}}
PATTERN=re.compile(r'(^|[.!?]\s+)(I|He|She|It|We|They|You)(\s+)(is|are|am|has|have)\b',re.I)

def correct(text):
    if not isinstance(text,str) or len(text)>20000: raise ValueError('text <=20000 characters required')
    edits=[]
    for match in PATTERN.finditer(text):
        before=match.group(4); after=RULES[match.group(2).lower()].get(before.lower())
        if after:
            if before.isupper(): after=after.upper()
            elif before[0].isupper(): after=after.capitalize()
            edits.append({'start':match.start(4),'end':match.end(4),'before':before,'after':after,'rule':'explicit-pronoun-present-agreement'})
    output=text
    for edit in reversed(edits): output=output[:edit['start']]+edit['after']+output[edit['end']:]
    return {'text':output,'edits':edits,'scope':'Finite present auxiliary agreement only; facts/names/numbers untouched; unsupported constructions preserved.'}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('text');a=p.parse_args();print(json.dumps(correct(a.text),ensure_ascii=False,indent=2))
