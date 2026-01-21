# roi_geometry

`roi_geometry` is a high-performance Python package for **Region of Interest (ROI) geometry operations**, designed for **computer vision and spatial validation** use cases.

It provides fast and reliable utilities to:
- Check whether a point lies inside a **2D ROI** (rectangle or polygon)
- Validate points against a **pseudo-3D ROI** using front and back rectangles
- Compute an **inner ROI** derived from 3D-like projections

The package is distributed in **compiled binary form** to protect source code.

---

## ✨ Features

- ✅ Point-in-ROI check for **2D rectangles**
- ✅ Point-in-ROI check for **2D polygons**
- ✅ **Pseudo-3D ROI validation** using inner-rectangle logic
- ✅ Accepts flexible input formats (dict, list, numpy array)
- ✅ Optimized using **Cython** for high performance
- ✅ Source code protected (binary-only distribution)

---

## 📦 Installation

Install using pip (wheel file):

```bash
pip install https://github.com/Rohitkumarnayak/roi_geometry/releases/download/v1.0.0/roi_geometry-1.0.0-cp312-cp312-win_amd64.whl
