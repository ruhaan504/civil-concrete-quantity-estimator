"""
Concrete Mix & Material Quantity Estimator
Calculates wet/dry concrete volume, cement bags (50 kg), sand, coarse aggregate,
water requirement, and estimated material cost for rectangular structural elements
(slabs, beams, columns, footings) using standard nominal mix ratios.
"""

from dataclasses import dataclass
from typing import Dict

# Standard nominal mix ratios (Cement : Sand : Aggregate by volume)
NOMINAL_MIXES: Dict[str, tuple] = {
    "M10": (1.0, 3.0, 6.0),
    "M15": (1.0, 2.0, 4.0),
    "M20": (1.0, 1.5, 3.0),
    "M25": (1.0, 1.0, 2.0),
}

DRY_VOLUME_FACTOR = 1.54       # Accounts for voids & shrinkage when dry materials are mixed
CEMENT_DENSITY_KG_M3 = 1440.0  # Bulk density of Ordinary Portland Cement (OPC)
BAG_WEIGHT_KG = 50.0           # Standard cement bag weight
M3_TO_CFT = 35.3147            # Cubic meters to cubic feet


@dataclass
class ElementDimensions:
    name: str
    length_m: float
    width_m: float
    depth_m: float
    quantity: int = 1

    def wet_volume_m3(self) -> float:
        if self.length_m <= 0 or self.width_m <= 0 or self.depth_m <= 0 or self.quantity <= 0:
            raise ValueError("All dimensions and quantity must be positive.")
        return self.length_m * self.width_m * self.depth_m * self.quantity


def estimate_concrete_materials(
    wet_volume_m3: float,
    grade: str = "M20",
    water_cement_ratio: float = 0.50,
    wastage_percent: float = 5.0,
) -> dict:
    """Return required cement, sand, aggregate, and water for a given wet concrete volume."""
    if wet_volume_m3 <= 0:
        raise ValueError("Wet volume must be positive.")
    if grade not in NOMINAL_MIXES:
        raise ValueError(f"Unsupported grade '{grade}'. Choose from: {list(NOMINAL_MIXES.keys())}")
    if not (0.35 <= water_cement_ratio <= 0.65):
        raise ValueError("Water-cement ratio should typically be between 0.35 and 0.65.")
    if wastage_percent < 0:
        raise ValueError("Wastage percentage cannot be negative.")

    c_part, s_part, a_part = NOMINAL_MIXES[grade]
    total_parts = c_part + s_part + a_part

    effective_wet_m3 = wet_volume_m3 * (1.0 + wastage_percent / 100.0)
    dry_volume_m3 = effective_wet_m3 * DRY_VOLUME_FACTOR

    cement_m3 = (c_part / total_parts) * dry_volume_m3
    sand_m3 = (s_part / total_parts) * dry_volume_m3
    aggregate_m3 = (a_part / total_parts) * dry_volume_m3

    cement_kg = cement_m3 * CEMENT_DENSITY_KG_M3
    cement_bags = cement_kg / BAG_WEIGHT_KG
    water_liters = cement_kg * water_cement_ratio

    return {
        "grade": grade,
        "mix_ratio": f"{int(c_part)}:{s_part:g}:{a_part:g}",
        "wet_volume_m3": round(wet_volume_m3, 3),
        "wastage_percent": wastage_percent,
        "dry_volume_m3": round(dry_volume_m3, 3),
        "cement_kg": round(cement_kg, 1),
        "cement_bags_50kg": round(cement_bags, 2),
        "sand_m3": round(sand_m3, 3),
        "sand_cft": round(sand_m3 * M3_TO_CFT, 1),
        "aggregate_m3": round(aggregate_m3, 3),
        "aggregate_cft": round(aggregate_m3 * M3_TO_CFT, 1),
        "water_liters": round(water_liters, 1),
    }


if __name__ == "__main__":
    slab = ElementDimensions(name="Ground Floor Slab", length_m=10.0, width_m=5.0, depth_m=0.15, quantity=1)
    wet_vol = slab.wet_volume_m3()
    result = estimate_concrete_materials(wet_volume_m3=wet_vol, grade="M20", water_cement_ratio=0.50, wastage_percent=5.0)

    print(f"=== Concrete Material Estimate: {slab.name} ===")
    print(f"Grade / Mix Ratio   : {result['grade']} ({result['mix_ratio']})")
    print(f"Wet Concrete Volume : {result['wet_volume_m3']} m^3 (+{result['wastage_percent']}% wastage)")
    print(f"Dry Volume (x1.54)  : {result['dry_volume_m3']} m^3")
    print(f"Cement Required     : {result['cement_bags_50kg']} bags ({result['cement_kg']} kg)")
    print(f"Fine Aggregate/Sand : {result['sand_m3']} m^3 ({result['sand_cft']} cft)")
    print(f"Coarse Aggregate    : {result['aggregate_m3']} m^3 ({result['aggregate_cft']} cft)")
    print(f"Water (w/c = 0.50)  : {result['water_liters']} liters")
