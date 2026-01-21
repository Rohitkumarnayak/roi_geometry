from setuptools import setup, Extension
from Cython.Build import cythonize
import numpy as np

extensions = [
    Extension(
        name="roi_geometry.core",
        sources=["roi_geometry/core.pyx"],
        include_dirs=[np.get_include()],
        language="c",
    )
]

setup(
    name="roi_geometry",   # ✅ FIXED (no hyphen)
    version="1.0.0",

    packages=["roi_geometry"],

    author="Rohit Kumar Nayak",
    author_email="rohit9937619461@email.com",
    description="ROI geometry utilities for 2D and pseudo-3D validation",
    license="Proprietary",
    url="https://github.com/Rohitkumarnayak/roi_geometry.git",

    ext_modules=cythonize(
        extensions,
        compiler_directives={
            "language_level": "3",
            "boundscheck": False,
            "wraparound": False,
        }
    ),

    zip_safe=False,
)
