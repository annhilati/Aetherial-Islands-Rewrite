from rhombus import *

islands_noise = Noise(-8, [1, 1, 2, 0, -2, 1, 0])

def layer_noise_generator(layer: int):
    
    magic = 4000 * ((-1)**layer) * (layer // 2)
    return cache_once(flat_cache((-0.425 + shifted_noise(noise=islands_noise, shift_x=magic, shift_y=magic, shift_z=magic, xz_scale=0.85, y_scale=0.0))))