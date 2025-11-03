# asci-draw

A command-line tool to draw ASCII art images to the terminal.

## Features

- Display ASCII art from text files
- Generate geometric shapes (rectangles, triangles, diamonds)
- Customize the drawing character
- Simple and easy-to-use CLI interface

## Installation

### Using pip (after cloning)

```bash
git clone https://github.com/np2023v2/asci-draw.git
cd asci-draw
pip install -e .
```

### Direct usage (without installation)

```bash
python3 asci_draw.py [options]
```

## Usage

### Display ASCII art from a file

```bash
asci-draw -f examples/cat.txt
# or without installation:
python3 asci_draw.py -f examples/cat.txt
```

### Generate shapes

#### Rectangle
```bash
asci-draw --rectangle 20 10
# Creates a 20x10 rectangle
```

#### Triangle
```bash
asci-draw --triangle 5
# Creates a triangle of size 5
```

#### Diamond
```bash
asci-draw --diamond 4
# Creates a diamond of size 4
```

### Customize drawing character

```bash
asci-draw --triangle 5 -c '#'
# Creates a triangle using '#' instead of '*'
```

### Multiple shapes at once

```bash
asci-draw --rectangle 10 5 --triangle 3
# Displays both a rectangle and triangle
```

## Examples

The `examples/` directory contains sample ASCII art files:
- `cat.txt` - A cute ASCII cat
- `house.txt` - A simple house
- `tree.txt` - A Christmas tree

## Command-line Options

```
-f, --file FILE          Path to ASCII art file to display
--rectangle WIDTH HEIGHT Draw a rectangle with given width and height
--triangle SIZE          Draw a triangle with given size
--diamond SIZE           Draw a diamond with given size
-c, --char CHAR          Character to use for drawing shapes (default: *)
-h, --help              Show help message
```

## Requirements

- Python 3.6 or higher
- No external dependencies required

## License

MIT