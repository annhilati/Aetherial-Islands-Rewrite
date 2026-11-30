from rhombus import *

from .islands import islands_FINAL
from .continents import continents_base

terrain_custom_caves = min(caching.upscale(spline(
    input=noise(noise=Noise.refer("minecraft:gravel")),
    points=[
        (-0.05,  0.1, 0),
        ( 0.0,  -1.5, 0),
        ( 0.05,  0.1, 0)
    ]
)), 0.0)

terrain_pre_caves = caching.cache(spline(
    input=continents_base,
    points=[
        (-1.06, spline(
            input=coords.y(),
            points=[
                (80, -0.1, 0),
                (96, spline(
                    input=islands_FINAL,
                    points=[
                        (-1, -1.0, 1),
                        (1, 1.0, 1)
                    ]
                ), 0)
            ]), 0),
        (-1.06, -0.1, 0),
        (-0.17, -0.1, 0),
        (-0.14, spline(
            input=islands_FINAL,
            points=[
                (-1, -1.0, 1),
                (1, 1.0, 1)
            ]
            ), 0)
    ]
))

terrain_no_caves = math.squeeze(caching.upscale(
    gradient("y", tiling="clamp_to_edge", from_value=-0.5, from_coordinate=-64, to_value=0.0, to_coordinate=-60)
    + gradient("y", tiling="clamp_to_edge", from_value=0.0, from_coordinate=316, to_value=-0.5, to_coordinate=320)
    + terrain_pre_caves
))

terrain_with_caves = terrain_custom_caves + (
    min(
        math.squeeze(
            caching.upscale(
                (
                    gradient("y", tiling="clamp_to_edge", from_value=-0.5, from_coordinate=-64, to_value=0.0, to_coordinate=-60)
                    + (
                        gradient("y", tiling="clamp_to_edge", from_value=0.0, from_coordinate=316, to_value=-0.5, to_coordinate=320)
                        + conditional.range_choice(
                            input=terrain_pre_caves,
                            min_inclusive=-1000000.0,
                            max_exclusive=1.5625,
                            when_in_range=min(
                                terrain_pre_caves,
                                (5.0 * Density("minecraft:overworld/caves/entrances"))
                            ),
                            when_out_of_range=min(
                                (
                                    4.0 * (noise(noise=Noise.refer("minecraft:cave_layer"), xz_scale=1.0, y_scale=8.0))**2
                                     + clamp((0.27 + noise(noise=Noise.refer("minecraft:cave_cheese"), xz_scale=1.0, y_scale=2/3)), max=1.0, min=-1.0)
                                     + clamp((1.5 + (-0.64 * terrain_pre_caves)), max=0.5, min=0.0)
                                ),
                                Density("minecraft:overworld/caves/entrances"),
                                Density("minecraft:overworld/caves/spaghetti_2d") + Density("minecraft:overworld/caves/spaghetti_roughness_function")
                            )
                        )
                    )
                )
            )
        ),
        Density("minecraft:overworld/caves/noodle")
    )
)
