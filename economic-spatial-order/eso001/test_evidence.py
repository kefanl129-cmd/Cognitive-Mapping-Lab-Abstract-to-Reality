import unittest
from evidence import PATH, retrieve, check

class TestPath(unittest.TestCase):
    def setUp(self):
        self.scope = dict(poi="模拟店", origin="校门", entrance="东门",
                          slot="2026-12-21T12:00+08:00")
        self.rows = [dict(self.scope, kind=k, value=v, verified=True, source="模拟")
                     for k, v in zip(PATH, [20, 11, 4, True, 6])]

    def result(self, budget=4096):
        return check(retrieve(self.rows, **self.scope, budget=budget))

    def test_timeout(self):
        self.assertEqual(self.result(), dict(minutes=21, feasible=False))

    def test_boundary(self):
        self.rows[-1]["value"] = 5
        self.assertTrue(self.result()["feasible"])

    def test_mixed_path(self):
        self.rows[1]["entrance"] = "西门"
        self.assertEqual(self.result(), dict(status="缺证据", field="walk"))

    def test_conflict(self):
        self.rows.append(dict(self.rows[-1], value=1))
        self.assertEqual(self.result()["status"], "来源冲突")

    def test_budget(self):
        self.assertEqual(self.result(20)["status"], "预算不足")

    def test_closed(self):
        self.rows[-1]["value"] = 0
        self.rows[3]["value"] = False
        self.assertFalse(self.result()["feasible"])
