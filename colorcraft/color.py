"""Color conversion and manipulation utilities."""

import colorsys
import random
import re
from dataclasses import dataclass


@dataclass
class Color:
    """Represents a color with multiple format conversions."""
    
    r: int
    g: int
    b: int
    
    @classmethod
    def from_hex(cls, hex_str: str) -> "Color":
        """Parse a hex color string like '#3498db' or '3498db'."""
        hex_str = hex_str.lstrip("#")
        if len(hex_str) == 3:
            hex_str = "".join(c * 2 for c in hex_str)
        if not re.match(r"^[0-9a-fA-F]{6}$", hex_str):
            raise ValueError(f"Invalid hex color: {hex_str}")
        return cls(
            r=int(hex_str[0:2], 16),
            g=int(hex_str[2:4], 16),
            b=int(hex_str[4:6], 16),
        )
    
    @classmethod
    def from_hsl(cls, h: float, s: float, l: float) -> "Color":
        """Create from HSL values (h: 0-360, s: 0-100, l: 0-100)."""
        r, g, b = colorsys.hls_to_rgb(h / 360, l / 100, s / 100)
        return cls(r=round(r * 255), g=round(g * 255), b=round(b * 255))
    
    @classmethod
    def random(cls) -> "Color":
        """Generate a random color."""
        return cls(r=random.randint(0, 255), g=random.randint(0, 255), b=random.randint(0, 255))
    
    @property
    def hex(self) -> str:
        return f"#{self.r:02x}{self.g:02x}{self.b:02x}"
    
    @property
    def rgb(self) -> tuple[int, int, int]:
        return (self.r, self.g, self.b)
    
    @property
    def hsl(self) -> tuple[float, float, float]:
        """Return (hue 0-360, saturation 0-100, lightness 0-100)."""
        h, l, s = colorsys.rgb_to_hls(self.r / 255, self.g / 255, self.b / 255)
        return (round(h * 360, 1), round(s * 100, 1), round(l * 100, 1))
    
    @property
    def luminance(self) -> float:
        """Relative luminance per WCAG 2.0."""
        def linearize(c: int) -> float:
            v = c / 255
            return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
        return 0.2126 * linearize(self.r) + 0.7152 * linearize(self.g) + 0.0722 * linearize(self.b)
    
    def contrast_ratio(self, other: "Color") -> float:
        """WCAG contrast ratio between two colors."""
        l1 = max(self.luminance, other.luminance)
        l2 = min(self.luminance, other.luminance)
        return (l1 + 0.05) / (l2 + 0.05)
    
    def wcag_rating(self, other: "Color") -> str:
        """WCAG accessibility rating: AAA, AA, A, or Fail."""
        ratio = self.contrast_ratio(other)
        if ratio >= 7:
            return "AAA"
        elif ratio >= 4.5:
            return "AA"
        elif ratio >= 3:
            return "A (large text only)"
        return "Fail"
    
    def with_lightness(self, lightness: float) -> "Color":
        """Return a new color with adjusted lightness (0-100)."""
        h, _, s = self.hsl
        return Color.from_hsl(h, s, lightness)
    
    def __str__(self) -> str:
        return self.hex
