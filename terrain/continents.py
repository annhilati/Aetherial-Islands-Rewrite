from rhombus import *
from rhombus.macros.conditional import when
from rhombus.macros.math import max, min

from .island_layers import layer_noise

continentalness = Noise(-9, [1.975, 0, 0.25])
continentalness.reference = "aetherial_islands:continentalness" # to ensure fine tuning

continents_noise = cache_once(flat_cache(noise(noise=continentalness, xz_scale=1.0, y_scale=0.0)))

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

continents_mushroom_islands_allowed = (
    when(max(layer_noise(3), layer_noise(4), layer_noise(5))).atleast_but_less(-0.05, 1024.0)
        .then(continents_base)
    .otherwise(continents_no_mushroom))

continents_oceanic_terrain_limiter = cache_once(
    when(coords.y()).atleast_but_less(-64, 80)
        .then(continents_no_mushroom)
    .otherwise(continents_base)
)
