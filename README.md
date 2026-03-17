# Image Magic

Remove background from PNG and colorize the foreground.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python image_magic.py input.png output.png [--color red|blue|green|purple|yellow]
```

### Examples

```bash
python image_magic.py photo.png processed.png --color red
```

The script uses `rembg` for background removal and Pillow's `ImageOps.colorize` for tinting the foreground while preserving transparency.