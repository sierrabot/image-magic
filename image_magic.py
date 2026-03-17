#!/usr/bin/env python3
"""
Image Magic: Remove background from PNG and colorize the foreground.
"""
import argparse
from rembg import remove
from PIL import Image
from PIL import ImageOps

COLORS = {
    'red': (255, 0, 0),
    'blue': (0, 0, 255),
    'green': (0, 255, 0),
    'purple': (128, 0, 128),
    'yellow': (255, 255, 0),
}

def tint_foreground(img, color):
    """Tint opaque pixels with the given color, preserve transparency."""
    r, g, b = color
    data = list(img.getdata())
    new_data = []
    for item in data:
        if item[3] == 0:  # Transparent
            new_data.append(item)
        else:
            # Solid tint for foreground
            new_data.append((r, g, b, 255))
    return Image.frombytes('RGBA', img.size, bytes(new_data))

def main():
    parser = argparse.ArgumentParser(description='Remove BG and colorize PNG foreground.')
    parser.add_argument('input', help='Input PNG file')
    parser.add_argument('output', help='Output PNG file')
    parser.add_argument('--color', choices=COLORS.keys(), default='blue',
                        help='Foreground color (default: blue)')
    args = parser.parse_args()

    input_img = Image.open(args.input)
    # Remove background
    no_bg = remove(input_img)
    
    # Ensure RGBA
    if no_bg.mode != 'RGBA':
        no_bg = no_bg.convert('RGBA')
    
    # Tint foreground
    tinted = tint_foreground(no_bg, COLORS[args.color])
    
    tinted.save(args.output, 'PNG')
    print(f'Saved {args.output}')

if __name__ == '__main__':
    main()