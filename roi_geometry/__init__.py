__author__ = "Rohit Kumar Nayak"
__license__ = "Proprietary"
__version__ = "1.0.0"

from .core import (
    get_inner_rect,
    is_point_inside_2d_roi,
    is_point_inside_3d_roi,
    get_package_info
)

__all__ = [
    "get_inner_rect",
    "is_point_inside_2d_roi",
    "is_point_inside_3d_roi",
    "get_package_info"
]
