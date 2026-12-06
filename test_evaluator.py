import json, unittest
from pathlib import Path
from evaluator import evaluate
P = json.loads(Path(__file__).with_name('policy.json').read_text())
class Tests(unittest.TestCase):
    def test_missing_is_not_pass(self):
        self.assertEqual(evaluate(P, {'domain':'image'})['decision'], 'INCOMPLETE')
    def test_unsupported_pass(self):
        r=evaluate(P, {'domain':'software','observations':{'build':{'status':'PASS'}}})
        self.assertEqual(next(x for x in r['checks'] if x['id']=='build')['status'],'NOT RUN')
    def test_override(self):
        r=evaluate(P, {'domain':'image','overrides':[{'id':'realism','instruction':'Surreal illustration'}]})
        self.assertEqual(next(x for x in r['checks'] if x['id']=='realism')['criterion'],'Surreal illustration')
    def test_failure(self):
        self.assertEqual(evaluate(P, {'domain':'software','observations':{'build':{'status':'FAIL','evidence':'Exit code 1'}}})['decision'],'FAIL')
    def test_pass(self):
        o={r['id']:{'status':'PASS','evidence':'Synthetic test fixture','score':5} for r in P['domains']['music']}
        r=evaluate(P, {'domain':'music','observations':o})
        self.assertEqual((r['decision'],r['weighted_score_out_of_100'],r['score_coverage']),('PASS',100,1))
    def test_add_requirement(self):
        r=evaluate(P, {'domain':'software','overrides':[{'id':'fullscreen','instruction':'Must support fullscreen'}]})
        self.assertTrue(any(x['id']=='fullscreen' and x['status']=='NOT RUN' for x in r['checks']))
if __name__=='__main__': unittest.main()
