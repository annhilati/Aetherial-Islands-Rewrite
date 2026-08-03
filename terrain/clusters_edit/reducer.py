from rhombus import *

reducer_noise_param = "skylands_reducer:reducer" @ Noise(-9, [1])
reducer_noise = noise(noise=reducer_noise_param, xz_scale=0.5, y_scale=0.0)

reducer = cache_once(flat_cache(spline(
    coordinate=Density.refer("skylands_reducer:noise"),
    points=[
        (0.0, -10.0, 0),
        (0.2, -0.425, 0)
    ]
)))
