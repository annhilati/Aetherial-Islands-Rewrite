import beet

from .noise_router import FINAL_DESTINY

def beet_default(ctx: beet.Context):
    
    FINAL_DESTINY.inject(ctx.data, "aetherial_islands:terrain/final")