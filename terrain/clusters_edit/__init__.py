from .y import y
from .reducer import reducer, reducer_noise_param, reducer_noise
from .island_layers import layer_noise, get_islands_noise
from .ridges import ridges_levels

CONFIGS = {
    "aetherial_islands": {
        "layers": 5,
        "y_starts": [-8, 40, 88, 136, 184],
        "cutoff": 0.125,
        "reducer_range": (0.0, 0.2)
    },
    "angel_islands": {
        "layers": 3,
        "y_starts": [136, 184, 232],
        "cutoff": 0.075,
        "reducer_range": (-0.2, 0.4)
    },
    "skylands": {
        "layers": 5,
        "y_starts": [-8, 40, 88, 136, 184],
        "cutoff": 0.125,
        "reducer_range": (0.0, 0.2)
    },
    "skylands_over_the_sea": {
        "layers": 4,
        "y_starts": [136, 184, 232, 280],
        "cutoff": 0.125,
        "reducer_range": (0.0, 0.2)
    }
}

density_functions = {
    "skylands_reducer:reducer": reducer,
    "skylands_reducer:noise": reducer_noise
}
noises = {
    "skylands_reducer:reducer": reducer_noise_param
}

for ns, config in CONFIGS.items():
    density_functions[f"{ns}:y"] = y
    
    noises[f"{ns}:islands"] = get_islands_noise(ns)
    
    for layer in range(1, config["layers"] + 1):
        density_functions[f"{ns}:islands/layer{layer}/noise"] = layer_noise(ns, layer)
        
    density_functions[f"{ns}:ridges/levels"] = ridges_levels(ns, config["y_starts"], config["cutoff"], config["reducer_range"])
