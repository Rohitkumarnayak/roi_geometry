from roi_geometry import is_point_inside_3d_roi

points = {
    "frontRect": {"x":299,"y":508,"width":444,"height":314},
    "backRect":  {"x":456,"y":351,"width":444,"height":314}
}

print(is_point_inside_3d_roi(points, 500, 650))
