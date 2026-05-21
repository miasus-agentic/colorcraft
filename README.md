# 🎨 ColorCraft

A command-line color palette generator. Generate beautiful, harmonious color palettes from any hex color.

## Features

- Generate **complementary**, **analogous**, **triadic**, **split-complementary**, and **monochromatic** palettes
- Preview colors in terminal with ANSI true-color
- Export palettes as **CSS variables**, **Tailwind config**, **SCSS variables**, or **JSON**
- Get **contrast ratios** and **WCAG accessibility** ratings
- Random palette generation with seed support
- Color information: HSL, RGB, HEX conversions

## Installation

```bash
git clone https://github.com/miasus-agentic/colorcraft.git
cd colorcraft
pip install -e .
```

## Usage

```bash
# Generate a complementary palette from a hex color
colorcraft palette "#3498db" --type complementary

# Generate an analogous palette and export as CSS
colorcraft palette "#e74c3c" --type analogous --format css

# Get color info
colorcraft info "#2ecc71"

# Generate a random harmonious palette
colorcraft random --type triadic

# Check contrast between two colors
colorcraft contrast "#000000" "#ffffff"

# Export as Tailwind config
colorcraft palette "#9b59b6" --type monochromatic --format tailwind
```

## Palette Types

| Type | Description |
|------|-------------|
| `complementary` | Colors opposite on the color wheel |
| `analogous` | Colors adjacent on the color wheel |
| `triadic` | Three evenly spaced colors |
| `split-complementary` | Base + two adjacent to complement |
| `monochromatic` | Variations of a single hue |

## Output Formats

- `terminal` (default) — ANSI true-color preview in terminal
- `css` — CSS custom properties
- `scss` — SCSS variables
- `tailwind` — Tailwind CSS config snippet
- `json` — Raw JSON data

## License

MIT
