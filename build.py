import beet, rhombus

from terrain.noise_router import FINAL_DESTINY, RIDGES, EROSION, TEMPERATURE, VEGETATION, CONTINENTS_3D, DEPTH

entry_points: dict[str, rhombus.Density] = {
    "aetherial_islands:terrain/final":  FINAL_DESTINY,
    "aetherial_islands:temperature":    TEMPERATURE,
    "aetherial_islands:vegetation":     VEGETATION,
    "aetherial_islands:continents/3d":  CONTINENTS_3D,
    "aetherial_islands:erosion":        EROSION,
    "aetherial_islands:depth":          DEPTH,
    "aetherial_islands:ridges/final":   RIDGES,
}

def beet_default(ctx: beet.Context):
    
    for id, density in entry_points.items():
        density.inject(ctx.data, id)
    ...
    
if __name__ == "__main__":
    
    from rhombus.preview.service import start_service
    import pathlib
    
    start_service(pathlib.Path.cwd(), *((id, density) for id, density in entry_points.items()))