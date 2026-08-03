from rhombus import *
from .reducer import reducer

def get_islands_noise(namespace: str):
    return f"{namespace}:islands" @ Noise(-8, [1, 1, 2, 0, -2, 1, 0])

def layer_noise(namespace: str, layer: int):
    magic = 4000 * ((-1)**layer) * (layer // 2)
    islands_noise = Noise.refer(f"{namespace}:islands")
    
    return cache_once(flat_cache(
        reducer + shifted_noise(
            noise=islands_noise,
            shift_x=magic,
            shift_y=magic,
            shift_z=magic,
            xz_scale=0.85,
            y_scale=0.0
        )
    ))
