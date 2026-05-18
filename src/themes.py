"""
Theme engine - Manages color themes and styling for slide rendering.
"""

import os
import json
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class ThemeColors:
    """Color scheme for a presentation theme."""
    name: str = "default"
    # ANSI color codes
    title_fg: str = "\033[1;97m"       # Bright white bold
    title_bg: str = ""                  # No background
    subtitle_fg: str = "\033[38;5;147m" # Light purple
    text_fg: str = "\033[38;5;252m"     # Light gray
    text_bg: str = ""
    code_fg: str = "\033[38;5;223m"     # Light yellow
    code_bg: str = "\033[48;5;236m"     # Dark gray background
    code_border: str = "\033[38;5;240m" # Gray border
    list_bullet: str = "\033[38;5;81m"  # Cyan
    list_item_fg: str = "\033[38;5;252m"
    quote_fg: str = "\033[38;5;108m"    # Green
    quote_border: str = "\033[38;5;108m"
    table_header_fg: str = "\033[1;38;5;159m"  # Bright cyan bold
    table_border: str = "\033[38;5;240m"
    hr_fg: str = "\033[38;5;240m"
    progress_fg: str = "\033[38;5;81m"  # Cyan
    progress_bg: str = "\033[48;5;236m"
    slide_num_fg: str = "\033[38;5;243m"
    timer_fg: str = "\033[38;5;214m"    # Orange
    bg: str = ""                        # Terminal background
    # Syntax highlighting colors
    keyword_fg: str = "\033[38;5;198m"  # Pink
    string_fg: str = "\033[38;5;142m"   # Yellow
    comment_fg: str = "\033[38;5;59m"   # Dark gray
    number_fg: str = "\033[38;5;209m"   # Orange
    function_fg: str = "\033[38;5;81m"  # Cyan
    decorator_fg: str = "\033[38;5;141m" # Purple
    type_fg: str = "\033[38;5;108m"     # Green
    operator_fg: str = "\033[38;5;252m"
    reset: str = "\033[0m"
    bold: str = "\033[1m"
    dim: str = "\033[2m"
    italic: str = "\033[3m"
    underline: str = "\033[4m"


# Built-in theme definitions
BUILTIN_THEMES: Dict[str, dict] = {
    "dark": {
        "name": "Dark",
        "title_fg": "\033[1;97m",
        "subtitle_fg": "\033[38;5;147m",
        "text_fg": "\033[38;5;252m",
        "code_fg": "\033[38;5;223m",
        "code_bg": "\033[48;5;236m",
        "code_border": "\033[38;5;240m",
        "list_bullet": "\033[38;5;81m",
        "list_item_fg": "\033[38;5;252m",
        "quote_fg": "\033[38;5;108m",
        "quote_border": "\033[38;5;108m",
        "table_header_fg": "\033[1;38;5;159m",
        "table_border": "\033[38;5;240m",
        "hr_fg": "\033[38;5;240m",
        "progress_fg": "\033[38;5;81m",
        "progress_bg": "\033[48;5;236m",
        "slide_num_fg": "\033[38;5;243m",
        "timer_fg": "\033[38;5;214m",
        "keyword_fg": "\033[38;5;198m",
        "string_fg": "\033[38;5;142m",
        "comment_fg": "\033[38;5;59m",
        "number_fg": "\033[38;5;209m",
        "function_fg": "\033[38;5;81m",
        "decorator_fg": "\033[38;5;141m",
        "type_fg": "\033[38;5;108m",
        "operator_fg": "\033[38;5;252m",
    },
    "light": {
        "name": "Light",
        "title_fg": "\033[1;30m",
        "subtitle_fg": "\033[38;5;91m",
        "text_fg": "\033[38;5;235m",
        "code_fg": "\033[38;5;28m",
        "code_bg": "\033[48;5;254m",
        "code_border": "\033[38;5;246m",
        "list_bullet": "\033[38;5;25m",
        "list_item_fg": "\033[38;5;235m",
        "quote_fg": "\033[38;5;22m",
        "quote_border": "\033[38;5;22m",
        "table_header_fg": "\033[1;38;5;25m",
        "table_border": "\033[38;5;246m",
        "hr_fg": "\033[38;5;246m",
        "progress_fg": "\033[38;5;25m",
        "progress_bg": "\033[48;5;254m",
        "slide_num_fg": "\033[38;5;243m",
        "timer_fg": "\033[38;5;130m",
        "keyword_fg": "\033[38;5;125m",
        "string_fg": "\033[38;5;22m",
        "comment_fg": "\033[38;5;247m",
        "number_fg": "\033[38;5;130m",
        "function_fg": "\033[38;5;25m",
        "decorator_fg": "\033[38;5;91m",
        "type_fg": "\033[38;5;22m",
        "operator_fg": "\033[38;5;235m",
    },
    "ocean": {
        "name": "Ocean",
        "title_fg": "\033[1;38;5;159m",
        "subtitle_fg": "\033[38;5;123m",
        "text_fg": "\033[38;5;195m",
        "code_fg": "\033[38;5;223m",
        "code_bg": "\033[48;5;17m",
        "code_border": "\033[38;5;31m",
        "list_bullet": "\033[38;5;51m",
        "list_item_fg": "\033[38;5;195m",
        "quote_fg": "\033[38;5;79m",
        "quote_border": "\033[38;5;79m",
        "table_header_fg": "\033[1;38;5;51m",
        "table_border": "\033[38;5;31m",
        "hr_fg": "\033[38;5;31m",
        "progress_fg": "\033[38;5;51m",
        "progress_bg": "\033[48;5;17m",
        "slide_num_fg": "\033[38;5;67m",
        "timer_fg": "\033[38;5;215m",
        "keyword_fg": "\033[38;5;51m",
        "string_fg": "\033[38;5;179m",
        "comment_fg": "\033[38;5;67m",
        "number_fg": "\033[38;5;215m",
        "function_fg": "\033[38;5;123m",
        "decorator_fg": "\033[38;5;147m",
        "type_fg": "\033[38;5;79m",
        "operator_fg": "\033[38;5;195m",
    },
    "forest": {
        "name": "Forest",
        "title_fg": "\033[1;38;5;82m",
        "subtitle_fg": "\033[38;5;114m",
        "text_fg": "\033[38;5;187m",
        "code_fg": "\033[38;5;229m",
        "code_bg": "\033[48;5;22m",
        "code_border": "\033[38;5;65m",
        "list_bullet": "\033[38;5;82m",
        "list_item_fg": "\033[38;5;187m",
        "quote_fg": "\033[38;5;150m",
        "quote_border": "\033[38;5;150m",
        "table_header_fg": "\033[1;38;5;82m",
        "table_border": "\033[38;5;65m",
        "hr_fg": "\033[38;5;65m",
        "progress_fg": "\033[38;5;82m",
        "progress_bg": "\033[48;5;22m",
        "slide_num_fg": "\033[38;5;101m",
        "timer_fg": "\033[38;5;172m",
        "keyword_fg": "\033[38;5;150m",
        "string_fg": "\033[38;5;172m",
        "comment_fg": "\033[38;5;101m",
        "number_fg": "\033[38;5;215m",
        "function_fg": "\033[38;5;114m",
        "decorator_fg": "\033[38;5;108m",
        "type_fg": "\033[38;5;150m",
        "operator_fg": "\033[38;5;187m",
    },
    "sunset": {
        "name": "Sunset",
        "title_fg": "\033[1;38;5;215m",
        "subtitle_fg": "\033[38;5;174m",
        "text_fg": "\033[38;5;224m",
        "code_fg": "\033[38;5;229m",
        "code_bg": "\033[48;5;52m",
        "code_border": "\033[38;5;88m",
        "list_bullet": "\033[38;5;209m",
        "list_item_fg": "\033[38;5;224m",
        "quote_fg": "\033[38;5;174m",
        "quote_border": "\033[38;5;174m",
        "table_header_fg": "\033[1;38;5;209m",
        "table_border": "\033[38;5;88m",
        "hr_fg": "\033[38;5;88m",
        "progress_fg": "\033[38;5;209m",
        "progress_bg": "\033[48;5;52m",
        "slide_num_fg": "\033[38;5;131m",
        "timer_fg": "\033[38;5;215m",
        "keyword_fg": "\033[38;5;198m",
        "string_fg": "\033[38;5;179m",
        "comment_fg": "\033[38;5;131m",
        "number_fg": "\033[38;5;215m",
        "function_fg": "\033[38;5;174m",
        "decorator_fg": "\033[38;5;177m",
        "type_fg": "\033[38;5;179m",
        "operator_fg": "\033[38;5;224m",
    },
    "monokai": {
        "name": "Monokai",
        "title_fg": "\033[1;38;5;81m",
        "subtitle_fg": "\033[38;5;141m",
        "text_fg": "\033[38;5;231m",
        "code_fg": "\033[38;5;231m",
        "code_bg": "\033[48;5;235m",
        "code_border": "\033[38;5;59m",
        "list_bullet": "\033[38;5;197m",
        "list_item_fg": "\033[38;5;231m",
        "quote_fg": "\033[38;5;81m",
        "quote_border": "\033[38;5;81m",
        "table_header_fg": "\033[1;38;5;197m",
        "table_border": "\033[38;5;59m",
        "hr_fg": "\033[38;5;59m",
        "progress_fg": "\033[38;5;197m",
        "progress_bg": "\033[48;5;235m",
        "slide_num_fg": "\033[38;5;59m",
        "timer_fg": "\033[38;5;215m",
        "keyword_fg": "\033[38;5;197m",
        "string_fg": "\033[38;5;229m",
        "comment_fg": "\033[38;5;59m",
        "number_fg": "\033[38;5;215m",
        "function_fg": "\033[38;5;81m",
        "decorator_fg": "\033[38;5;141m",
        "type_fg": "\033[38;5;81m",
        "operator_fg": "\033[38;5;231m",
    },
}


class ThemeEngine:
    """Manages themes and provides color styling for slide rendering."""

    def __init__(self, theme_name: str = "dark"):
        self.current_theme_name = theme_name
        self._themes = dict(BUILTIN_THEMES)
        self._load_custom_themes()
        self.colors = self._build_theme(theme_name)

    def _load_custom_themes(self):
        """Load custom themes from themes directory."""
        themes_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'themes')
        if os.path.isdir(themes_dir):
            for fname in os.listdir(themes_dir):
                if fname.endswith('.json'):
                    try:
                        with open(os.path.join(themes_dir, fname), 'r') as f:
                            data = json.load(f)
                            if 'name' in data:
                                self._themes[fname[:-5]] = data
                    except (json.JSONDecodeError, IOError):
                        pass

    def _build_theme(self, theme_name: str) -> ThemeColors:
        """Build a ThemeColors object from theme name."""
        theme_data = self._themes.get(theme_name, self._themes.get("dark", {}))
        colors = ThemeColors(name=theme_name)
        for key, value in theme_data.items():
            if hasattr(colors, key) and isinstance(value, str):
                setattr(colors, key, value)
        return colors

    def list_themes(self) -> List[str]:
        """Return list of available theme names."""
        return list(self._themes.keys())

    def set_theme(self, theme_name: str) -> bool:
        """Switch to a different theme. Returns True if successful."""
        if theme_name in self._themes:
            self.current_theme_name = theme_name
            self.colors = self._build_theme(theme_name)
            return True
        return False

    def get_theme_info(self, theme_name: str) -> Optional[dict]:
        """Get info about a specific theme."""
        return self._themes.get(theme_name)

    def create_custom_theme(self, name: str, colors: dict) -> bool:
        """Create and register a custom theme."""
        if 'name' not in colors:
            colors['name'] = name
        self._themes[name] = colors
        return True

    def export_theme(self, theme_name: str, filepath: str) -> bool:
        """Export a theme to a JSON file."""
        theme_data = self._themes.get(theme_name)
        if not theme_data:
            return False
        try:
            with open(filepath, 'w') as f:
                json.dump(theme_data, f, indent=2)
            return True
        except IOError:
            return False
