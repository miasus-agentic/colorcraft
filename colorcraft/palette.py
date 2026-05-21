"""Palette generation algorithms."""

from enum import Enum
from typing import List

from .color import Color


class PaletteType(str, Enum):
    COMPLEMENTARY = "complementary"
    ANALOGOUS = "analogous"
    TRIADIC = "triadic"
    SPLIT_COMPLEMENTARY = "split-complementary"
    MONOCHROMATIC = "monochromatic"


def generate_palette(base: Color, palette_type: PaletteType, steps: int = 5) -> List[Color]:
    """Generate a harmonious color palette from a base color."""
    h, s, l = base.hsl
    
    if palette_type == PaletteType.COMPLEMENTARY:
        comp_h = (h + 180) % 360
        return [
            base,
            Color.from_hsl(comp_h, s, l),
            Color.from_hsl(h, max(s - 20, 0), min(l + 20, 100)),
            Color.from_hsl(comp_h, max(s - 20, 0), min(l + 20, 100)),
            Color.from_hsl(h, min(s + 10, 100), max(l - 15, 0)),
        ]
    
    elif palette_type == PaletteType.ANALOGOUS:
        angles = [-30, -15, 0, 15, 30]
        return [Color.from_hsl((h + a) % 360, s, l) for a in angles]
    
    elif palette_type == PaletteType.TRIADIC:
        return [
            base,
            Color.from_hsl((h + 120) % 360, s, l),
            Color.from_hsl((h + 240) % 360, s, l),
            Color.from_hsl(h, max(s - 25, 0), min(l + 25, 100)),
            Color.from_hsl((h + 120) % 360, max(s - 25, 0), min(l + 25, 100)),
        ]
    
    elif palette_type == PaletteType.SPLIT_COMPLEMENTARY:
        return [
            base,
            Color.from_hsl((h + 150) % 360, s, l),
            Color.from_hsl((h + 210) % 360, s, l),
            Color.from_hsl(h, max(s - 15, 0), min(l + 15, 100)),
            Color.from_hsl((h + 180) % 360, max(s - 30, 0), min(l + 30, 100)),
        ]
    
    elif palette_type == PaletteType.MONOCHROMATIC:
        lightnesses = [max(l - 30, 5), max(l - 15, 10), l, min(l + 15, 90), min(l + 30, 95)]
        return [Color.from_hsl(h, s, lv) for lv in lightnesses]
    
    return [base]
