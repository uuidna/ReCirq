import unittest

from recirq_qpu import qaoa_maxcut, quantumlib_metadata, xeb_collision


class ReCirqAdapterTests(unittest.TestCase):
    def test_metadata_names_upstream_package(self) -> None:
        meta = quantumlib_metadata()
        self.assertEqual(meta["repository"], "ReCirq")
        self.assertEqual(meta["package"], "cirq")
        self.assertEqual(meta["experiments"], ["qaoa_maxcut", "xeb_collision"])

    def test_qaoa_beats_random_cut(self) -> None:
        r = qaoa_maxcut(4)
        self.assertEqual(r["nodes"], 4)
        self.assertEqual(r["edges"], 4)
        self.assertEqual(r["randomCut"], r["edges"] / 2)
        self.assertGreater(r["expectedCut"], r["randomCut"])
        self.assertLessEqual(r["expectedCut"], r["maxCut"] + 1e-9)
        self.assertAlmostEqual(r["approximationRatio"], r["expectedCut"] / r["maxCut"])

    def test_qaoa_on_odd_ring(self) -> None:
        r = qaoa_maxcut(5)
        self.assertEqual(r["maxCut"], 4)
        self.assertGreater(r["expectedCut"], r["randomCut"])

    def test_xeb_collision_matches_porter_thomas(self) -> None:
        r = xeb_collision(4, 12)
        self.assertEqual(r["dimension"], 16)
        self.assertAlmostEqual(r["porterThomas"], 2 / 17)
        self.assertGreater(r["collision"], 1 / r["dimension"])
        self.assertLess(abs(r["collision"] / r["porterThomas"] - 1), 0.25)

    def test_xeb_shallow_circuit_is_far_from_porter_thomas(self) -> None:
        shallow = xeb_collision(4, 1)
        deep = xeb_collision(4, 12)
        self.assertGreater(abs(shallow["ratio"] - 1), abs(deep["ratio"] - 1))

    def test_rejects_bad_input(self) -> None:
        with self.assertRaises(ValueError):
            qaoa_maxcut(2)
        with self.assertRaises(ValueError):
            xeb_collision(1, 12)
        with self.assertRaises(ValueError):
            xeb_collision(4, 0)

    def test_no_network_client_remains(self) -> None:
        import importlib.util

        self.assertIsNone(importlib.util.find_spec("recirq_qpu.mcp_client"))


if __name__ == "__main__":
    unittest.main()
