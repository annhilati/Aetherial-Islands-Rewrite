from rhombus import *
from rhombus.macros.conditional import when
from rhombus.macros.math import max, min


from .continents import continents_noise
from .island_layers import layer_depth_bottom_generator, layer_depth_top_generator

y = coords.y()

oceanic_offset = spline(
    coordinate=continents_noise,
    points=[
        (-1.8, 0.9875, 0),
        (-1.1, 0.75, 0),
        (-1.0, 0.65, 0),
        (-0.95, 0.525, 0),
        (-0.9, 0.4, 0),
        (-0.85, 0.35, 0),
        (-0.825, 0.25, 0),
        (-0.79, 0.15, 0),
        (-0.775, -0.1, 0)
    ]
)

islands_oceanic_FINAL = (
    when(coords.y()).between(0.0, 64.0).then(
        y_clamped_gradient(from_value=-1.0, from_y=0, to_value=0.0, to_y=64) + oceanic_offset)
    .otherwise(-0.01)
)

islands_FINAL = cache_once(
    when(y).between(-64.0, -1.0).then(
        max(
            layer_depth_bottom_generator(1),
            layer_depth_bottom_generator(2)
        )
    ).elsewhen(y).between(0.0, 47.0).then(
        max(
            layer_depth_top_generator(1),
            layer_depth_bottom_generator(2),
            layer_depth_bottom_generator(3)
        )
    ).elsewhen(y).between(48.0, 95.0).then(
        max(
            layer_depth_top_generator(1),
            layer_depth_top_generator(2),
            layer_depth_bottom_generator(3),
            layer_depth_bottom_generator(4)
        )
    ).elsewhen(y).between(96.0, 143.0).then(
        max(
            layer_depth_top_generator(2),
            layer_depth_top_generator(3),
            layer_depth_bottom_generator(4),
            layer_depth_bottom_generator(5)
        )
    ).elsewhen(y).between(144.0, 191.0).then(
        max(
            layer_depth_top_generator(3),
            layer_depth_top_generator(4),
            layer_depth_bottom_generator(5)
        )
    ).elsewhen(y).between(192.0, 255.0).then(
        max(
            layer_depth_top_generator(4),
            layer_depth_top_generator(5)
        )
    ).otherwise(
        -0.1
    )
)