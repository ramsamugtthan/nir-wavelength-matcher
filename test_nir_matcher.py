import unittest
import nir_matcher

class TestNirMatcher(unittest.TestCase):
    def test_identifies_pet_and_ps(self) -> None:
        pet_res = nir_matcher.match_peaks([1135, 1408, 1662, 2125])
        self.assertEqual(pet_res[0]["resin"], "PET")
        ps_res = nir_matcher.match_peaks([1145, 1680, 2150, 2300])
        self.assertEqual(ps_res[0]["resin"], "PS")

if __name__ == "__main__":
    unittest.main()
