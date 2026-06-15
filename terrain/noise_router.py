from rhombus import *
from rhombus.macros.conditional import when
from rhombus.macros.math import max, min

from .continents import continents_oceanic_terrain_limiter, continents_noise, continents_no_mushroom
from .islands import islands_oceanic_FINAL
from .ridges import ridges_FINAL, ridges_levels, ridges_no_rivers, ridges_noise



y = coords.y()

FINAL_DESTINY = (
    when(continents_oceanic_terrain_limiter).between(-1.05, -0.195).then(
        interpolated(islands_oceanic_FINAL)
        
    ).elsewhen(ridges_FINAL).between(0.15, -0.15).then(
        "aetherial_islands:terrain/no_caves"
        
    ).otherwise(
        spline(
            coordinate=y,
            points=[
                (-64, spline(coordinate="aetherial_islands:terrain/with_caves", points=[(-1, -1.0, 1), (1, 1.0, 1)]), 0),
                ( 80, spline(coordinate="aetherial_islands:terrain/with_caves", points=[(-1, -1.0, 1), (1, 1.0, 1)]), 0),
                ( 96, spline(coordinate="aetherial_islands:terrain/no_caves",   points=[(-1, -1.0, 1), (1, 1.0, 1)]), 0)
            ]
        )
))

RIDGES = cache_once(
    when(continents_noise).between(-0.565, 10).then(
        when(ridges_levels).between(0, 1).then(
            ridges_no_rivers
            
        ).otherwise(
            ridges_noise
        )
    ).otherwise(
        ridges_no_rivers
    )
)

EROSION =     flat_cache(noise(Noise.refer("minecraft:erosion"),     xz_scale=0.25, y_scale=0.0))
TEMPERATURE = flat_cache(noise(Noise.refer("minecraft:temperature"), xz_scale=0.25, y_scale=0.0))
VEGATION =    flat_cache(noise(Noise.refer("minecraft:vegetation"),  xz_scale=0.25, y_scale=0.0))

CONTINENTS_3D = cache_once(
    when(y).between(-64.0, 79.0)
        .then(continents_no_mushroom)
    .otherwise("aetherial_islands:continents/mushroom_islands_allowed")
)

DEPTH = cache_once(
    when(continents_noise).between(-10.0, -0.75).then(
        0.0
    ).otherwise(
        when(
            when(y).between(-80.0, -17.0).then(
                max(
                    (y_clamped_gradient(from_value=-1.0, from_y=-80, to_value=0.0, to_y=-16) + "aetherial_islands:islands/layer1/offset_bottom"),
                    (y_clamped_gradient(from_value=-1.0, from_y=-32, to_value=0.0, to_y=32) + "aetherial_islands:islands/layer2/offset_bottom")
                )
            ).elsewhen(y).between(-16.0, 31.0).then(
                max(
                    (y_clamped_gradient(from_value=0.0, from_y=-17, to_value=-1.0, to_y=48) + "aetherial_islands:islands/layer1/offset_top"),
                    (y_clamped_gradient(from_value=-1.0, from_y=-32, to_value=0.0, to_y=32) + "aetherial_islands:islands/layer2/offset_bottom"),
                    (y_clamped_gradient(from_value=-1.0, from_y=16, to_value=0.0, to_y=80) + "aetherial_islands:islands/layer3/offset_bottom")
                )
            ).elsewhen(y).between(32.0, 71.0).then(
                max(
                    (y_clamped_gradient(from_value=0.0, from_y=-17, to_value=-1.0, to_y=48) + "aetherial_islands:islands/layer1/offset_top"),
                    (y_clamped_gradient(from_value=0.0, from_y=31, to_value=-1.0, to_y=96) + "aetherial_islands:islands/layer2/offset_top"),
                    (y_clamped_gradient(from_value=-1.0, from_y=16, to_value=0.0, to_y=80) + "aetherial_islands:islands/layer3/offset_bottom")
                )
            ).otherwise(
                -1.0
            )
        ).between(0.0, 1024.0).then(
            y_clamped_gradient(from_value=1.5, from_y=-64, to_value=0.2, to_y=72)
        ).otherwise(
            0.0
        )
    )
)