#!/usr/bin/env python3
"""
SlidePilot - Lightweight Terminal Markdown Slide Presentation Engine
轻量级终端Markdown幻灯片智能演示引擎

Usage:
    slidepilot <markdown_file> [options]

Options:
    -t, --theme THEME    Color theme (dark, light, ocean, forest, sunset, monokai)
    -l, --list-themes    List available themes
    -e, --export FILE    Export to HTML file
    -i, --info           Show presentation info
    -v, --version        Show version
    -h, --help           Show help
"""

import sys
import os
import argparse

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src import __version__
from src.parser import MarkdownParser
from src.themes import ThemeEngine
from src.engine import PresentationEngine
from src.exporter import HTMLExporter


def create_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="slidepilot",
        description="🎬 SlidePilot - Lightweight Terminal Markdown Slide Presentation Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        add_help=False,
        epilog="""
Examples:
  slidepilot presentation.md          Start presentation
  slidepilot slides.md -t ocean       Use ocean theme
  slidepilot slides.md -e output.html Export to HTML
  slidepilot -l                       List available themes

Keyboard Controls (during presentation):
  ←/→ or H/L     Previous/Next slide
  Space/Enter     Next slide
  Home/End        First/Last slide
  G               Go to slide number
  T               Switch theme
  B               Blank screen (pause)
  N               Toggle speaker notes
  R               Reset timer
  F/O             Slide overview
  E               Export to HTML
  ?               Show help
  Q/Esc           Quit
        """
    )

    parser.add_argument(
        "file",
        nargs="?",
        help="Path to markdown presentation file"
    )
    parser.add_argument(
        "-t", "--theme",
        default="dark",
        choices=["dark", "light", "ocean", "forest", "sunset", "monokai"],
        help="Color theme (default: dark)"
    )
    parser.add_argument(
        "-l", "--list-themes",
        action="store_true",
        help="List all available themes"
    )
    parser.add_argument(
        "-e", "--export",
        metavar="FILE",
        help="Export presentation to HTML file"
    )
    parser.add_argument(
        "-i", "--info",
        action="store_true",
        help="Show presentation info without starting"
    )
    parser.add_argument(
        "-v", "--version",
        action="store_true",
        help="Show version"
    )
    parser.add_argument(
        "-h", "--help",
        action="help",
        help="Show this help message"
    )

    return parser


def list_themes():
    """Display all available themes."""
    engine = ThemeEngine()
    themes = engine.list_themes()

    print("\n  🎨 Available Themes\n")
    print(f"  {'Name':<12} {'Description':<30}")
    print(f"  {'─' * 12} {'─' * 30}")

    for name in themes:
        info = engine.get_theme_info(name)
        desc = info.get('name', name) if info else name
        marker = " (default)" if name == "dark" else ""
        print(f"  {name:<12} {desc}{marker}")

    print(f"\n  Usage: slidepilot presentation.md -t <theme_name>")
    print()


def show_info(filepath: str):
    """Show information about a presentation file."""
    if not os.path.exists(filepath):
        print(f"  ❌ Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)

    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()

    parser = MarkdownParser()
    slides = parser.parse(text)

    print(f"\n  📊 Presentation Info: {filepath}\n")
    print(f"  📄 Total slides:    {len(slides)}")
    print(f"  📝 File size:       {os.path.getsize(filepath):,} bytes")
    print(f"  📐 File encoding:   UTF-8")

    if slides:
        print(f"\n  📋 Slide Overview:\n")
        for i, slide in enumerate(slides):
            title = slide.title[:50] if slide.title else "(untitled)"
            block_types = [b.block_type for b in slide.blocks]
            blocks_str = ", ".join(set(block_types)) if block_types else "empty"
            print(f"    {i + 1:2d}. {title:<50} [{blocks_str}]")

    print()


def export_html(filepath: str, output_path: str, theme: str):
    """Export a presentation to HTML."""
    if not os.path.exists(filepath):
        print(f"  ❌ Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)

    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()

    parser = MarkdownParser()
    slides = parser.parse(text)

    if not slides:
        print("  ❌ Error: No slides found in the file.", file=sys.stderr)
        sys.exit(1)

    exporter = HTMLExporter(theme)
    html = exporter.export(slides, title=os.path.basename(filepath))

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)

    abs_path = os.path.abspath(output_path)
    print(f"\n  ✅ Presentation exported successfully!")
    print(f"  📁 Output: {abs_path}")
    print(f"  📄 Slides: {len(slides)}")
    print(f"  🎨 Theme:  {theme}")
    print(f"  📐 Size:   {os.path.getsize(output_path):,} bytes")
    print()


def main():
    """Main entry point."""
    parser = create_parser()
    args = parser.parse_args()

    # Handle flags that don't require a file
    if args.list_themes:
        list_themes()
        return

    if args.version:
        print(f"SlidePilot v{__version__}")
        print()
        return

    # File is required for remaining commands
    if not args.file:
        parser.print_help()
        sys.exit(1)

    # Show info
    if args.info:
        show_info(args.file)
        return

    # Export to HTML
    if args.export:
        export_html(args.file, args.export, args.theme)
        return

    # Start presentation
    if not os.path.exists(args.file):
        print(f"  ❌ Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    try:
        engine = PresentationEngine(markdown_path=args.file, theme=args.theme)
        engine.start()
    except KeyboardInterrupt:
        print("\n  👋 Presentation ended.")
    except Exception as e:
        print(f"\n  ❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
