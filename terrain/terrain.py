from rhombus import *
from rhombus.macros.conditional import when
from rhombus.macros.math import max, min

from .islands import islands_FINAL
from .continents import continents_base

terrain_custom_caves = min(interpolated(spline(
    coordinate=noise(noise=Noise.refer("minecraft:gravel"), xz_scale=1.0, y_scale=1.0),
    points=[
        (-0.05, 0.1, 0),
        (0, -1.5, 0),
        (0.05, 0.1, 0)
    ]
)), 0.0)

terrain_pre_caves = cache_once(spline(
    coordinate=continents_base,
    points=[
        (-1.06, spline(
            coordinate=coords.y(),
            points=[
                (80, -0.1, 0),
                (96, spline(
                    coordinate=islands_FINAL,
                    points=[
                        (-1, -1.0, 1),
                        (1, 1.0, 1)
                    ]
                ), 0)
            ]), 0),
        (-1.06, -0.1, 0),
        (-0.17, -0.1, 0),
        (-0.14, spline(
            coordinate=islands_FINAL,
            points=[
                (-1, -1.0, 1),
                (1, 1.0, 1)
            ]
            ), 0)
    ]
))

terrain_no_caves = squeeze(interpolated((y_clamped_gradient(from_value=-0.5, from_y=-64, to_value=0.0, to_y=-60) + (y_clamped_gradient(from_value=0.0, from_y=316, to_value=-0.5, to_y=320) + terrain_pre_caves))))

terrain_with_caves = (
    terrain_custom_caves
    + min(
        squeeze(
            interpolated(
                (
                    y_clamped_gradient(from_value=-0.5, from_y=-64, to_value=0.0, to_y=-60)
                    + (
                        y_clamped_gradient(from_value=0.0, from_y=316, to_value=-0.5, to_y=320)
                        + range_choice(
                            input=terrain_pre_caves,
                            max_exclusive=1.5625,
                            min_inclusive=-1000000.0,
                            when_in_range=min(
                                terrain_pre_caves,
                                (5.0 * ref("minecraft:overworld/caves/entrances"))
                            ),
                            when_out_of_range=min(
                                (
                                    4.0 * (noise(noise=Noise.refer("minecraft:cave_layer"), xz_scale=1.0, y_scale=8.0))**2
                                     + clamp(input=(0.27 + noise(noise=Noise.refer("minecraft:cave_cheese"), xz_scale=1.0, y_scale=2/3)), max=1.0, min=-1.0)
                                     + clamp(input=(1.5 + (-0.64 * terrain_pre_caves)), max=0.5, min=0.0)
                                ),
                                ref("minecraft:overworld/caves/entrances"),
                                ref("minecraft:overworld/caves/spaghetti_2d") + ref("minecraft:overworld/caves/spaghetti_roughness_function")
                            )
                        )
                    )
                )
            )
        ),
        ref("minecraft:overworld/caves/noodle")
    )
)