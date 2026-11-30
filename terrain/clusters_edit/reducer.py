from rhombus import *

reducer_noise_param = Noise(-9, [1]).named("skylands_reducer:reducer")
reducer_noise = noise(noise=reducer_noise_param, xz_scale=0.5, y_scale=0.0)

reducer = caching.cache(caching.flat_cache(spline(
    coordinate=Density("skylands_reducer:noise"),
    points=[
        (0.0, -10.0, 0),
        (0.2, -0.425, 0)
    ]
)))
