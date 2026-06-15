from rhombus import *

islands_noise = Noise(-8, [1, 1, 2, 0, -2, 1, 0])

def layer_noise_generator(layer: int):
    
    magic = 4000 * ((-1)**layer) * (layer // 2)
    return cache_once(flat_cache((-0.425 + shifted_noise(noise=islands_noise, shift_x=magic, shift_y=magic, shift_z=magic, xz_scale=0.85, y_scale=0.0))))

def layer_depth_bottom_generator(layer: int):
    
    return y_clamped_gradient(from_y=-64 + (layer - 1) * 64, to_y=0 + (layer - 1) * 64, from_value=-1.0, to_value=0.0) + layer_offset_bottom_generator(layer)

def layer_offset_bottom_generator(layer: int):
    
    return flat_cache(cache_2d(spline(
        coordinate=layer_noise_generator(layer),
        points=[
            (0, 0.0, 3.757),
            (0.7, 0.9875, 0)
        ]
    )))
    
def layer_depth_top_generator(layer: int):
    
    return y_clamped_gradient(from_y=-1 + (layer - 1) * 48, to_y=64 + (layer - 1) * 48, from_value=-1.0, to_value=0.0) + layer_offset_top_generator(layer)

def layer_offset_top_generator(layer: int):
    
    inner_noise = layer_noise_generator(layer)
    
    if layer == 1:
        points = [
            (-0.35, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.203, 0.839, -0.627), (0.418, 0.311, 0)]), 0),
            (-0.25, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.145, 0.34, 0.191), (0.418, 0.13, 0)]), 0),
            (-0.15, 0.0, 0),
            ( 0.00, 0.0, 0),
            ( 0.15, 0.0, 0),
            ( 0.25, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.1, 0.1, 1.212), (0.3, 0.34, 0), (0.481, 0.198, -0.5), (0.7, 0.18, 0)]), 0),
            ( 0.35, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.13, 0.295, 3.41), (0.3, 0.625, 0), (0.591, 0.677, -1.093)]), 0)
        ]
    elif layer == 2:
        points = [
            (-0.35, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.119, 0.235, 5.112), (0.238, 0.5, 0)]), 0),
            (-0.25, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.087, 0.177, 3.557), (0.203, 0.325, 0)]), 0),
            (-0.15, 0.0, 0),
            ( 0.00, 0.0, 0),
            ( 0.15, 0.0, 0),
            ( 0.25, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.109, 0.154, 3.412), (0.3, 0.34, -0.499), (0.487, 0.229, -0.752), (0.7, 0.22, 0)]), 0),
            ( 0.35, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.109, 0.154, 3.87), (0.487, 0.229, -0.752), (0.7, 0.22, 0)]), 0)
        ]
    elif layer == 3:
        points = [
            (-0.35, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.181, 0.604, 0), (0.418, 0.311, 0)]), 0),
            (-0.25, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.173, 0.387, 0), (0.379, 0.203, 0)]), 0),
            (-0.15, 0.0, 0),
            ( 0.00, 0.0, 0),
            ( 0.15, 0.0, 0),
            ( 0.25, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.1, 0.11, 1.278), (0.5, 0.25, -0.353), (0.7, 0.22, 0)]), 0),
            ( 0.35, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.1, 0.11, 1.278), (0.5, 0.25, -0.706), (0.7, 0.22, 0)]), 0)
        ]
    elif layer == 4:
        points = [
            (-0.35, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.082, 0.218, 5.307), (0.251, 0.474, 2.235), (0.612, 0.647, 0)]), 0),
            (-0.25, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.082, 0.218, 2.72), (0.228, 0.422, 1.619), (0.563, 0.511, 0)]), 0),
            (-0.15, 0.0, 0),
            ( 0.00, 0.0, 0),
            ( 0.15, 0.0, 0),
            ( 0.25, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.2, 0.25, 1.431), (0.778, 0.4, 0)]), 0),
            ( 0.35, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.2, 0.25, 1.431), (0.41, 0.519, 0), (0.778, 0.4, 0)]), 0)
        ]
    elif layer == 5:
        points = [
            (-0.35, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.179, 0.406, 4.802), (0.526, 0.088, 0)]), 0),
            (-0.25, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.17, 0.294, 2.093), (0.526, 0.088, 0)]), 0),
            (-0.15, 0.0, 0),
            ( 0.00, 0.0, 0),
            ( 0.15, 0.0, 0),
            ( 0.25, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.1, 0.12, 1.407), (0.7, 0.12, 0)]), 0),
            ( 0.35, spline(coordinate=inner_noise, points=[(0, 0, 0), (0.18, 0.288, 1.407), (0.7, 0.12, 0)]), 0)
        ]
    else:
        points = [(-0.35, 0.0, 0), (0.35, 0.0, 0)]

    return flat_cache(cache_2d(spline(
        coordinate=interpolated("aetherial_islands:ridges/noise"),
        points=points
    )))
    