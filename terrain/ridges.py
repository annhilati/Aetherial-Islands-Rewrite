from rhombus import *
from rhombus.macros.conditional import when

from .continents import continents_noise
from .island_layers import layer_noise_generator

ridges_noise = flat_cache(noise(noise=Noise(-8, [1, 2, 1, 0, 0, 0]), xz_scale=1.0, y_scale=0.0))

ridges_levels = spline(
    coordinate=coords.y(),
    points=[
        (-8, 0.0, 0),
        (-8, spline(
            coordinate=layer_noise_generator(1),
            points=[
                (0, 0.0, 0),
                (0.125, 0.0, 0),
                (0.125, 1.0, 0)
            ]
            ), 0),
        (8, spline(
            coordinate=layer_noise_generator(1),
            points=[
                (0, 0.0, 0),
                (0.125, 0.0, 0),
                (0.125, 1.0, 0)
            ]
            ), 0),
        (8, 0.0, 0),
        (40, 0.0, 0),
        (40, spline(
            coordinate=layer_noise_generator(2),
            points=[
                (0, 0.0, 0),
                (0.125, 0.0, 0),
                (0.125, 1.0, 0)
            ]
            ), 0),
        (56, spline(
            coordinate=layer_noise_generator(2),
            points=[
                (0, 0.0, 0),
                (0.125, 0.0, 0),
                (0.125, 1.0, 0)
            ]
            ), 0),
        (56, 0.0, 0),
        (88, 0.0, 0),
        (88, spline(
            coordinate=layer_noise_generator(3),
            points=[
                (0, 0.0, 0),
                (0.125, 0.0, 0),
                (0.125, 1.0, 0)
            ]
            ), 0),
        (104, spline(
            coordinate=layer_noise_generator(3),
            points=[
                (0, 0.0, 0),
                (0.125, 0.0, 0),
                (0.125, 1.0, 0)
            ]
            ), 0),
        (104, 0.0, 0),
        (136, 0.0, 0),
        (136, spline(
            coordinate=layer_noise_generator(4),
            points=[
                (0, 0.0, 0),
                (0.125, 0.0, 0),
                (0.125, 1.0, 0)
            ]
            ), 0),
        (152, spline(
            coordinate=layer_noise_generator(4),
            points=[
                (0, 0.0, 0),
                (0.125, 0.0, 0),
                (0.125, 1.0, 0)
            ]
            ), 0),
        (152, 0.0, 0),
        (184, 0.0, 0),
        (184, spline(
            coordinate=layer_noise_generator(5),
            points=[
                (0, 0.0, 0),
                (0.125, 0.0, 0),
                (0.125, 1.0, 0)
            ]
            ), 0),
        (200, spline(
            coordinate=layer_noise_generator(5),
            points=[
                (0, 0.0, 0),
                (0.125, 0.0, 0),
                (0.125, 1.0, 0)
            ]
            ), 0),
        (200, 0.0, 0)
    ]
)

ridges_no_rivers = flat_cache(cache_2d(
    spline(
        coordinate=ridges_noise,
        points=[
            (-1,     -1.0,   1),
            (-0.105, -0.105, 0),
            (-0.105,  0.105, 0),
            ( 1,      1.0,   1)
        ]
    )
))

ridges_FINAL = cache_once(
    when(continents_noise).between(-0.565, 10.0).then(
        when(ridges_levels).between(0.0, 1.0).then(
            ridges_no_rivers
        ).otherwise(
            ridges_noise
        )
    ).otherwise(
        ridges_no_rivers
    )
)