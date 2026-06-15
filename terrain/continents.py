from rhombus import *
from rhombus.macros.conditional import when

continents_noise = cache_once(flat_cache(noise(noise=Noise(-9, [1.975, 0, 0.25]), xz_scale=1.0, y_scale=0.0)))

continents_base = cache_once(flat_cache(cache_2d(
    spline(
        coordinate=continents_noise,
        points=[
            (-1.6,  -1.075, 0),
            (-1.25, -1.05,  0),
            (-1.15, -0.445, 0),
            (-0.8,  -0.22,  0),
            (-0.35,  0.0,   0),
            (-0.2,   0.2,   0),
            (1,      1.0,   0)
        ]
    )
)))

continents_no_mushroom = cache_once(flat_cache(cache_2d(
    spline(
        coordinate=continents_noise,
        points=[
            (-1.6,  -1.0,   0),
            (-1.15, -0.445, 0),
            (-0.8,  -0.22,  0),
            (-0.35,  0.0,   0),
            (-0.2,   0.2,   0),
            ( 1,     1.0,   0)
        ]
    )
)))

continents_oceanic_terrain_limiter = cache_once(
    when(coords.y()).between(-64, 79)
        .then(continents_no_mushroom)
    .otherwise(continents_base)
)
