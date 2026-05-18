"""
Markdown parser module - Converts Markdown text into structured slide data.
"""

import re
from dataclasses import dataclass, field
from typing import List, Optional, Tuple


@dataclass
class SlideBlock:
    """Represents a single content block within a slide."""
    block_type: str  # heading, text, code, list, table, quote, hr, image, math
    content: str = ""
    level: int = 0  # heading level (1-6), list indent level
    language: str = ""  # code block language
    items: List[str] = field(default_factory=list)  # list items
    rows: List[List[str]] = field(default_factory=list)  # table rows
    attrs: dict = field(default_factory=dict)  # additional attributes


@dataclass
class Slide:
    """Represents a single slide with metadata and content blocks."""
    index: int = 0
    title: str = ""
    blocks: List[SlideBlock] = field(default_factory=list)
    notes: str = ""  # speaker notes
    layout: str = "default"  # default, centered, two-column, blank
    transition: str = "none"  # none, fade, slide


class MarkdownParser:
    """Parses Markdown content into a list of Slide objects."""

    # Slide separator patterns
    SEPARATORS = [
        r'^---\s*$',           # Horizontal rule (3 dashes)
        r'^\*\*\*\s*$',       # Horizontal rule (3 asterisks)
        r'^___\s*$',          # Horizontal rule (3 underscores)
        r'^<!--\s*slide\s*-->$',  # HTML comment slide break
        r'^\n\n\n',           # Triple newline
    ]

    def __init__(self):
        self._combined_sep = '|'.join(f'({s})' for s in self.SEPARATORS)

    def parse(self, markdown_text: str) -> List[Slide]:
        """Parse markdown text into a list of Slide objects."""
        raw_slides = self._split_slides(markdown_text)
        slides = []
        for i, raw in enumerate(raw_slides):
            slide = self._parse_slide(raw.strip(), i)
            if slide and (slide.blocks or slide.layout == "blank"):
                slides.append(slide)
        return slides

    def _split_slides(self, text: str) -> List[str]:
        """Split markdown text into individual slide sections."""
        # First, try explicit separators
        parts = re.split(r'^---\s*$|^<!--\s*slide\s*-->$', text, flags=re.MULTILINE | re.IGNORECASE)
        # Filter out empty parts
        parts = [p.strip() for p in parts if p.strip()]
        if len(parts) <= 1:
            # Fall back to splitting by ## headings (h2 becomes new slide)
            parts = self._split_by_headings(text)
        return parts

    def _split_by_headings(self, text: str) -> List[str]:
        """Split text by ## (h2) headings when no explicit separators found."""
        lines = text.split('\n')
        slides = []
        current = []
        for line in lines:
            if re.match(r'^##\s+', line) and current:
                slides.append('\n'.join(current))
                current = [line]
            else:
                current.append(line)
        if current:
            slides.append('\n'.join(current))
        return slides

    def _parse_slide(self, raw: str, index: int) -> Optional[Slide]:
        """Parse a single slide's raw markdown into a Slide object."""
        if not raw.strip():
            return None

        slide = Slide(index=index)
        lines = raw.split('\n')
        i = 0

        # Extract frontmatter / metadata
        i = self._parse_metadata(lines, slide)

        # Parse content blocks
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()

            if not stripped:
                i += 1
                continue

            # Heading
            heading_match = re.match(r'^(#{1,6})\s+(.+?)(?:\s+\{(.+?)\})?\s*$', line)
            if heading_match:
                level = len(heading_match.group(1))
                content = heading_match.group(2).strip()
                attrs = self._parse_inline_attrs(heading_match.group(3))
                block = SlideBlock(
                    block_type="heading",
                    content=content,
                    level=level,
                    attrs=attrs
                )
                if level == 1 and not slide.title:
                    slide.title = content
                slide.blocks.append(block)
                i += 1
                continue

            # Code block
            if stripped.startswith('```'):
                code_lines = []
                language = stripped[3:].strip()
                i += 1
                while i < len(lines) and not lines[i].strip().startswith('```'):
                    code_lines.append(lines[i])
                    i += 1
                block = SlideBlock(
                    block_type="code",
                    content='\n'.join(code_lines),
                    language=language
                )
                slide.blocks.append(block)
                i += 1
                continue

            # Table
            if '|' in stripped and i + 1 < len(lines) and re.match(r'^[\s|:-]+$', lines[i + 1].strip()):
                table_rows, i = self._parse_table(lines, i)
                block = SlideBlock(
                    block_type="table",
                    rows=table_rows
                )
                slide.blocks.append(block)
                continue

            # Blockquote
            if stripped.startswith('>'):
                quote_lines = []
                while i < len(lines) and lines[i].strip().startswith('>'):
                    quote_lines.append(re.sub(r'^>\s?', '', lines[i].strip()))
                    i += 1
                block = SlideBlock(
                    block_type="quote",
                    content='\n'.join(quote_lines)
                )
                slide.blocks.append(block)
                continue

            # Unordered list
            if re.match(r'^[\s]*[-*+]\s+', line):
                items, i = self._parse_list(lines, i, 'unordered')
                block = SlideBlock(
                    block_type="list",
                    items=items,
                    level=len(line) - len(line.lstrip())
                )
                slide.blocks.append(block)
                continue

            # Ordered list
            if re.match(r'^[\s]*\d+\.\s+', line):
                items, i = self._parse_list(lines, i, 'ordered')
                block = SlideBlock(
                    block_type="list",
                    items=items,
                    level=len(line) - len(line.lstrip()),
                    attrs={"ordered": True}
                )
                slide.blocks.append(block)
                continue

            # Horizontal rule
            if re.match(r'^(-{3,}|\*{3,}|_{3,})\s*$', stripped):
                block = SlideBlock(block_type="hr")
                slide.blocks.append(block)
                i += 1
                continue

            # Image
            img_match = re.match(r'^!\[([^\]]*)\]\(([^)]+)\)(?:\s*\{(.+?)\})?\s*$', line)
            if img_match:
                block = SlideBlock(
                    block_type="image",
                    content=img_match.group(2),
                    attrs={
                        "alt": img_match.group(1),
                        **self._parse_inline_attrs(img_match.group(3))
                    }
                )
                slide.blocks.append(block)
                i += 1
                continue

            # Speaker notes
            if stripped.startswith('<!-- notes:'):
                notes_match = re.search(r'<!-- notes:\s*(.+?)\s*-->', stripped, re.DOTALL)
                if notes_match:
                    slide.notes = notes_match.group(1)
                i += 1
                continue

            # Math block
            if stripped.startswith('$$'):
                math_lines = []
                i += 1
                while i < len(lines) and not lines[i].strip().startswith('$$'):
                    math_lines.append(lines[i])
                    i += 1
                block = SlideBlock(
                    block_type="math",
                    content='\n'.join(math_lines)
                )
                slide.blocks.append(block)
                i += 1
                continue

            # Regular text paragraph
            text_lines = []
            while i < len(lines):
                next_line = lines[i].strip()
                if (not next_line or
                    next_line.startswith('#') or
                    next_line.startswith('```') or
                    next_line.startswith('>') or
                    next_line.startswith('<!--') or
                    next_line.startswith('$$') or
                    re.match(r'^[-*+]\s+', next_line) or
                    re.match(r'^\d+\.\s+', next_line) or
                    re.match(r'^(-{3,}|\*{3,}|_{3,})\s*$', next_line) or
                    next_line.startswith('![')):
                    break
                text_lines.append(next_line)
                i += 1
            if text_lines:
                block = SlideBlock(
                    block_type="text",
                    content='\n'.join(text_lines)
                )
                slide.blocks.append(block)

        # Auto-detect title from first heading if not set
        if not slide.title and slide.blocks:
            for block in slide.blocks:
                if block.block_type == "heading":
                    slide.title = block.content
                    break
                elif block.block_type == "text":
                    slide.title = block.content.split('\n')[0][:60]
                    break

        return slide

    def _parse_metadata(self, lines: List[str], slide: Slide) -> int:
        """Parse slide metadata from frontmatter-like attributes."""
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if line.startswith('<!--') and 'layout:' in line.lower():
                layout_match = re.search(r'layout:\s*(\w+)', line, re.IGNORECASE)
                if layout_match:
                    slide.layout = layout_match.group(1).lower()
                i += 1
                continue
            if line.startswith('<!--') and 'transition:' in line.lower():
                trans_match = re.search(r'transition:\s*(\w+)', line, re.IGNORECASE)
                if trans_match:
                    slide.transition = trans_match.group(1).lower()
                i += 1
                continue
            break
        return i

    def _parse_list(self, lines: List[str], start: int, list_type: str) -> Tuple[List[str], int]:
        """Parse a list block and return items and next line index."""
        items = []
        i = start
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            indent = len(line) - len(line.lstrip())

            if list_type == 'unordered':
                match = re.match(r'^(\s*)[-*+]\s+(.+)$', line)
            else:
                match = re.match(r'^(\s*)\d+\.\s+(.+)$', line)

            if match:
                items.append(match.group(2).strip())
                i += 1
            elif stripped and indent > 0:
                # Continuation of previous item
                if items:
                    items[-1] += ' ' + stripped
                i += 1
            else:
                break
        return items, i

    def _parse_table(self, lines: List[str], start: int) -> Tuple[List[List[str]], int]:
        """Parse a markdown table and return rows and next line index."""
        rows = []
        i = start
        while i < len(lines) and '|' in lines[i]:
            cells = [c.strip() for c in lines[i].split('|')]
            # Remove empty first/last cells from leading/trailing |
            if cells and not cells[0]:
                cells = cells[1:]
            if cells and not cells[-1]:
                cells = cells[:-1]
            # Skip separator row
            if i > start and re.match(r'^[\s|:-]+$', lines[i].strip()):
                i += 1
                continue
            rows.append(cells)
            i += 1
        return rows, i

    def _parse_inline_attrs(self, attr_str: Optional[str]) -> dict:
        """Parse inline attributes like {.center .red} into a dict."""
        if not attr_str:
            return {}
        attrs = {}
        for part in attr_str.split():
            if part.startswith('.'):
                cls = part[1:]
                attrs.setdefault('classes', []).append(cls)
            elif '=' in part:
                key, val = part.split('=', 1)
                attrs[key.strip()] = val.strip().strip('"\'')
            else:
                attrs[part] = True
        return attrs
