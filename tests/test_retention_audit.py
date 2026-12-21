import unittest,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from retention_audit import audit
class T(unittest.TestCase):
    def test_good_beats_weak(self):
        root=pathlib.Path(__file__).parents[1]/"examples"
        self.assertGreater(audit(open(root/"good-script.txt").read())[0],audit(open(root/"weak-script.txt").read())[0])
    def test_score_bounds(self):
        s,_=audit("hello"); self.assertTrue(0<=s<=100)
if __name__=="__main__": unittest.main()
