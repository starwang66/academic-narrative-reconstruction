import sys, unittest, json, tempfile, subprocess, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'academic-narrative-reconstruction'
sys.path.insert(0,str(ROOT/'scripts'))
from analyze_style import analyze,split_sentences,units
from check_style import check

class TestStyle(unittest.TestCase):
    def test_zh_lengths(self):
        m=analyze(['甲乙丙。丁戊！'], 'zh')
        self.assertEqual(m['sentences'],2); self.assertEqual(m['mean'],2.5); self.assertEqual(m['total_units'],5)
        self.assertEqual(m['quantiles']['p25'],2.25)
    def test_zero_unknown(self):
        m=analyze(['因此甲。因此乙。'],'zh')
        by={x['text']:x for x in m['connectors']}
        self.assertEqual(by['因此']['count'],2); self.assertEqual(by['然而']['count'],0); self.assertEqual(by['然而']['preference'],'unknown')
    def test_english_decimal(self):
        m=analyze(['The coefficient is 0.25. However, e.g. this is uncertain.'],'en')
        self.assertEqual(m['sentences'],2)
    def test_blank(self):
        with self.assertRaises(ValueError): analyze(['   '])
    def test_disabled(self):
        self.assertFalse(check('禁止。',{'enabled':False})['enabled'])
    def test_confirmed_and_unconfirmed(self):
        p={'enabled':True,'language':'zh','expressions':[{'text':'然而','level':'forbid','confirmed':False},{'text':'首先','level':'occasional'},{'text':'因此','level':'forbid','confirmed':True,'source':'user feedback #1'}]}
        n=check('然而，首先考虑，因此得出。',p)['expression_notices']
        self.assertEqual({e['text']:e['severity'] for e in n},{'然而':'invalid-rule','首先':'soft','因此':'review-required'})
    def test_local_override(self):
        p={'enabled':True,'language':'zh','expressions':[{'text':'首先','level':'avoid','scope':'global'},{'text':'首先','level':'normal','scope':'introduction'}], 'sentence_length':{'soft_min':1,'soft_max':2},'section_overrides':{'introduction':{'sentence_length':{'soft_max':10}}}}
        self.assertFalse(check('首先分析。',p,'introduction')['expression_notices']); self.assertFalse(check('首先分析。',p,'introduction')['sentence_outliers']); self.assertTrue(check('首先分析。',p,'discussion')['sentence_outliers'])
    def test_unknown_no_notice(self):
        self.assertFalse(check('然而。',{'enabled':True,'expressions':[{'text':'然而','level':'unknown'}]})['expression_notices'])
    def test_invalid_bounds(self):
        with self.assertRaises(ValueError): check('甲。',{'enabled':True,'sentence_length':{'soft_min':10,'soft_max':2}})
    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'sample.txt'; a.write_text('研究发现，甲与乙相关。',encoding='utf8')
            out=subprocess.check_output([sys.executable,str(ROOT/'scripts/analyze_style.py'),str(a)])
            self.assertEqual(json.loads(out)['sentences'],1)
            out=subprocess.check_output([sys.executable,str(ROOT/'scripts/check_style.py'),str(a),str(ROOT/'assets/style-profile.json')])
            self.assertFalse(json.loads(out)['enabled'])
    def test_main_references(self):
        content=(ROOT/'SKILL.md').read_text(encoding='utf8')
        self.assertTrue(content.startswith('---\n'))
        self.assertIn('name: '+ROOT.name+'\n',content)
        self.assertLess(len(content.splitlines()),500)
        for ref in re.findall(r'\]\(((?:references|assets)/[^)]+)\)',content):
            self.assertTrue((ROOT/ref).is_file(),ref)
        for ref in re.findall(r'`(scripts/[^`]+\.py)`',content):
            self.assertTrue((ROOT/ref).is_file(),ref)

if __name__=='__main__': unittest.main(verbosity=2)
