from rhombus import *
from typing import List, Tuple

def _ridge_layer_spline(namespace: str, layer: int, cutoff: float):
    return spline(
        coordinate=Density.refer(f"{namespace}:islands/layer{layer}/noise"),
        points=[
            (0, 0.0, 0),
            (cutoff, 0.0, 0),
            (cutoff, 1.0, 0)
        ]
    )

def ridges_levels(namespace: str, y_starts: List[int], cutoff: float, reducer_range: Tuple[float, float]):
    y_coord = Density.refer(f"{namespace}:y")
    
    points = []
    for layer, y_start in enumerate(y_starts, 1):
        points.extend([
            (y_start, 0.0, 0),
            (y_start, _ridge_layer_spline(namespace, layer, cutoff), 0),
            (y_start + 16, _ridge_layer_spline(namespace, layer, cutoff), 0),
            (y_start + 16, 0.0, 0)
        ])
        
    levels_spline = spline(
        coordinate=y_coord,
        points=points
    )
    
    reducer_start, reducer_end = reducer_range
    
    return spline(
        coordinate=Density.refer("skylands_reducer:noise"),
        points=[
            (reducer_start, 0.0, 0),
            (reducer_end, levels_spline, 0)
        ]
    )
