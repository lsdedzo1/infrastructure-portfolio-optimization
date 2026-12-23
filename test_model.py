import unittest
from model import Project, PROJECTS, optimize

class TestPortfolio(unittest.TestCase):
    def test_feasibility(self):
        for b in (0,500,1000,2000):
            for obj in ("worst","mean"):
                r=optimize(PROJECTS,b,obj,4)
                self.assertLessEqual(r["cost"],b)
                self.assertLessEqual(len(r["projects"]),4)
    def test_known_optimum(self):
        p=(Project("A",1,(10,0)),Project("B",1,(4,4)))
        self.assertEqual(optimize(p,1,"mean")["projects"],("A",))
        self.assertEqual(optimize(p,1,"worst")["projects"],("B",))
    def test_budget_monotonicity(self):
        scores=[optimize(PROJECTS,b)["worst"] for b in range(0,3001,100)]
        self.assertEqual(scores,sorted(scores))

if __name__=="__main__": unittest.main()
