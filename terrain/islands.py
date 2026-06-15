from rhombus import *
from rhombus.macros.conditional import when

from .continents import continents_noise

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

islands_final = Density.partitioned(cache_once(range_choice(input=y, max_exclusive=0.0, min_inclusive=-64.0, when_in_range=max("aetherial_islands:islands/layer1/depth_bottom", "aetherial_islands:islands/layer2/depth_bottom"), when_out_of_range=range_choice(input=y, max_exclusive=48.0, min_inclusive=0.0, when_in_range=max("aetherial_islands:islands/layer1/depth_top", max("aetherial_islands:islands/layer2/depth_bottom", "aetherial_islands:islands/layer3/depth_bottom")), when_out_of_range=range_choice(input=y, max_exclusive=96.0, min_inclusive=48.0, when_in_range=max("aetherial_islands:islands/layer1/depth_top", max("aetherial_islands:islands/layer2/depth_top", max("aetherial_islands:islands/layer3/depth_bottom", "aetherial_islands:islands/layer4/depth_bottom"))), when_out_of_range=range_choice(input=y, max_exclusive=144.0, min_inclusive=96.0, when_in_range=max("aetherial_islands:islands/layer2/depth_top", max("aetherial_islands:islands/layer3/depth_top", max("aetherial_islands:islands/layer4/depth_bottom", "aetherial_islands:islands/layer5/depth_bottom"))), when_out_of_range=range_choice(input=y, max_exclusive=192.0, min_inclusive=144.0, when_in_range=max("aetherial_islands:islands/layer3/depth_top", max("aetherial_islands:islands/layer4/depth_top", "aetherial_islands:islands/layer5/depth_bottom")), when_out_of_range=range_choice(input=y, max_exclusive=256.0, min_inclusive=192.0, when_in_range=max("aetherial_islands:islands/layer4/depth_top", "aetherial_islands:islands/layer5/depth_top"), when_out_of_range=-0.1))))))))