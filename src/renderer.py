"""
Terminal renderer - Renders slides to terminal with colors and formatting.
"""

import os
import re
import shutil
import textwrap
from typing import List, Optional, Tuple

from .parser import Slide, SlideBlock
from .themes import ThemeColors


class TerminalRenderer:
    """Renders Slide objects to terminal output with colors and formatting."""

    # Common programming keywords for syntax highlighting
    PYTHON_KEYWORDS = {
        'def', 'class', 'import', 'from', 'return', 'if', 'elif', 'else',
        'for', 'while', 'try', 'except', 'finally', 'with', 'as', 'yield',
        'lambda', 'pass', 'break', 'continue', 'raise', 'assert', 'del',
        'global', 'nonlocal', 'in', 'not', 'and', 'or', 'is', 'True', 'False', 'None'
    }
    JS_KEYWORDS = {
        'function', 'const', 'let', 'var', 'return', 'if', 'else', 'for',
        'while', 'switch', 'case', 'break', 'continue', 'new', 'this',
        'class', 'extends', 'import', 'export', 'default', 'try', 'catch',
        'finally', 'throw', 'async', 'await', 'yield', 'typeof', 'instanceof',
        'true', 'false', 'null', 'undefined', 'void', 'delete', 'in', 'of'
    }
    GO_KEYWORDS = {
        'func', 'package', 'import', 'return', 'if', 'else', 'for', 'range',
        'switch', 'case', 'default', 'break', 'continue', 'go', 'defer',
        'chan', 'select', 'map', 'struct', 'interface', 'type', 'var', 'const',
        'true', 'false', 'nil', 'make', 'len', 'append', 'fmt'
    }
    RUST_KEYWORDS = {
        'fn', 'let', 'mut', 'pub', 'struct', 'enum', 'impl', 'trait',
        'use', 'mod', 'return', 'if', 'else', 'for', 'while', 'loop',
        'match', 'break', 'continue', 'where', 'type', 'self', 'Self',
        'true', 'false', 'async', 'await', 'move', 'ref', 'crate', 'super'
    }

    def __init__(self, theme: ThemeColors):
        self.theme = theme
        self._term_width = shutil.get_terminal_size((80, 24)).columns
        self._term_height = shutil.get_terminal_size((80, 24)).lines

    def update_terminal_size(self):
        """Update cached terminal dimensions."""
        self._term_width = shutil.get_terminal_size((80, 24)).columns
        self._term_height = shutil.get_terminal_size((80, 24)).lines

    @property
    def width(self) -> int:
        return self._term_width

    @property
    def height(self) -> int:
        return self._term_height

    @property
    def content_height(self) -> int:
        """Usable height excluding status bar."""
        return self._term_height - 3

    def clear_screen(self):
        """Clear the terminal screen."""
        print("\033[2J\033[H", end="", flush=True)

    def render_slide(self, slide: Slide, current: int, total: int,
                     timer_str: str = "", show_notes: bool = False) -> str:
        """Render a complete slide to a string for display."""
        self.update_terminal_size()
        lines = []
        R = self.theme.reset

        # Top padding
        top_pad = 2
        for _ in range(top_pad):
            lines.append("")

        # Render content blocks
        content_lines = self._render_blocks(slide)
        available_height = self.content_height - top_pad - 4  # bottom status

        # Center content vertically if it fits
        if len(content_lines) < available_height:
            vpad = (available_height - len(content_lines)) // 2
            for _ in range(max(0, vpad)):
                lines.append("")
        else:
            # Truncate if too long
            content_lines = content_lines[:available_height]

        lines.extend(content_lines)

        # Bottom padding
        remaining = self.content_height - len(lines)
        for _ in range(max(0, remaining)):
            lines.append("")

        # Status bar
        status = self._render_status_bar(current, total, timer_str, slide.title)
        lines.append(status)

        return '\n'.join(lines)

    def _render_blocks(self, slide: Slide) -> List[str]:
        """Render all blocks of a slide into lines."""
        lines = []
        R = self.theme.reset
        content_width = self._term_width - 8  # Side margins

        for block in slide.blocks:
            rendered = self._render_block(block, content_width)
            lines.extend(rendered)
            # Add spacing between blocks
            if block.block_type not in ("hr",):
                lines.append("")

        return lines

    def _render_block(self, block: SlideBlock, width: int) -> List[str]:
        """Render a single block into lines."""
        R = self.theme.reset

        if block.block_type == "heading":
            return self._render_heading(block, width)
        elif block.block_type == "text":
            return self._render_text(block, width)
        elif block.block_type == "code":
            return self._render_code(block, width)
        elif block.block_type == "list":
            return self._render_list(block, width)
        elif block.block_type == "table":
            return self._render_table(block, width)
        elif block.block_type == "quote":
            return self._render_quote(block, width)
        elif block.block_type == "hr":
            return self._render_hr(width)
        elif block.block_type == "image":
            return self._render_image(block, width)
        elif block.block_type == "math":
            return self._render_math(block, width)
        return []

    def _render_heading(self, block: SlideBlock, width: int) -> List[str]:
        """Render a heading block."""
        R = self.theme.reset
        lines = []

        if block.level == 1:
            # Title slide - large centered heading
            fg = self.theme.title_fg
            text = block.content
            # Center the title
            display_width = self._strip_ansi_len(fg + text + R)
            padding = max(0, (self._term_width - display_width) // 2)
            lines.append(" " * padding + fg + text + R)
            lines.append("")
        elif block.level == 2:
            # Section heading
            fg = self.theme.title_fg
            text = block.content
            lines.append(f"  {fg}{text}{R}")
            # Underline
            underline_len = min(len(text) + 2, width)
            lines.append(f"  {self.theme.hr_fg}{'─' * underline_len}{R}")
        elif block.level == 3:
            fg = self.theme.subtitle_fg
            text = block.content
            lines.append(f"  {fg}▸ {text}{R}")
        else:
            fg = self.theme.subtitle_fg
            text = block.content
            lines.append(f"    {fg}{text}{R}")

        return lines

    def _render_text(self, block: SlideBlock, width: int) -> List[str]:
        """Render a text/paragraph block."""
        R = self.theme.reset
        lines = []
        fg = self.theme.text_fg

        # Process inline formatting
        text = self._process_inline_formatting(block.content, fg)

        # Word wrap
        wrapped = textwrap.wrap(text, width=width - 4,
                                replace_whitespace=False,
                                drop_whitespace=True)
        if not wrapped:
            wrapped = [""]

        for line in wrapped:
            lines.append(f"  {line}{R}")

        return lines

    def _render_code(self, block: SlideBlock, width: int) -> List[str]:
        """Render a code block with syntax highlighting."""
        R = self.theme.reset
        lines = []
        border = self.theme.code_border
        bg = self.theme.code_bg

        # Code box width
        code_width = min(width, self._term_width - 8)

        # Top border
        lang_label = f" {block.language} " if block.language else ""
        top_border = f"  {border}┌{lang_label}{'─' * (code_width - len(lang_label) - 1)}┐{R}"
        lines.append(top_border)

        # Code content with syntax highlighting
        code_lines = block.content.split('\n')
        for code_line in code_lines:
            highlighted = self._highlight_syntax(code_line, block.language)
            # Truncate if too long
            visible_len = self._strip_ansi_len(highlighted)
            if visible_len > code_width - 4:
                highlighted = self._truncate_ansi(highlighted, code_width - 7) + f"{self.theme.dim}...{R}"
            padding = code_width - self._strip_ansi_len(highlighted) - 4
            lines.append(f"  {border}│ {bg}{highlighted}{R}{' ' * max(0, padding)} {border}│{R}")

        # Bottom border
        bottom_border = f"  {border}└{'─' * (code_width - 1)}┘{R}"
        lines.append(bottom_border)

        return lines

    def _render_list(self, block: SlideBlock, width: int) -> List[str]:
        """Render a list block."""
        R = self.theme.reset
        lines = []
        bullet = self.theme.list_bullet
        fg = self.theme.list_item_fg
        is_ordered = block.attrs.get("ordered", False)

        for idx, item in enumerate(block.items):
            # Process inline formatting
            item_text = self._process_inline_formatting(item, fg)

            if is_ordered:
                marker = f"{idx + 1}."
            else:
                marker = "●"

            # Word wrap long items
            item_width = width - 8
            wrapped = textwrap.wrap(item_text, width=item_width,
                                    replace_whitespace=False,
                                    drop_whitespace=True)
            if not wrapped:
                wrapped = [""]

            for j, line in enumerate(wrapped):
                if j == 0:
                    lines.append(f"    {bullet}{marker}{R} {line}{R}")
                else:
                    lines.append(f"      {line}{R}")

        return lines

    def _render_table(self, block: SlideBlock, width: int) -> List[str]:
        """Render a table block."""
        R = self.theme.reset
        lines = []
        border = self.theme.table_border
        header_fg = self.theme.table_header_fg
        text_fg = self.theme.text_fg

        if not block.rows:
            return lines

        # Calculate column widths
        num_cols = max(len(row) for row in block.rows)
        col_widths = [0] * num_cols
        for row in block.rows:
            for i, cell in enumerate(row):
                if i < num_cols:
                    col_widths[i] = max(col_widths[i], len(cell) + 2)

        # Adjust total width
        total_width = sum(col_widths) + num_cols + 1
        if total_width > width:
            # Proportionally reduce column widths
            scale = (width - num_cols - 1) / max(total_width - num_cols - 1, 1)
            col_widths = [max(3, int(w * scale)) for w in col_widths]

        # Render header
        if block.rows:
            header = block.rows[0]
            line_parts = [f"{border}│{R}"]
            for i, cell in enumerate(header):
                if i < num_cols:
                    content = f" {header_fg}{cell.ljust(col_widths[i] - 1)}{R}"
                    line_parts.append(content)
            line_parts.append(f"{border}│{R}")
            lines.append("  " + "".join(line_parts))

            # Separator
            sep_parts = [f"{border}├{R}"]
            for i in range(num_cols):
                sep_parts.append(f"{border}{'─' * col_widths[i]}{R}")
                if i < num_cols - 1:
                    sep_parts.append(f"{border}┼{R}")
            sep_parts.append(f"{border}┤{R}")
            lines.append("  " + "".join(sep_parts))

        # Render data rows
        for row in block.rows[1:]:
            line_parts = [f"{border}│{R}"]
            for i, cell in enumerate(row):
                if i < num_cols:
                    content = f" {text_fg}{cell.ljust(col_widths[i] - 1)}{R}"
                    line_parts.append(content)
            line_parts.append(f"{border}│{R}")
            lines.append("  " + "".join(line_parts))

        return lines

    def _render_quote(self, block: SlideBlock, width: int) -> List[str]:
        """Render a blockquote."""
        R = self.theme.reset
        lines = []
        fg = self.theme.quote_fg
        border = self.theme.quote_border

        quote_lines = block.content.split('\n')
        for i, ql in enumerate(quote_lines):
            if i == 0:
                lines.append(f"  {border}┃ {fg}❝ {ql}{R}")
            else:
                lines.append(f"  {border}┃ {fg}  {ql}{R}")

        lines.append(f"  {border}┗{'━' * min(width - 4, 40)}{R}")
        return lines

    def _render_hr(self, width: int) -> List[str]:
        """Render a horizontal rule."""
        R = self.theme.reset
        hr_width = min(width, 60)
        padding = (self._term_width - hr_width) // 2
        return [f"{' ' * padding}{self.theme.hr_fg}{'─' * hr_width}{R}"]

    def _render_image(self, block: SlideBlock, width: int) -> List[str]:
        """Render an image placeholder."""
        R = self.theme.reset
        alt = block.attrs.get("alt", "Image")
        url = block.content
        box_width = min(width, 50)
        padding = (self._term_width - box_width) // 2

        lines = [
            f"{' ' * padding}{self.theme.code_border}┌{'─' * (box_width - 2)}┐{R}",
            f"{' ' * padding}{self.theme.code_border}│{self.theme.dim}{'🖼 ' + alt:^{box_width - 4}}{R}{self.theme.code_border}│{R}",
            f"{' ' * padding}{self.theme.code_border}│{self.theme.code_border}{'─' * (box_width - 4)}{self.theme.code_border}│{R}",
            f"{' ' * padding}{self.theme.code_border}│{self.theme.dim}{url[:box_width-4]:^{box_width - 4}}{R}{self.theme.code_border}│{R}",
            f"{' ' * padding}{self.theme.code_border}└{'─' * (box_width - 2)}┘{R}",
        ]
        return lines

    def _render_math(self, block: SlideBlock, width: int) -> List[str]:
        """Render a math block placeholder."""
        R = self.theme.reset
        fg = self.theme.subtitle_fg
        box_width = min(width, 60)
        padding = (self._term_width - box_width) // 2

        math_lines = block.content.split('\n')
        lines = [f"{' ' * padding}{self.theme.code_border}┌{'─' * (box_width - 2)}┐{R}"]
        for ml in math_lines:
            display = ml[:box_width - 4]
            pad = box_width - 4 - len(display)
            lines.append(f"{' ' * padding}{self.theme.code_border}│ {fg}{display}{' ' * max(0, pad)}{R} {self.theme.code_border}│{R}")
        lines.append(f"{' ' * padding}{self.theme.code_border}└{'─' * (box_width - 2)}┘{R}")
        return lines

    def _render_status_bar(self, current: int, total: int,
                           timer_str: str, title: str) -> str:
        """Render the bottom status bar with progress, timer, and slide number."""
        R = self.theme.reset
        w = self._term_width

        # Progress bar
        progress_width = w - 30
        if total > 0:
            filled = int(progress_width * current / total)
            empty = progress_width - filled
        else:
            filled = 0
            empty = progress_width

        progress = (f"{self.theme.progress_bg}{' ' * filled}"
                    f"{R}{' ' * empty}")

        # Slide number
        slide_num = f"{self.theme.slide_num_fg}{current}/{total}{R}"

        # Timer
        timer = f"{self.theme.timer_fg}⏱ {timer_str}{R}" if timer_str else ""

        # Title (truncated)
        max_title_len = w - len(timer) - len(slide_num) - 10
        if max_title_len > 10:
            display_title = title[:max_title_len]
        else:
            display_title = ""

        return f" {progress} {slide_num}  {timer}"

    def _highlight_syntax(self, line: str, language: str) -> str:
        """Apply basic syntax highlighting to a code line."""
        R = self.theme.reset

        # Select keyword set based on language
        lang_lower = language.lower().strip()
        if lang_lower in ('py', 'python'):
            keywords = self.PYTHON_KEYWORDS
        elif lang_lower in ('js', 'javascript', 'ts', 'typescript'):
            keywords = self.JS_KEYWORDS
        elif lang_lower in ('go', 'golang'):
            keywords = self.GO_KEYWORDS
        elif lang_lower in ('rs', 'rust'):
            keywords = self.RUST_KEYWORDS
        elif lang_lower in ('sh', 'bash', 'shell', 'zsh'):
            keywords = {'if', 'then', 'else', 'fi', 'for', 'do', 'done',
                       'while', 'case', 'esac', 'function', 'return', 'echo',
                       'export', 'local', 'readonly', 'declare', 'in'}
        else:
            keywords = set()

        if not keywords:
            return line

        # Highlight comments
        if '#' in line and not any(c in line[:line.index('#')] for c in ['"', "'"]):
            comment_idx = line.index('#')
            before = line[:comment_idx]
            comment = line[comment_idx:]
            before = self._highlight_keywords(before, keywords)
            return f"{before}{self.theme.comment_fg}{comment}{R}"

        # Highlight strings (simplified)
        line = self._highlight_strings(line)

        # Highlight keywords
        line = self._highlight_keywords(line, keywords)

        # Highlight numbers
        line = re.sub(
            r'\b(\d+\.?\d*)\b',
            f'{self.theme.number_fg}\\1{R}',
            line
        )

        return line

    def _highlight_keywords(self, line: str, keywords: set) -> str:
        """Highlight keywords in a line."""
        R = self.theme.reset
        for kw in sorted(keywords, key=len, reverse=True):
            pattern = r'\b' + re.escape(kw) + r'\b'
            line = re.sub(
                pattern,
                f'{self.theme.keyword_fg}{kw}{R}',
                line
            )
        return line

    def _highlight_strings(self, line: str) -> str:
        """Highlight string literals in a line."""
        R = self.theme.reset
        # Double-quoted strings
        line = re.sub(
            r'"([^"]*)"',
            f'{self.theme.string_fg}"\\1"{R}',
            line
        )
        # Single-quoted strings
        line = re.sub(
            r"'([^']*)'",
            f"{self.theme.string_fg}'\\1'{R}",
            line
        )
        return line

    def _process_inline_formatting(self, text: str, default_fg: str) -> str:
        """Process inline markdown formatting (bold, italic, code)."""
        R = self.theme.reset

        # Inline code
        text = re.sub(
            r'`([^`]+)`',
            f'{self.theme.code_bg}{self.theme.code_fg} \\1 {R}',
            text
        )

        # Bold + Italic
        text = re.sub(
            r'\*\*\*(.+?)\*\*\*',
            f'{self.theme.bold}{self.theme.italic}\\1{R}',
            text
        )

        # Bold
        text = re.sub(
            r'\*\*(.+?)\*\*',
            f'{self.theme.bold}\\1{R}',
            text
        )

        # Italic
        text = re.sub(
            r'\*(.+?)\*',
            f'{self.theme.italic}\\1{R}',
            text
        )

        # Links: [text](url) -> text (url)
        text = re.sub(
            r'\[([^\]]+)\]\(([^)]+)\)',
            f'{self.theme.underline}\\1{R}{self.theme.dim} (\\2){R}',
            text
        )

        return text

    def _strip_ansi_len(self, text: str) -> int:
        """Calculate the visible length of text, ignoring ANSI codes."""
        return len(re.sub(r'\033\[[0-9;]*m', '', text))

    def _truncate_ansi(self, text: str, max_len: int) -> str:
        """Truncate text to max visible characters, preserving ANSI codes."""
        result = []
        visible = 0
        i = 0
        while i < len(text) and visible < max_len:
            if text[i] == '\033' and i + 1 < len(text) and text[i + 1] == '[':
                # ANSI escape sequence
                j = text.index('m', i) + 1
                result.append(text[i:j])
                i = j
            else:
                result.append(text[i])
                visible += 1
                i += 1
        return ''.join(result)

    def render_help(self) -> str:
        """Render the help/controls overlay."""
        R = self.theme.reset
        controls = [
            ("←/→ or H/L", "Previous/Next slide"),
            ("Space/Enter", "Next slide"),
            ("Home/End", "First/Last slide"),
            ("G", "Go to slide number"),
            ("T", "Switch theme"),
            ("B", "Blank screen (pause)"),
            ("N", "Toggle speaker notes"),
            ("R", "Reset timer"),
            ("F", "Toggle fullscreen"),
            ("E", "Export to HTML"),
            ("Q/Esc", "Quit"),
        ]

        lines = [
            "",
            f"  {self.theme.title_fg}╔══════════════════════════════════════════╗{R}",
            f"  {self.theme.title_fg}║{R}  {self.theme.bold}  ⌨  Keyboard Controls{R}  "
            f"{self.theme.title_fg}║{R}",
            f"  {self.theme.title_fg}╚══════════════════════════════════════════╝{R}",
            "",
        ]

        for key, desc in controls:
            key_str = f"{self.theme.keyword_fg}{key:<16}{R}"
            desc_str = f"{self.theme.text_fg}{desc}{R}"
            lines.append(f"    {key_str} {desc_str}")

        lines.append("")
        lines.append(f"  {self.theme.dim}Press any key to close...{R}")
        return '\n'.join(lines)

    def render_overview(self, slides: List[Slide], current: int) -> str:
        """Render a slide overview/grid."""
        R = self.theme.reset
        lines = [
            "",
            f"  {self.theme.title_fg}📋 Slide Overview{R}",
            f"  {self.theme.hr_fg}{'─' * 40}{R}",
            "",
        ]

        cols = min(3, self._term_width // 30)
        for i, slide in enumerate(slides):
            marker = f"{self.theme.keyword_fg}▶{R}" if i == current else " "
            title = slide.title[:25] if slide.title else "(untitled)"
            if i == current:
                title = f"{self.theme.bold}{title}{R}"
            else:
                title = f"{self.theme.dim}{title}{R}"

            col = i % cols
            lines.append(f"  {marker} {i + 1:2d}. {title}")

        lines.append("")
        lines.append(f"  {self.theme.dim}Use ←/→ to navigate, Enter to select, Q to quit{R}")
        return '\n'.join(lines)
