import beet

from terrain.noise_router import FINAL_DESTINY, RIDGES, EROSION, TEMPERATURE, VEGETATION, CONTINENTS_3D, DEPTH
from terrain.ridges import ridges_noise


def beet_default(ctx: beet.Context):
    
    FINAL_DESTINY.inject(ctx.data, "aetherial_islands:terrain/final")
    TEMPERATURE  .inject(ctx.data, "aetherial_islands:temperature")
    VEGETATION   .inject(ctx.data, "aetherial_islands:vegetation")
    CONTINENTS_3D.inject(ctx.data, "aetherial_islands:continents/3d")
    EROSION      .inject(ctx.data, "aetherial_islands:erosion")
    DEPTH        .inject(ctx.data, "aetherial_islands:depth")
    RIDGES       .inject(ctx.data, "aetherial_islands:ridges/final")
    
    ridges_noise .inject(ctx.data, "aetherial_islands:ridges/noise")
        # This has to be set here so the reference in island_layers.layer_offset_top works.
        # But why the latter is needed is completely unknown. If we use the ridges_noise Density
        # value directly, it results in generating monoliths.