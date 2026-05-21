"""CLI entry point for ColorCraft."""

import argparse
import sys

from .color import Color
from .formatters import FORMATTERS
from .palette import PaletteType, generate_palette


def cmd_palette(args):
    """Generate and display a palette."""
    try:
        base = Color.from_hex(args.color)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    palette_type = PaletteType(args.type)
    colors = generate_palette(base, palette_type)
    
    formatter = FORMATTERS[args.format]
    print(formatter(colors, args.type))


def cmd_info(args):
    """Show detailed color information."""
    try:
        c = Color.from_hex(args.color)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    h, s, l = c.hsl
    block = f"\033[48;2;{c.r};{c.g};{c.b}m        \033[0m"
    
    print(f"\n  Color Info: {c.hex.upper()}\n")
    print(f"  {block}")
    print(f"  HEX : {c.hex.upper()}")
    print(f"  RGB : rgb({c.r}, {c.g}, {c.b})")
    print(f"  HSL : hsl({h}°, {s}%, {l}%)")
    print(f"  Relative Luminance: {c.luminance:.4f}")
    print()


def cmd_random(args):
    """Generate a random palette."""
    import random
    if args.seed is not None:
        random.seed(args.seed)
    
    base = Color.random()
    palette_type = PaletteType(args.type)
    colors = generate_palette(base, palette_type)
    
    formatter = FORMATTERS[args.format]
    print(f"  Seed color: {base.hex.upper()}")
    print(formatter(colors, args.type))


def cmd_contrast(args):
    """Check contrast between two colors."""
    try:
        c1 = Color.from_hex(args.color1)
        c2 = Color.from_hex(args.color2)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    ratio = c1.contrast_ratio(c2)
    rating = c1.wcag_rating(c2)
    
    print(f"\n  Contrast Check\n")
    print(f"  Color 1: {c1.hex.upper()}")
    print(f"  Color 2: {c2.hex.upper()}")
    print(f"  Ratio  : {ratio:.2f}:1")
    print(f"  WCAG   : {rating}")
    print()


def main():
    parser = argparse.ArgumentParser(
        prog="colorcraft",
        description="🎨 ColorCraft — Generate harmonious color palettes from any hex color.",
    )
    sub = parser.add_subparsers(dest="command")
    
    # palette
    p = sub.add_parser("palette", help="Generate a color palette")
    p.add_argument("color", help="Base hex color (e.g. '#3498db')")
    p.add_argument("-t", "--type", choices=[t.value for t in PaletteType], default="complementary", help="Palette type")
    p.add_argument("-f", "--format", choices=list(FORMATTERS.keys()), default="terminal", help="Output format")
    
    # info
    p = sub.add_parser("info", help="Show color information")
    p.add_argument("color", help="Hex color to inspect")
    
    # random
    p = sub.add_parser("random", help="Generate a random palette")
    p.add_argument("-t", "--type", choices=[t.value for t in PaletteType], default="triadic", help="Palette type")
    p.add_argument("-f", "--format", choices=list(FORMATTERS.keys()), default="terminal", help="Output format")
    p.add_argument("-s", "--seed", type=int, help="Random seed for reproducibility")
    
    # contrast
    p = sub.add_parser("contrast", help="Check contrast ratio between two colors")
    p.add_argument("color1", help="First hex color")
    p.add_argument("color2", help="Second hex color")
    
    args = parser.parse_args()
    
    if args.command is None:
        parser.print_help()
        sys.exit(0)
    
    cmds = {
        "palette": cmd_palette,
        "info": cmd_info,
        "random": cmd_random,
        "contrast": cmd_contrast,
    }
    cmds[args.command](args)


if __name__ == "__main__":
    main()
