#!/usr/bin/env python3
"""
ASCII Draw CLI Tool
A command-line tool to draw ASCII art images to the terminal.
"""

import argparse
import sys


def read_ascii_file(filepath):
    """Read ASCII art from a file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)


def draw_rectangle(width, height, char='*'):
    """Generate a rectangle ASCII art."""
    if width < 2 or height < 2:
        print("Error: Width and height must be at least 2", file=sys.stderr)
        return None
    
    lines = []
    # Top border
    lines.append(char * width)
    # Middle rows
    for _ in range(height - 2):
        lines.append(char + ' ' * (width - 2) + char)
    # Bottom border
    lines.append(char * width)
    
    return '\n'.join(lines)


def draw_triangle(size, char='*'):
    """Generate a triangle ASCII art."""
    if size < 1:
        print("Error: Size must be at least 1", file=sys.stderr)
        return None
    
    lines = []
    for i in range(size):
        spaces = ' ' * (size - i - 1)
        stars = char * (2 * i + 1)
        lines.append(spaces + stars)
    
    return '\n'.join(lines)


def draw_diamond(size, char='*'):
    """Generate a diamond ASCII art."""
    if size < 1:
        print("Error: Size must be at least 1", file=sys.stderr)
        return None
    
    lines = []
    # Top half including middle
    for i in range(size):
        spaces = ' ' * (size - i - 1)
        stars = char * (2 * i + 1)
        lines.append(spaces + stars)
    
    # Bottom half
    for i in range(size - 2, -1, -1):
        spaces = ' ' * (size - i - 1)
        stars = char * (2 * i + 1)
        lines.append(spaces + stars)
    
    return '\n'.join(lines)


def main():
    """Main entry point for the CLI tool."""
    parser = argparse.ArgumentParser(
        description='Draw ASCII art images to the terminal',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s -f art.txt              Draw ASCII art from file
  %(prog)s --rectangle 20 10       Draw a 20x10 rectangle
  %(prog)s --triangle 5            Draw a triangle of size 5
  %(prog)s --diamond 4 -c '#'      Draw a diamond of size 4 with '#' character
        """
    )
    
    # File input
    parser.add_argument('-f', '--file', 
                       help='Path to ASCII art file to display')
    
    # Shape generation
    parser.add_argument('--rectangle', nargs=2, type=int, metavar=('WIDTH', 'HEIGHT'),
                       help='Draw a rectangle with given width and height')
    parser.add_argument('--triangle', type=int, metavar='SIZE',
                       help='Draw a triangle with given size')
    parser.add_argument('--diamond', type=int, metavar='SIZE',
                       help='Draw a diamond with given size')
    
    # Character option
    parser.add_argument('-c', '--char', default='*',
                       help='Character to use for drawing shapes (default: *)')
    
    args = parser.parse_args()
    
    # Check if at least one option is provided
    if not any([args.file, args.rectangle, args.triangle, args.diamond]):
        parser.print_help()
        sys.exit(1)
    
    # Process file input
    if args.file:
        ascii_art = read_ascii_file(args.file)
        print(ascii_art)
    
    # Process shape generation
    if args.rectangle:
        width, height = args.rectangle
        result = draw_rectangle(width, height, args.char)
        if result:
            print(result)
    
    if args.triangle:
        result = draw_triangle(args.triangle, args.char)
        if result:
            print(result)
    
    if args.diamond:
        result = draw_diamond(args.diamond, args.char)
        if result:
            print(result)


if __name__ == '__main__':
    main()
