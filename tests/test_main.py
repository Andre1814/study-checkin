import unittest
from main import compute_stats


class TestComputeStats(unittest.TestCase):
    def test_empty(self):
        result = compute_stats([],60)
        self.assertEqual(result["total_days"],0)
        self.assertEqual(result["total_records"],0)
        self.assertEqual(result["total_minutes"],0)
        self.assertEqual(result["average_per_day"],0)
        self.assertEqual(result["pass_days"],0)
        self.assertEqual(result["per_subject"],{})

    def test_one_day_reches_goal(self):
        records = [{"date":"2026-12-11","subject":"数学分析","minutes": 20},
        {"date":"2026-12-12","subject":"高等代数","minutes": 60}]
        result = compute_stats(records,60)
        self.assertEqual(result["total_days"],2)
        self.assertEqual(result["total_records"],2)
        self.assertEqual(result["total_minutes"],80)
        self.assertEqual(result["average_per_day"],40)
        self.assertEqual(result["pass_days"],1)
        self.assertEqual(result["per_subject"],{"数学分析":20,"高等代数": 60})

    def test_same_day_records(self):
        records = [{"date": "2026-12-11", "subject": "数学分析", "minutes": 20},{"date": "2026-12-11", "subject": "高等代数", "minutes": 50},]
        result = compute_stats(records, 60)
        self.assertEqual(result["total_days"], 1)
        self.assertEqual(result["total_records"], 2)
        self.assertEqual(result["total_minutes"], 70)
        self.assertEqual(result["pass_days"], 1)
        self.assertEqual(result["average_per_day"], 70)
        self.assertEqual(result["per_subject"], {"数学分析": 20, "高等代数": 50})


if __name__ == "__main__":
    unittest. main()