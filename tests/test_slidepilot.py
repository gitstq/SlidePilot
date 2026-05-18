"""
Unit tests for SlidePilot - Parser, Renderer, Theme Engine.
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.parser import MarkdownParser, Slide, SlideBlock
from src.themes import ThemeEngine, ThemeColors
from src.renderer import TerminalRenderer


class TestMarkdownParser(unittest.TestCase):
    """Test cases for the Markdown parser."""

    def setUp(self):
        self.parser = MarkdownParser()

    def test_single_slide(self):
        """Test parsing a single slide."""
        md = "# Hello World\n\nThis is content."
        slides = self.parser.parse(md)
        self.assertEqual(len(slides), 1)
        self.assertEqual(slides[0].title, "Hello World")

    def test_multiple_slides_with_separator(self):
        """Test parsing multiple slides with --- separator."""
        md = "# Slide 1\n\nContent 1\n\n---\n\n# Slide 2\n\nContent 2"
        slides = self.parser.parse(md)
        self.assertEqual(len(slides), 2)
        self.assertEqual(slides[0].title, "Slide 1")
        self.assertEqual(slides[1].title, "Slide 2")

    def test_heading_levels(self):
        """Test parsing different heading levels."""
        # Use --- separators to keep all headings in one slide
        md = "# H1\n## H2\n### H3\n#### H4"
        slides = self.parser.parse(md)
        # ## triggers heading-based split when no --- separator
        # So we get 2 slides: [# H1] and [## H2, ### H3, #### H4]
        all_headings = []
        for s in slides:
            all_headings.extend(b for b in s.blocks if b.block_type == "heading")
        self.assertEqual(len(all_headings), 4)
        levels = [h.level for h in all_headings]
        self.assertEqual(levels, [1, 2, 3, 4])

    def test_code_block(self):
        """Test parsing code blocks."""
        md = "```python\nprint('hello')\n```"
        slides = self.parser.parse(md)
        self.assertEqual(len(slides[0].blocks), 1)
        block = slides[0].blocks[0]
        self.assertEqual(block.block_type, "code")
        self.assertEqual(block.language, "python")
        self.assertEqual(block.content, "print('hello')")

    def test_unordered_list(self):
        """Test parsing unordered lists."""
        md = "- Item 1\n- Item 2\n- Item 3"
        slides = self.parser.parse(md)
        self.assertEqual(len(slides[0].blocks), 1)
        block = slides[0].blocks[0]
        self.assertEqual(block.block_type, "list")
        self.assertEqual(len(block.items), 3)
        self.assertEqual(block.items[0], "Item 1")

    def test_ordered_list(self):
        """Test parsing ordered lists."""
        md = "1. First\n2. Second\n3. Third"
        slides = self.parser.parse(md)
        block = slides[0].blocks[0]
        self.assertEqual(block.block_type, "list")
        self.assertTrue(block.attrs.get("ordered"))

    def test_blockquote(self):
        """Test parsing blockquotes."""
        md = "> This is a quote\n> Multiple lines"
        slides = self.parser.parse(md)
        block = slides[0].blocks[0]
        self.assertEqual(block.block_type, "quote")
        self.assertIn("This is a quote", block.content)

    def test_table(self):
        """Test parsing tables."""
        md = "| Name | Value |\n|------|-------|\n| A | 1 |\n| B | 2 |"
        slides = self.parser.parse(md)
        block = slides[0].blocks[0]
        self.assertEqual(block.block_type, "table")
        # Table has header row + data rows (separator is skipped)
        self.assertGreaterEqual(len(block.rows), 1)

    def test_inline_formatting(self):
        """Test that inline formatting is preserved in text."""
        md = "This has **bold** and *italic* and `code` text."
        slides = self.parser.parse(md)
        block = slides[0].blocks[0]
        self.assertIn("**bold**", block.content)
        self.assertIn("*italic*", block.content)
        self.assertIn("`code`", block.content)

    def test_speaker_notes(self):
        """Test parsing speaker notes."""
        md = "# Title\n\n<!-- notes: Remember to explain this -->"
        slides = self.parser.parse(md)
        self.assertEqual(slides[0].notes, "Remember to explain this")

    def test_html_comment_separator(self):
        """Test HTML comment slide separator."""
        md = "# Slide 1\n\n<!-- slide -->\n\n# Slide 2"
        slides = self.parser.parse(md)
        self.assertEqual(len(slides), 2)

    def test_empty_markdown(self):
        """Test parsing empty markdown."""
        slides = self.parser.parse("")
        self.assertEqual(len(slides), 0)

    def test_image_block(self):
        """Test parsing image syntax."""
        md = "![Alt text](https://example.com/image.png)"
        slides = self.parser.parse(md)
        block = slides[0].blocks[0]
        self.assertEqual(block.block_type, "image")
        self.assertEqual(block.content, "https://example.com/image.png")
        self.assertEqual(block.attrs.get("alt"), "Alt text")

    def test_horizontal_rule(self):
        """Test parsing horizontal rules."""
        md = "Some text\n\n---\n\nMore text"
        slides = self.parser.parse(md)
        # Should split into 2 slides
        self.assertEqual(len(slides), 2)

    def test_slide_metadata(self):
        """Test parsing slide metadata."""
        md = "<!-- layout: centered -->\n# Centered Slide"
        slides = self.parser.parse(md)
        self.assertEqual(slides[0].layout, "centered")


class TestThemeEngine(unittest.TestCase):
    """Test cases for the theme engine."""

    def setUp(self):
        self.engine = ThemeEngine("dark")

    def test_default_theme(self):
        """Test loading default theme."""
        self.assertEqual(self.engine.current_theme_name, "dark")
        self.assertIsInstance(self.engine.colors, ThemeColors)

    def test_list_themes(self):
        """Test listing available themes."""
        themes = self.engine.list_themes()
        self.assertIn("dark", themes)
        self.assertIn("light", themes)
        self.assertIn("ocean", themes)

    def test_switch_theme(self):
        """Test switching themes."""
        result = self.engine.set_theme("ocean")
        self.assertTrue(result)
        self.assertEqual(self.engine.current_theme_name, "ocean")

    def test_invalid_theme(self):
        """Test switching to invalid theme."""
        result = self.engine.set_theme("nonexistent")
        self.assertFalse(result)

    def test_theme_colors_are_ansi(self):
        """Test that theme colors contain ANSI codes."""
        self.assertTrue(self.engine.colors.title_fg.startswith("\033["))
        self.assertTrue(self.engine.colors.reset.startswith("\033["))

    def test_all_themes_loadable(self):
        """Test that all built-in themes can be loaded."""
        for theme_name in self.engine.list_themes():
            result = self.engine.set_theme(theme_name)
            self.assertTrue(result, f"Failed to load theme: {theme_name}")


class TestTerminalRenderer(unittest.TestCase):
    """Test cases for the terminal renderer."""

    def setUp(self):
        theme_engine = ThemeEngine("dark")
        self.renderer = TerminalRenderer(theme_engine.colors)

    def test_render_heading(self):
        """Test rendering a heading block."""
        block = SlideBlock(block_type="heading", content="Test Title", level=1)
        lines = self.renderer._render_heading(block, 80)
        self.assertTrue(len(lines) > 0)
        # Should contain ANSI codes
        combined = ''.join(lines)
        self.assertIn("\033[", combined)

    def test_render_code(self):
        """Test rendering a code block."""
        block = SlideBlock(
            block_type="code",
            content="print('hello')",
            language="python"
        )
        lines = self.renderer._render_code(block, 80)
        self.assertTrue(len(lines) >= 3)  # top border + code + bottom border

    def test_render_list(self):
        """Test rendering a list block."""
        block = SlideBlock(
            block_type="list",
            items=["Item 1", "Item 2", "Item 3"]
        )
        lines = self.renderer._render_list(block, 80)
        self.assertEqual(len(lines), 3)

    def test_render_table(self):
        """Test rendering a table block."""
        block = SlideBlock(
            block_type="table",
            rows=[
                ["Name", "Value"],
                ["A", "1"],
                ["B", "2"]
            ]
        )
        lines = self.renderer._render_table(block, 80)
        self.assertTrue(len(lines) >= 3)

    def test_render_quote(self):
        """Test rendering a blockquote."""
        block = SlideBlock(
            block_type="quote",
            content="This is a quote"
        )
        lines = self.renderer._render_quote(block, 80)
        self.assertTrue(len(lines) >= 2)

    def test_render_hr(self):
        """Test rendering a horizontal rule."""
        block = SlideBlock(block_type="hr")
        lines = self.renderer._render_hr(80)
        self.assertEqual(len(lines), 1)

    def test_strip_ansi_len(self):
        """Test ANSI code length stripping."""
        text = "\033[1;97mHello\033[0m"
        self.assertEqual(self.renderer._strip_ansi_len(text), 5)

    def test_syntax_highlighting_python(self):
        """Test Python syntax highlighting."""
        line = "def hello():"
        highlighted = self.renderer._highlight_syntax(line, "python")
        self.assertIn("\033[", highlighted)

    def test_syntax_highlighting_javascript(self):
        """Test JavaScript syntax highlighting."""
        line = "const x = 42;"
        highlighted = self.renderer._highlight_syntax(line, "javascript")
        self.assertIn("\033[", highlighted)

    def test_render_slide_complete(self):
        """Test rendering a complete slide."""
        slide = Slide(
            index=0,
            title="Test Slide",
            blocks=[
                SlideBlock(block_type="heading", content="Test Slide", level=1),
                SlideBlock(block_type="text", content="Some content here"),
                SlideBlock(block_type="list", items=["Point 1", "Point 2"]),
            ]
        )
        output = self.renderer.render_slide(slide, 1, 1)
        self.assertIsInstance(output, str)
        self.assertIn("Test Slide", output)

    def test_render_help(self):
        """Test rendering help screen."""
        help_text = self.renderer.render_help()
        self.assertIn("Keyboard Controls", help_text)

    def test_render_overview(self):
        """Test rendering slide overview."""
        slides = [
            Slide(index=0, title="Slide 1"),
            Slide(index=1, title="Slide 2"),
        ]
        overview = self.renderer.render_overview(slides, 0)
        self.assertIn("Slide 1", overview)
        self.assertIn("Slide 2", overview)


class TestIntegration(unittest.TestCase):
    """Integration tests combining multiple components."""

    def test_full_parsing_pipeline(self):
        """Test complete parsing of a complex markdown document."""
        md = """# Presentation Title

Introduction text here.

---

## Features

- **Bold feature** with description
- *Italic feature* too
- `Code snippet` inline

---

## Code Example

```python
def greet(name):
    return f"Hello, {name}!"

print(greet("World"))
```

---

## Data Table

| Language | Stars | Year |
|----------|-------|------|
| Python | 100 | 1991 |
| Rust | 200 | 2010 |

---

> This is an important quote that spans multiple lines
> and provides valuable insight.

<!-- notes: Explain the quote context -->

---

## Thank You!

Questions?
"""
        parser = MarkdownParser()
        slides = parser.parse(md)

        self.assertGreater(len(slides), 5)
        self.assertEqual(slides[0].title, "Presentation Title")
        self.assertEqual(slides[-1].title, "Thank You!")

        # Verify various block types exist
        all_blocks = []
        for slide in slides:
            all_blocks.extend(slide.blocks)

        block_types = set(b.block_type for b in all_blocks)
        self.assertIn("heading", block_types)
        self.assertIn("text", block_types)
        self.assertIn("list", block_types)
        self.assertIn("code", block_types)
        self.assertIn("table", block_types)
        self.assertIn("quote", block_types)

    def test_theme_switching(self):
        """Test that theme switching works correctly."""
        engine = ThemeEngine("dark")
        original_fg = engine.colors.title_fg

        engine.set_theme("ocean")
        ocean_fg = engine.colors.title_fg
        self.assertNotEqual(original_fg, ocean_fg)

        engine.set_theme("dark")
        restored_fg = engine.colors.title_fg
        self.assertEqual(original_fg, restored_fg)


if __name__ == "__main__":
    unittest.main(verbosity=2)
