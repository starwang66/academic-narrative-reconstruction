#!/usr/bin/env python3
"""Read cleaned UTF-8 prose; report descriptive style statistics, never infer preferences."""
import argparse
import collections
import json
import re
import statistics
import sys
import unicodedata
from pathlib import Path

CONNECTORS = {
    'zh': ['因此','因而','由此','据此','然而','但是','不过','同时','此外','进一步','首先','其次','最后','一方面','另一方面','相比之下','相较而言','换言之','具体而言','例如','研究发现','结果表明','这表明','值得注意的是','综上','总之','尽管','从而','进而'],
    'en': ['therefore','thus','however','nevertheless','moreover','furthermore','in addition','in contrast','by contrast','for example','for instance','accordingly','consequently','specifically','in particular','first','second','finally','although','whereas','the results indicate','we find','suggests that'],
}
PUNCTUATION = {'zh': '，、；：。！？（）—“”', 'en': ',;:.!?()—'}


def cleaned_prose(text):
    # Only light cleanup. Input must already exclude tables, formulas, headings, quotations, references.
    text = re.sub(r'\[(?:\d+[\s,，、;；\-–]*)+\]', '', text)
    return text.strip()


def split_sentences(text, lang):
    # Preserve common decimal points and a small set of English abbreviations.
    token = '\uE000'
    text = re.sub(r'(?<=\d)\.(?=\d)', token, text)
    if lang == 'en':
        text = re.sub(r'\b(?:e\.g\.|i\.e\.|et al\.|Dr\.|Mr\.|Mrs\.|Prof\.|Fig\.|Eq\.|U\.S\.)', lambda m: m.group().replace('.', token), text, flags=re.I)
        text = re.sub(r'\b[A-Z]\.(?=\s+[A-Z])', lambda m: m.group().replace('.', token), text)
    chunks = re.split(r'[。！？!?]+[”’"\)）]*|(?<!\.)\.+[”’"\)）]*(?=\s|$|[\u3400-\u9fff])|\n\s*\n', text)
    return [s.replace(token, '.').strip() for s in chunks if s.strip()]


def units(text, lang):
    if lang == 'zh':
        return sum(1 for c in text if not c.isspace() and unicodedata.category(c)[0] not in ('P','S','C'))
    return len(re.findall(r"[^\W_]+(?:[-’'][^\W_]+)*", text, flags=re.UNICODE))


def quantile(values, q):
    if not values:
        return None
    v = sorted(values)
    pos = (len(v)-1)*q
    lo = int(pos)
    hi = min(lo+1, len(v)-1)
    return round(v[lo]+(pos-lo)*(v[hi]-v[lo]), 2)


def count_expression(text, expr, lang):
    if lang == 'en':
        return len(re.findall(r'(?<!\w)'+re.escape(expr)+r'(?!\w)', text, flags=re.I))
    return text.count(expr)


def analyze(texts, lang='zh'):
    texts = [cleaned_prose(t) for t in texts]
    if not any(texts):
        raise ValueError('No usable prose: supply nonempty cleaned UTF-8 text.')
    lengths = [units(s, lang) for t in texts for s in split_sentences(t, lang)]
    lengths = [n for n in lengths if n > 0]
    if not lengths:
        raise ValueError('No countable sentences.')
    total = sum(units(t, lang) for t in texts)
    ranges = [(1,20),(21,30),(31,40),(41,50),(51,60),(61,None)] if lang=='zh' else [(1,10),(11,20),(21,30),(31,40),(41,50),(51,None)]
    counts = {f'{a}-{b}' if b is not None else f'{a}+': sum(n>=a and (b is None or n<=b) for n in lengths) for a,b in ranges}
    lexicon = []
    for expr in CONNECTORS[lang]:
        by_sample = [count_expression(t,expr,lang) for t in texts]
        n=sum(by_sample)
        lexicon.append({'text':expr,'count':n,'samples_with_occurrence':sum(x>0 for x in by_sample),'per_1000_units':round(n*1000/total,2),'preference':'unknown'})
    lexicon.sort(key=lambda x:(-x['count'],x['text']))
    marks={p:sum(t.count(p) for t in texts) for p in PUNCTUATION[lang]}
    return {'language':lang,'unit':'non-whitespace non-punctuation characters (excluding symbols and control characters)' if lang=='zh' else 'regex word tokens',
            'sample_count':len(texts),'total_units':total,'sentences':len(lengths),'mean':round(statistics.mean(lengths),2),'median':statistics.median(lengths),
            'quantiles':{f'p{int(q*100)}':quantile(lengths,q) for q in (.1,.25,.75,.9)},'min':min(lengths),'max':max(lengths),
            'distribution':{k:{'count':v,'percent':round(100*v/len(lengths),2)} for k,v in counts.items()},
            'connectors':lexicon,'punctuation_counts':marks,'punctuation_per_1000_units':{p:round(n*1000/total,2) for p,n in marks.items()},
            'warnings':(['Small sample: do not treat frequencies as stable preferences.'] if len(lengths)<30 else [])+['Heuristic sentence segmentation and literal connector matches; review context. Zero occurrences do not establish a prohibition.']}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('files',nargs='+',type=Path,help='Cleaned UTF-8 TXT/MD prose files of the same language and source type')
    p.add_argument('--lang',choices=['zh','en'],default='zh')
    a=p.parse_args()
    try:
        texts=[f.read_text(encoding='utf-8-sig') for f in a.files]
        result=analyze(texts,a.lang)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (OSError,UnicodeError,ValueError) as e:
        p.exit(2,f'Error: {e}\n')

if __name__=='__main__':
    main()
