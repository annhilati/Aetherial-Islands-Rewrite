import beet, rhombus, beet.contrib.worldgen
from rhombus.std.builtin import DatapackResourceConfig

from terrain.noise_router import FINAL_DESTINY, RIDGES, EROSION, TEMPERATURE, VEGETATION, CONTINENTS_3D, DEPTH

rhombus.rho.datapack_version = 80

density_functions: dict[str, rhombus.Density] = {
    "aetherial_islands:terrain/final":  FINAL_DESTINY,
    "aetherial_islands:temperature":    TEMPERATURE,
    "aetherial_islands:vegetation":     VEGETATION,
    "aetherial_islands:continents/3d":  CONTINENTS_3D,
    "aetherial_islands:erosion":        EROSION,
    "aetherial_islands:depth":          DEPTH,
    "aetherial_islands:ridges/final":   RIDGES,
}

resources: dict[str, DatapackResourceConfig] = {
    "minecraft:badlands_pillar": rhombus.Noise(0, [0]).named("minecraft:badlands_pillar")
}

def beet_default(ctx: beet.Context):
    dp = ctx.data
    
    for id, density in density_functions.items():
        density.implement(dp, id)

    for id, resource in resources.items():
        resource.implement(dp, id)
            
            
if __name__ == "__main__":
       
    rhombus.preview.serve(
        *((id, density) for id, density in density_functions.items()),
        *((id, resource) for id, resource in resources.items()),
    )