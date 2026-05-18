"""
Presentation engine - Core presentation controller with keyboard navigation,
timer, and slide management.
"""

import sys
import os
import time
import select
import tty
import termios
from datetime import datetime, timedelta
from typing import Optional, List, Callable

from .parser import MarkdownParser, Slide
from .themes import ThemeEngine
from .renderer import TerminalRenderer


class PresentationEngine:
    """Core presentation engine that manages the slide show."""

    def __init__(self, markdown_path: str = None, markdown_text: str = None,
                 theme: str = "dark"):
        self.parser = MarkdownParser()
        self.theme_engine = ThemeEngine(theme)
        self.renderer = TerminalRenderer(self.theme_engine.colors)
        self.slides: List[Slide] = []
        self.current_slide = 0
        self.start_time: Optional[datetime] = None
        self.pause_time: Optional[datetime] = None
        self.total_pause = timedelta(0)
        self.is_blank = False
        self.show_notes = False
        self.show_help = False
        self.show_overview = False
        self.is_running = True
        self._on_key_callbacks: List[Callable] = []

        # Load content
        if markdown_text:
            self._load_text(markdown_text)
        elif markdown_path:
            self._load_file(markdown_path)

    def _load_file(self, path: str):
        """Load and parse a markdown file."""
        if not os.path.exists(path):
            print(f"Error: File not found: {path}", file=sys.stderr)
            sys.exit(1)
        with open(path, 'r', encoding='utf-8') as f:
            text = f.read()
        self._load_text(text)

    def _load_text(self, text: str):
        """Parse markdown text into slides."""
        self.slides = self.parser.parse(text)
        if not self.slides:
            print("Error: No slides found in the markdown content.", file=sys.stderr)
            sys.exit(1)

    def start(self):
        """Start the presentation."""
        self.start_time = datetime.now()
        self.current_slide = 0
        self._run_presentation()

    def _run_presentation(self):
        """Main presentation loop."""
        # Save terminal state
        old_settings = termios.tcgetattr(sys.stdin)
        try:
            tty.setcbreak(sys.stdin.fileno())
            self._presentation_loop()
        finally:
            # Restore terminal
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
            self.renderer.clear_screen()
            print(f"\033[?25h", end="")  # Show cursor

    def _presentation_loop(self):
        """Main loop for rendering and handling input."""
        print("\033[?25l", end="")  # Hide cursor

        while self.is_running:
            self.renderer.clear_screen()

            if self.show_help:
                output = self.renderer.render_help()
            elif self.show_overview:
                output = self.renderer.render_overview(self.slides, self.current_slide)
            elif self.is_blank:
                output = ""
            else:
                timer_str = self._get_timer_string()
                output = self.renderer.render_slide(
                    self.slides[self.current_slide],
                    self.current_slide + 1,
                    len(self.slides),
                    timer_str,
                    self.show_notes
                )

            # Add notes overlay if enabled
            if self.show_notes and not self.show_help and not self.show_overview:
                slide = self.slides[self.current_slide]
                if slide.notes:
                    output += f"\n\n  {self.theme_engine.colors.dim}📝 Notes: {slide.notes}{self.theme_engine.colors.reset}"

            print(output, flush=True)

            # Wait for input
            self._wait_for_input()

    def _wait_for_input(self):
        """Wait for keyboard input with a small timeout for timer updates."""
        # Use select to check for input availability
        ready, _, _ = select.select([sys.stdin], [], [], 0.5)
        if ready:
            key = sys.stdin.read(1)
            self._handle_key(key)

    def _handle_key(self, key: str):
        """Handle a single key press."""
        # Handle escape sequences
        if key == '\x1b':
            ready, _, _ = select.select([sys.stdin], [], [], 0.1)
            if ready:
                next_key = sys.stdin.read(1)
                if next_key == '[':
                    ready2, _, _ = select.select([sys.stdin], [], [], 0.1)
                    if ready2:
                        arrow = sys.stdin.read(1)
                        if arrow == 'D':  # Left arrow
                            self._prev_slide()
                        elif arrow == 'C':  # Right arrow
                            self._next_slide()
                        elif arrow == '5':  # Home
                            self._go_to_slide(0)
                        elif arrow == '6':  # End
                            self._go_to_slide(len(self.slides) - 1)
                    return
            # Plain Escape
            self.is_running = False
            return

        if key in ('q', 'Q'):
            self.is_running = False
        elif key == ' ' or key == '\n':
            self._next_slide()
        elif key == 'h' or key == 'H':
            self._prev_slide()
        elif key == 'l' or key == 'L':
            self._next_slide()
        elif key == 'j' or key == 'J':
            if self.show_overview:
                self._next_slide()
        elif key == 'k' or key == 'K':
            if self.show_overview:
                self._prev_slide()
        elif key == 'g' or key == 'G':
            self._prompt_goto()
        elif key == 't' or key == 'T':
            self._cycle_theme()
        elif key == 'b' or key == 'B':
            self.is_blank = not self.is_blank
        elif key == 'n' or key == 'N':
            self.show_notes = not self.show_notes
        elif key == 'r' or key == 'R':
            self._reset_timer()
        elif key == 'f' or key == 'F':
            self.show_overview = not self.show_overview
        elif key == 'o' or key == 'O':
            self.show_overview = not self.show_overview
        elif key == '?':
            self.show_help = not self.show_help
        elif key == 'e' or key == 'E':
            self._export_html()
        elif key.isdigit():
            # Quick jump: press a number to go to that slide
            num = int(key)
            if 1 <= num <= len(self.slides):
                self._go_to_slide(num - 1)
        else:
            # Close help/overview on any other key
            if self.show_help:
                self.show_help = False

    def _next_slide(self):
        """Go to the next slide."""
        if self.current_slide < len(self.slides) - 1:
            self.current_slide += 1

    def _prev_slide(self):
        """Go to the previous slide."""
        if self.current_slide > 0:
            self.current_slide -= 1

    def _go_to_slide(self, index: int):
        """Jump to a specific slide."""
        if 0 <= index < len(self.slides):
            self.current_slide = index

    def _prompt_goto(self):
        """Prompt user to enter a slide number."""
        # Temporarily show normal terminal for input
        print("\033[?25h", end="")
        old_settings = termios.tcgetattr(sys.stdin)
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)

        try:
            num = input(f"\n  Go to slide (1-{len(self.slides)}): ").strip()
            if num.isdigit():
                idx = int(num) - 1
                if 0 <= idx < len(self.slides):
                    self._go_to_slide(idx)
        except (EOFError, KeyboardInterrupt):
            pass
        finally:
            tty.setcbreak(sys.stdin.fileno())
            print("\033[?25l", end="")

    def _cycle_theme(self):
        """Cycle to the next available theme."""
        themes = self.theme_engine.list_themes()
        current_idx = themes.index(self.theme_engine.current_theme_name) \
            if self.theme_engine.current_theme_name in themes else 0
        next_idx = (current_idx + 1) % len(themes)
        next_theme = themes[next_idx]
        self.theme_engine.set_theme(next_theme)
        self.renderer.theme = self.theme_engine.colors

    def _reset_timer(self):
        """Reset the presentation timer."""
        self.start_time = datetime.now()
        self.total_pause = timedelta(0)
        self.pause_time = None

    def _get_timer_string(self) -> str:
        """Get the current timer display string."""
        if not self.start_time:
            return "00:00"

        if self.pause_time:
            elapsed = self.pause_time - self.start_time - self.total_pause
        else:
            elapsed = datetime.now() - self.start_time - self.total_pause

        total_seconds = int(elapsed.total_seconds())
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        return f"{minutes:02d}:{seconds:02d}"

    def _export_html(self):
        """Export the presentation to a standalone HTML file."""
        from .exporter import HTMLExporter

        exporter = HTMLExporter(self.theme_engine.current_theme_name)
        html = exporter.export(self.slides)

        filename = "presentation.html"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html)

        # Temporarily show message
        print("\033[?25h", end="")
        old_settings = termios.tcgetattr(sys.stdin)
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
        print(f"\n  ✅ Exported to {os.path.abspath(filename)}")
        try:
            input("  Press Enter to continue...")
        except (EOFError, KeyboardInterrupt):
            pass
        finally:
            tty.setcbreak(sys.stdin.fileno())
            print("\033[?25l", end="")

    def get_slide_count(self) -> int:
        """Return the total number of slides."""
        return len(self.slides)

    def get_current_slide_index(self) -> int:
        """Return the current slide index."""
        return self.current_slide
