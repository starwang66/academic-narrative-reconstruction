#!/usr/bin/env python3
"""Report style deviations; never modify a manuscript or certify semantic equivalence."""
import argparse
import json
from pathlib import Path
from analyze_style import analyze, cleaned_prose, split_sentences, units, count_expression

LEVELS={'prefer','normal','occasional','avoid','forbid','unknown'}


def check(text, profile, section='global'):
    if not isinstance(profile,dict):
        raise ValueError('Profile must be a JSON object')
    if profile.get('enabled') is not True:
        return {'enabled':False,'message':'Style profile disabled; no stylistic restrictions applied.'}
    lang=profile.get('language','zh')
    if lang not in ('zh','en'):
        raise ValueError('language must be zh or en')
    metrics=analyze([text],lang)
    text=cleaned_prose(text)
    bounds=dict(profile.get('sentence_length') or {})
    override=(profile.get('section_overrides') or {}).get(section,{})
    bounds.update(override.get('sentence_length') or {})
    lo,hi=bounds.get('soft_min'),bounds.get('soft_max')
    for n in (lo,hi):
        if n is not None and (type(n) is not int or n<1):
            raise ValueError('sentence_length limits must be positive integers or null')
    if lo is not None and hi is not None and lo>hi:
        raise ValueError('soft_min exceeds soft_max')
    outliers=[]
    for i,s in enumerate(split_sentences(text,lang),1):
        n=units(s,lang)
        if n and ((lo is not None and n<lo) or (hi is not None and n>hi)):
            outliers.append({'sentence':i,'units':n,'excerpt':s[:100],'severity':'soft'})
    notices=[]
    # Section-specific record supersedes the global record for the same expression.
    rules={}
    for e in profile.get('expressions',[]):
        if not isinstance(e,dict) or not isinstance(e.get('text'),str) or not e['text'].strip() or e.get('level') not in LEVELS:
            raise ValueError('Invalid expression entry: text and recognized level required')
        scope=e.get('scope','global')
        if scope not in ('global',section):
            continue
        key=e['text'].casefold() if lang=='en' else e['text']
        if key not in rules or scope==section:
            rules[key]=e
    for e in rules.values():
        term=e['text']; level=e['level']; n=count_expression(text,term,lang)
        if level=='forbid' and (e.get('confirmed') is not True or not str(e.get('source','')).strip()):
            notices.append({'text':term,'level':level,'count':n,'severity':'invalid-rule','message':'Explicit user confirmation and source required; do not enforce.'})
            continue
        if n and level in ('occasional','avoid','forbid'):
            notices.append({'text':term,'level':level,'count':n,'severity':'review-required' if level=='forbid' else 'soft','message':'Check context; necessary technical terms or quotations may be exceptions. No automatic deletion.'})
    return {'enabled':True,'profile_version':profile.get('version'),'section':section,'metrics':metrics,'sentence_soft_bounds':bounds,'sentence_outliers':outliers,'expression_notices':notices,'limitations':['Literal matches only; review quoted material, context, and necessary terminology.','No automatic semantic, causal-claim, citation, or syntactic verification. Manual/agent semantic review is required.']}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('draft',type=Path); p.add_argument('profile',type=Path); p.add_argument('--section',default='global')
    a=p.parse_args()
    try:
        result=check(a.draft.read_text(encoding='utf-8-sig'),json.loads(a.profile.read_text(encoding='utf-8-sig')),a.section)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (OSError,UnicodeError,ValueError,TypeError,AttributeError) as e:
        p.exit(2,f'Error: {e}\n')

if __name__=='__main__':
    main()
