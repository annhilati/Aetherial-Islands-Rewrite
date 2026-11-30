from rhombus import *

islands_noise = Noise(-8, [1, 1, 2, 0, -2, 1, 0])

skylands_reducer_noise = noise(Noise(-9, [1]), 0.5, 0)

skylands_reducer = caching.cache(caching.flat_cache(spline(
    coordinate=skylands_reducer_noise,
    points=[
        (0, -10, 0),
        (0.2, -0.425, 0)
    ]
)))

def layer_noise(layer: int):
    
    magic = 4000 * ((-1)**layer) * (layer // 2)
    return caching.cache(caching.flat_cache(skylands_reducer + noise(noise=islands_noise, shift_x=magic, shift_y=magic, shift_z=magic, xz_scale=0.85, y_scale=0.0)))

levels = 