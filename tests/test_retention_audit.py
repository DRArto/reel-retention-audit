import unittest,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from retention_audit import audit,audit_path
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
        self.assertEqual([pathlib.Path(r["file"]).name for r in results],["good-script.txt","weak-script.txt"])
        self.assertGreater(results[0]["score"],results[1]["score"])
    def test_empty_and_bad_duration_rejected(self):
        with self.assertRaises(ValueError): audit("  ")
        with self.assertRaises(ValueError): audit("hello",0)
    def test_invalid_wps_rejected(self):
        with self.assertRaises(ValueError): audit("hello",30,0)
if __name__=="__main__": unittest.main()
