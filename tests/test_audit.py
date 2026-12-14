import io
import unittest
from audit import audit


def run_case(data, budget):
    return audit(io.StringIO("id,actual,predicted,confidence\n" + data), budget)


class AuditTests(unittest.TestCase):
    def test_tie_blocks_later_scores(self):
        data = "a,x,y,.4\nb,x,x,.40\nc,x,x,.9"
        self.assertEqual(run_case(data, 1)["review_ids"], [])

    def test_all_reviewed(self):
        self.assertIsNone(run_case("a,x,y,0", 2)["retained_error_rate"])

    def test_perfect(self):
        self.assertIsNone(run_case("a,x,x,1", 0)["error_capture"])

    def test_bad_inputs(self):
        for data in ["", "a,x,x,NaN", "a,x,x,1.1", "a,,y,.2", "a,x,y,bad", "a,x,x,0\na,x,y,1"]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                run_case(data, 1)

    def test_budget(self):
        with self.assertRaises(ValueError):
            run_case("a,x,x,0", -1)

    def test_example(self):
        with open("examples/tickets.csv") as stream:
            result = audit(stream, 3)
        self.assertEqual(result["review_ids"], ["T1", "T2"])
        self.assertEqual(result["retained_error_rate"], 1 / 3)
        self.assertEqual(result["error_capture"], 0.5)
