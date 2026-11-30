from rhombus import *

from .continents import continents_oceanic_terrain_limiter, continents_noise, continents_no_mushroom, continents_mushroom_islands_allowed
from .islands import islands_oceanic_FINAL
from .ridges import ridges_FINAL, ridges_levels, ridges_no_rivers, ridges_noise
from .terrain import terrain_with_caves, terrain_no_caves
from .island_layers import layer_offset_bottom, layer_offset_top


y = coords.y()

FINAL_DESTINY = (
    conditional.when(continents_oceanic_terrain_limiter).atleast_but_less(-1.05, -0.195).then(
        caching.upscale(islands_oceanic_FINAL)
        
    ).elsewhen(caching.upscale(ridges_FINAL)).atleast_but_less(-0.15, 0.15).then(
        terrain_no_caves
        
    ).otherwise(
        spline(
            input=y,
            points=[
                (-64, spline(input=terrain_with_caves, points=[(-1, -1.0, 1), (1, 1.0, 1)]), 0),
                ( 80, spline(input=terrain_with_caves, points=[(-1, -1.0, 1), (1, 1.0, 1)]), 0),
                ( 96, spline(input=terrain_no_caves,   points=[(-1, -1.0, 1), (1, 1.0, 1)]), 0)
            ]
        )
))

RIDGES = caching.cache(
    conditional.when(continents_noise).atleast_but_less(-0.565, 10).then(
        conditional.when(ridges_levels).atleast_but_less(0, 1).then(
            ridges_no_rivers
            
        ).otherwise(
            ridges_noise
        )
    ).otherwise(
        ridges_no_rivers
    )
)

EROSION     = caching.flat_cache(noise(Noise.refer("minecraft:erosion"),     xz_scale=0.25, y_scale=0.0))
TEMPERATURE = caching.flat_cache(noise(Noise.refer("minecraft:temperature"), xz_scale=0.25, y_scale=0.0))
VEGETATION  = caching.flat_cache(noise(Noise.refer("minecraft:vegetation"),  xz_scale=0.25, y_scale=0.0))

CONTINENTS_3D = caching.cache(
    conditional.when(y).atleast_but_less(-64.0, 80.0)
        .then(continents_no_mushroom)
    .otherwise(continents_mushroom_islands_allowed)
)

DEPTH = caching.cache(
    conditional.when(continents_noise).atleast_but_less(-10.0, -0.75).then(
        0.0
    ).otherwise(
        conditional.when(
            conditional.when(y).atleast_but_less(-80.0, -16.0).then(
                max(
                    gradient("y", tiling="clamp_to_edge", from_value=-1.0, from_coordinate=-80, to_value=0.0, to_coordinate=-16) + layer_offset_bottom(1),
                    gradient("y", tiling="clamp_to_edge", from_value=-1.0, from_coordinate=-32, to_value=0.0, to_coordinate=32) + layer_offset_bottom(2)
                )
            ).elsewhen(y).atleast_but_less(-16.0, 32.0).then(
                max(
                    gradient("y", tiling="clamp_to_edge", from_value=0.0, from_coordinate=-17, to_value=-1.0, to_coordinate=48) + layer_offset_top(1),
                    gradient("y", tiling="clamp_to_edge", from_value=-1.0, from_coordinate=-32, to_value=0.0, to_coordinate=32) + layer_offset_bottom(2),
                    gradient("y", tiling="clamp_to_edge", from_value=-1.0, from_coordinate=16, to_value=0.0, to_coordinate=80) + layer_offset_bottom(3)
                )
            ).elsewhen(y).atleast_but_less(32.0, 72.0).then(
                max(
                    gradient("y", tiling="clamp_to_edge", from_value=0.0, from_coordinate=-17, to_value=-1.0, to_coordinate=48) + layer_offset_top(1),
                    gradient("y", tiling="clamp_to_edge", from_value=0.0, from_coordinate=31, to_value=-1.0, to_coordinate=96) + layer_offset_top(2),
                    gradient("y", tiling="clamp_to_edge", from_value=-1.0, from_coordinate=16, to_value=0.0, to_coordinate=80) + layer_offset_bottom(3)
                )
            ).otherwise(
                -1.0
            )
        ).atleast_but_less(0.0, 1024.0).then(
            gradient("y", tiling="clamp_to_edge", from_value=1.5, from_coordinate=-64, to_value=0.2, to_coordinate=72)
        ).otherwise(
            0.0
        )
    )
)