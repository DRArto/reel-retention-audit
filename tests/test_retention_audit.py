import unittest,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from retention_audit import audit,audit_path,count_hindi_signals
class T(unittest.TestCase):
    def test_good_beats_weak(self):
        root=pathlib.Path(__file__).parents[1]/"examples"
        self.assertGreater(audit(open(root/"good-script.txt").read())[0],audit(open(root/"weak-script.txt").read())[0])
    def test_score_bounds(self):
        s,_=audit("hello"); self.assertTrue(0<=s<=100)
    def test_slower_wps_estimates_longer(self):
        text=" ".join(["word"]*50)
        _,fast=audit(text,30,2.5); _,slow=audit(text,30,2.0)
        self.assertIn("~20s",fast[1]); self.assertIn("~25s",slow[1])
    def test_batch_folder_sorted(self):
        root=pathlib.Path(__file__).parents[1]/"examples"
        results=audit_path(root)
        names = [pathlib.Path(r["file"]).name for r in results]
        self.assertEqual(names, ["good-script.txt", "hindi-script.txt", "weak-script.txt"])
        scores = {name: result["score"] for name, result in zip(names, results)}
        self.assertGreater(scores["good-script.txt"], scores["weak-script.txt"])
    def test_empty_and_bad_duration_rejected(self):
        with self.assertRaises(ValueError): audit("  ")
        with self.assertRaises(ValueError): audit("hello",0)
    def test_invalid_wps_rejected(self):
        with self.assertRaises(ValueError): audit("hello",30,0)

    def test_hindi_example_beats_weak_script(self):
        root = pathlib.Path(__file__).parents[1] / "examples"
        script = (root / "hindi-script.txt").read_text(encoding="utf-8")
        weak = "आज हम कागज़ के बारे में बात करेंगे।"
        score, notes = audit(script, duration=30, wps=2)
        self.assertGreater(score, audit(weak, duration=30, wps=2)[0])
        self.assertIn("Hook: strong opening signal", notes)
        self.assertIn("Curiosity: gaps/twists present", notes)

    def test_hindi_signals_with_punctuation(self):
        baseline = audit("कागज़ का पुल।")[0]
        self.assertEqual(audit("कभी सोचा।")[0], baseline + 25)
        self.assertEqual(audit("कागज़ का पुल।\nक्यों।लेकिन, आगे देखिए।")[0], baseline + 15)

    def test_hindi_signals_are_whole_words(self):
        self.assertEqual(audit("सच्चाई जानिए क्योंकि कहानी लंबी है।")[0], audit("एक कहानी।")[0])

    def test_extended_hindi_signals(self):
        self.assertEqual(count_hindi_signals("रुको, सोचो — असली सच हमेशा झूठ से बड़ा होता है।"), 6)
        self.assertEqual(count_hindi_signals("रुकावट सोचनीय है।"), 0)

if __name__=="__main__": unittest.main()
