import unittest
from concrete_estimator import ElementDimensions, estimate_concrete_materials


class TestConcreteEstimator(unittest.TestCase):
    def test_m20_one_cubic_meter_zero_wastage(self):
        res = estimate_concrete_materials(wet_volume_m3=1.0, grade="M20", water_cement_ratio=0.50, wastage_percent=0.0)
        self.assertAlmostEqual(res["dry_volume_m3"], 1.54, places=3)
        self.assertAlmostEqual(res["cement_kg"], 403.2, places=1)
        self.assertAlmostEqual(res["cement_bags_50kg"], 8.06, places=2)
        self.assertAlmostEqual(res["water_liters"], 201.6, places=1)

    def test_element_volume_multiple_columns(self):
        cols = ElementDimensions(name="Columns", length_m=0.3, width_m=0.3, depth_m=3.0, quantity=4)
        self.assertAlmostEqual(cols.wet_volume_m3(), 1.08, places=4)


if __name__ == "__main__":
    unittest.main()
