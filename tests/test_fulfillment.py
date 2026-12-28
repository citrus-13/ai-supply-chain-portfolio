import sys, tempfile, unittest, json, csv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from fulfillment import generate,validate,split,fit,probability,evaluate,explain,follow_up
from report import generate_report

class TestFulfillment(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=generate();cls.train,cls.test=split(cls.rows);cls.weights=fit(cls.train);cls.scores=[probability(r,cls.weights) for r in cls.test]
    def test_seed(self): self.assertEqual(self.rows,generate())
    def test_quality(self): validate(self.rows)
    def test_split(self):
        self.assertEqual((len(self.train),len(self.test)),(360,120));self.assertFalse(set(self.train)&set(self.test))
    def test_no_outcome_leakage(self):
        from dataclasses import replace
        r=self.test[0];self.assertEqual(r.features(),replace(r,actual_late=1-r.actual_late).features())
    def test_probability(self): self.assertTrue(all(0<s<1 for s in self.scores))
    def test_reconciliation(self):
        v=evaluate(self.test,self.scores);self.assertEqual(v['tp']+v['tn']+v['fp']+v['fn'],120);self.assertEqual(v['observed_late'],sum(r.actual_late for r in self.test))
    def test_threshold(self):
        low=evaluate(self.test,self.scores,.35);high=evaluate(self.test,self.scores,.7);self.assertGreater(low['flagged'],high['flagged']);self.assertGreaterEqual(low['recall'],high['recall'])
    def test_explanation_and_recommendation(self): self.assertTrue(all(len(explain(r,self.weights))<=2 and len(follow_up(r))>10 for r in self.test))
    def test_reports(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);result=generate_report(root);self.assertEqual(result['held_out_rows'],120);self.assertEqual(json.loads((root/'metrics.json').read_text())['dataset'],'synthetic');self.assertEqual(len(list(csv.DictReader((root/'scored_holdout.csv').read_text().splitlines()))),120);self.assertIn('Synthetic simulation only',(root/'evaluation.md').read_text());self.assertEqual(sum(int(r['shipments']) for r in csv.DictReader((root/'operational_kpis.csv').read_text().splitlines())),480);self.assertTrue((root/'thresholds.svg').exists())
if __name__=='__main__':unittest.main()
