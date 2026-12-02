import unittest
from recirq_qpu import cirq_statements, qaoa_maxcut, quantumlib_metadata, xeb_collision


class ReCirqAdapterTests(unittest.TestCase):
    def test_recirq_experiments(self) -> None:
        repo = quantumlib_metadata()["structuredContent"]["repositories"][0]
        self.assertEqual(repo["name"], "ReCirq")
        self.assertTrue(repo["sealed"])
        qaoa = qaoa_maxcut(4)["structuredContent"]
        self.assertEqual(qaoa["name"], "qaoa")
        xeb = xeb_collision(4, 12)["structuredContent"]
        self.assertTrue(xeb["speckled"])
        stmt = cirq_statements()["structuredContent"]
        self.assertGreaterEqual(len(stmt["statements"]), 1)


if __name__ == "__main__":
    unittest.main()
