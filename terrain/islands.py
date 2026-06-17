from rhombus import *
from rhombus.macros.conditional import when
from rhombus.macros.math import max, min


from .continents import continents_noise
from .island_layers import layer_depth_bottom, layer_depth_top

y = coords.y()

oceanic_offset = spline(
    coordinate=continents_noise,
    points=[
        (-1.8,    0.9875, 0),
        (-1.1,    0.75,   0),
        (-1.0,    0.65,   0),
        (-0.95,   0.525,  0),
        (-0.9,    0.4,    0),
        (-0.85,   0.35,   0),
        (-0.825,  0.25,   0),
        (-0.79,   0.15,   0),
        (-0.775, -0.1,    0)
    ]
)

islands_oceanic_FINAL = (
    when(coords.y()).atleast_but_less(0.0, 64.0).then(
        y_clamped_gradient(from_y=0, to_y=64, from_value=-1.0, to_value=0.0) + oceanic_offset)
    .otherwise(-0.01)
)

islands_FINAL = cache_once(
    when(y).atleast_but_less(-64.0, 0.0).then(
        max(
            layer_depth_bottom(1),
            layer_depth_bottom(2)
        )
    ).elsewhen(y).atleast_but_less(0.0, 48.0).then(
        max(
            layer_depth_top(1),
            layer_depth_bottom(2),
            layer_depth_bottom(3)
        )
    ).elsewhen(y).atleast_but_less(48.0, 96.0).then(
        max(
            layer_depth_top(1),
            layer_depth_top(2),
            layer_depth_bottom(3),
            layer_depth_bottom(4)
        )
    ).elsewhen(y).atleast_but_less(96.0, 144.0).then(
        max(
            layer_depth_top(2),
            layer_depth_top(3),
            layer_depth_bottom(4),
            layer_depth_bottom(5)
        )
    ).elsewhen(y).atleast_but_less(144.0, 192.0).then(
        max(
            layer_depth_top(3),
            layer_depth_top(4),
            layer_depth_bottom(5)
        )
    ).elsewhen(y).atleast_but_less(192.0, 256.0).then(
        max(
            layer_depth_top(4),
            layer_depth_top(5)
        )
    ).otherwise(
        -0.1
    )
)
