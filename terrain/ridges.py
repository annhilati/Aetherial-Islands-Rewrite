from rhombus import *
from rhombus.macros.conditional import when

from .continents import continents_noise
from .island_layers import layer_noise

ridges = Noise(-8, [1, 2, 1, 0, 0, 0])
ridges.reference = "aetherial_islands:ridges" # to ensure fine tuning

ridges_noise = flat_cache(
    noise(noise=ridges, xz_scale=1.0, y_scale=0.0)
)

def _ridge_layer_spline(layer: int):
    return spline(
        coordinate=layer_noise(layer),
        points=[
            (0, 0.0, 0),
            (0.125, 0.0, 0),
            (0.125, 1.0, 0)
        ]
    )

ridges_levels = spline(
    coordinate=coords.y(),
    points=[
        point for layer, y_start in enumerate([-8, 40, 88, 136, 184], 1)
        for point in [
            (y_start, 0.0, 0),
            (y_start, _ridge_layer_spline(layer), 0),
            (y_start + 16, _ridge_layer_spline(layer), 0),
            (y_start + 16, 0.0, 0)
        ]
    ]
)

ridges_no_rivers = flat_cache(cache_2d(
    spline(
        coordinate=ridges_noise,
        points=[
            (-1.0,   -1.0,   1.0),
            (-0.105, -0.105, 0.0),
            (-0.105,  0.105, 0.0), # Why?
            ( 1.0,    1.0,   1-0)
        ]
    )
))

ridges_FINAL = cache_once(
    when(continents_noise).atleast_but_less(-0.565, 10.0).then(
        when(ridges_levels).atleast_but_less(0.0, 1.0).then(
            ridges_no_rivers
        ).otherwise(
            ridges_noise
        )
    ).otherwise(
        ridges_no_rivers
    )
)