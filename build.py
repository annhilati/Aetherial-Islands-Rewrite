import beet, rhombus, rhombus.core, beet.contrib.worldgen

from terrain.noise_router import FINAL_DESTINY, RIDGES, EROSION, TEMPERATURE, VEGETATION, CONTINENTS_3D, DEPTH

density_functions: dict[str, rhombus.Density] = {
    "aetherial_islands:terrain/final":  FINAL_DESTINY,
    "aetherial_islands:temperature":    TEMPERATURE,
    "aetherial_islands:vegetation":     VEGETATION,
    "aetherial_islands:continents/3d":  CONTINENTS_3D,
    "aetherial_islands:erosion":        EROSION,
    "aetherial_islands:depth":          DEPTH,
    "aetherial_islands:ridges/final":   RIDGES,
}

resources: dict[str, rhombus.core.DatapackResource] = {
    "minecraft:badlands_pillar": rhombus.Noise.fileclass(rhombus.Noise(0, [0]).as_dict())
}

def beet_default(ctx: beet.Context):
    
    for id, density in density_functions.items():
        density.implement(ctx.data, id)

    for id, resource in resources.items():
        ctx.data[id] = resource.fileclass(resource.as_dict())
            
if __name__ == "__main__":
       
    rhombus.preview.serve(
        *((id, density) for id, density in density_functions.items()),
        *((id, resource) for id, resource in resources.items()),
    )