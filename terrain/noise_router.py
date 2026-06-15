from rhombus import *
from rhombus.macros.conditional import when
from rhombus.macros.math import max, min

from .continents import continents_oceanic_terrain_limiter, continents_noise, continents_no_mushroom, continents_mushroom_islands_allowed
from .islands import islands_oceanic_FINAL
from .ridges import ridges_FINAL, ridges_levels, ridges_no_rivers, ridges_noise
from .terrain import terrain_with_caves, terrain_no_caves
from .island_layers import layer_offset_bottom_generator, layer_offset_top_generator


y = coords.y()

FINAL_DESTINY = (
    when(continents_oceanic_terrain_limiter).between(-1.05, -0.195).then(
        interpolated(islands_oceanic_FINAL)
        
    ).elsewhen(ridges_FINAL).between(0.15, -0.15).then(
        terrain_no_caves
        
    ).otherwise(
        spline(
            coordinate=y,
            points=[
                (-64, spline(coordinate=terrain_with_caves, points=[(-1, -1.0, 1), (1, 1.0, 1)]), 0),
                ( 80, spline(coordinate=terrain_with_caves, points=[(-1, -1.0, 1), (1, 1.0, 1)]), 0),
                ( 96, spline(coordinate=terrain_no_caves,   points=[(-1, -1.0, 1), (1, 1.0, 1)]), 0)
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
VEGETATION =    flat_cache(noise(Noise.refer("minecraft:vegetation"),  xz_scale=0.25, y_scale=0.0))

CONTINENTS_3D = cache_once(
    when(y).between(-64.0, 79.0)
        .then(continents_no_mushroom)
    .otherwise(continents_mushroom_islands_allowed)
)

DEPTH = cache_once(
    when(continents_noise).between(-10.0, -0.75).then(
        0.0
    ).otherwise(
        when(
            when(y).between(-80.0, -17.0).then(
                max(
                    (y_clamped_gradient(from_value=-1.0, from_y=-80, to_value=0.0, to_y=-16) + layer_offset_bottom_generator(1)),
                    (y_clamped_gradient(from_value=-1.0, from_y=-32, to_value=0.0, to_y=32) + layer_offset_bottom_generator(2))
                )
            ).elsewhen(y).between(-16.0, 31.0).then(
                max(
                    (y_clamped_gradient(from_value=0.0, from_y=-17, to_value=-1.0, to_y=48) + layer_offset_top_generator(1)),
                    (y_clamped_gradient(from_value=-1.0, from_y=-32, to_value=0.0, to_y=32) + layer_offset_bottom_generator(2)),
                    (y_clamped_gradient(from_value=-1.0, from_y=16, to_value=0.0, to_y=80) + layer_offset_bottom_generator(3))
                )
            ).elsewhen(y).between(32.0, 71.0).then(
                max(
                    (y_clamped_gradient(from_value=0.0, from_y=-17, to_value=-1.0, to_y=48) + layer_offset_top_generator(1)),
                    (y_clamped_gradient(from_value=0.0, from_y=31, to_value=-1.0, to_y=96) + layer_offset_top_generator(2)),
                    (y_clamped_gradient(from_value=-1.0, from_y=16, to_value=0.0, to_y=80) + layer_offset_bottom_generator(3))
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