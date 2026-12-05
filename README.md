# Concrete Mix & Material Quantity Estimator

A practical, pure-Python quantity surveying and site engineering tool for estimating **cement bags (50 kg)**, **fine aggregate (sand)**, **coarse aggregate**, and **water** for concrete structural elements (slabs, beams, columns, footings).

## Engineering Basis & Site Assumptions
- **Nominal Mix Ratios (by volume):** Supports `M10 (1:3:6)`, `M15 (1:2:4)`, `M20 (1:1.5:3)`, and `M25 (1:1:2)`.
- **Dry Volume Factor (`1.54`):** Converts compacted wet concrete volume to loose dry material volume to account for air voids and shrinkage during mixing.
- **Cement Bulk Density:** `1440 kg/m³` (`50 kg` per standard bag).
- **Wastage Allowance:** Configurable percentage (default `5%`) for site handling and formwork losses.

## Quick Start

Run the sample takeoff (10 m × 5 m × 0.15 m M20 concrete floor slab with 5% wastage):
```bash
python3 concrete_estimator.py
```

Sample output:
```text
=== Concrete Material Estimate: Ground Floor Slab ===
Grade / Mix Ratio   : M20 (1:1.5:3)
Wet Concrete Volume : 7.5 m^3 (+5.0% wastage)
Dry Volume (x1.54)  : 12.127 m^3
Cement Required     : 63.5 bags (3175.2 kg)
Fine Aggregate/Sand : 3.307 m^3 (116.8 cft)
Coarse Aggregate    : 6.615 m^3 (233.6 cft)
Water (w/c = 0.50)  : 1587.6 liters
```

## Verification (Unit Tests)
Verified against standard `1 m³` M20 hand-calculation benchmarks (`1.54 m³` dry volume, `8.06` bags of cement):
```bash
python3 -m unittest test_concrete_estimator.py -v
```
