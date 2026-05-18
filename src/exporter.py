"""
HTML exporter - Exports slides to a standalone HTML presentation file.
"""

from datetime import datetime
from typing import List, Optional
from .parser import Slide, SlideBlock


class HTMLExporter:
    """Exports Slide objects to a standalone HTML presentation."""

    # Theme color mappings for HTML
    HTML_THEMES = {
        "dark": {
            "bg": "#1a1b26",
            "fg": "#c0caf5",
            "title": "#c0caf5",
            "subtitle": "#bb9af7",
            "code_bg": "#24283b",
            "code_fg": "#e0af68",
            "accent": "#7aa2f7",
            "border": "#3b4261",
            "quote": "#9ece6a",
            "keyword": "#f7768e",
            "string": "#e0af68",
            "comment": "#565f89",
        },
        "light": {
            "bg": "#f5f5f5",
            "fg": "#333333",
            "title": "#1a1a2e",
            "subtitle": "#6c5ce7",
            "code_bg": "#e8e8e8",
            "code_fg": "#2d3436",
            "accent": "#0984e3",
            "border": "#dcdde1",
            "quote": "#00b894",
            "keyword": "#d63031",
            "string": "#00b894",
            "comment": "#b2bec3",
        },
        "ocean": {
            "bg": "#0a192f",
            "fg": "#ccd6f6",
            "title": "#ccd6f6",
            "subtitle": "#64ffda",
            "code_bg": "#112240",
            "code_fg": "#e6f1ff",
            "accent": "#64ffda",
            "border": "#233554",
            "quote": "#8892b0",
            "keyword": "#ff79c6",
            "string": "#f1fa8c",
            "comment": "#6272a4",
        },
    }

    def __init__(self, theme: str = "dark"):
        self.theme_name = theme
        self.colors = self.HTML_THEMES.get(theme, self.HTML_THEMES["dark"])

    def export(self, slides: List[Slide], title: str = "SlidePilot Presentation") -> str:
        """Generate a complete HTML presentation file."""
        slides_html = ""
        for i, slide in enumerate(slides):
            slides_html += self._render_slide_html(slide, i)

        css = self._generate_css()

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self._escape(title)}</title>
    <style>
{css}
    </style>
</head>
<body>
    <div class="presentation" id="presentation">
{slides_html}
    </div>
    <div class="controls" id="controls">
        <button onclick="prevSlide()" class="btn">◀ Prev</button>
        <span class="slide-counter" id="slideCounter">1 / {len(slides)}</span>
        <button onclick="nextSlide()" class="btn">Next ▶</button>
    </div>
    <div class="progress-bar" id="progressBar">
        <div class="progress-fill" id="progressFill"></div>
    </div>
    <script>
let currentSlide = 0;
const totalSlides = {len(slides)};

function showSlide(n) {{
    const slides = document.querySelectorAll('.slide');
    slides.forEach((s, i) => s.classList.toggle('active', i === n));
    document.getElementById('slideCounter').textContent = (n + 1) + ' / ' + totalSlides;
    const pct = ((n + 1) / totalSlides) * 100;
    document.getElementById('progressFill').style.width = pct + '%';
}}

function nextSlide() {{
    if (currentSlide < totalSlides - 1) {{
        currentSlide++;
        showSlide(currentSlide);
    }}
}}

function prevSlide() {{
    if (currentSlide > 0) {{
        currentSlide--;
        showSlide(currentSlide);
    }}
}}

document.addEventListener('keydown', (e) => {{
    if (e.key === 'ArrowRight' || e.key === ' ') nextSlide();
    else if (e.key === 'ArrowLeft') prevSlide();
    else if (e.key === 'Home') {{ currentSlide = 0; showSlide(0); }}
    else if (e.key === 'End') {{ currentSlide = totalSlides - 1; showSlide(currentSlide); }}
}});

document.addEventListener('touchstart', (e) => {{
    const startX = e.touches[0].clientX;
    document.addEventListener('touchend', (e2) => {{
        const diff = startX - e2.changedTouches[0].clientX;
        if (Math.abs(diff) > 50) {{
            if (diff > 0) nextSlide();
            else prevSlide();
        }}
    }}, {{ once: true }});
}});

showSlide(0);
    </script>
</body>
</html>"""
        return html

    def _render_slide_html(self, slide: Slide, index: int) -> str:
        """Render a single slide to HTML."""
        content_html = ""
        for block in slide.blocks:
            content_html += self._render_block_html(block)

        notes_html = ""
        if slide.notes:
            notes_html = f'<div class="speaker-notes">{self._escape(slide.notes)}</div>'

        return f"""        <div class="slide{' active' if index == 0 else ''}" data-index="{index}">
            <div class="slide-content">
{content_html}
            </div>
{notes_html}
        </div>
"""

    def _render_block_html(self, block: SlideBlock) -> str:
        """Render a single block to HTML."""
        if block.block_type == "heading":
            tag = f"h{min(block.level, 6)}"
            cls = f"heading h{block.level}"
            return f'                <{tag} class="{cls}">{self._process_inline_html(block.content)}</{tag}>\n'

        elif block.block_type == "text":
            return f'                <p class="text">{self._process_inline_html(block.content)}</p>\n'

        elif block.block_type == "code":
            escaped = self._escape(block.content)
            lang_attr = f' data-lang="{block.language}"' if block.language else ""
            return f'                <pre class="code-block"{lang_attr}><code>{escaped}</code></pre>\n'

        elif block.block_type == "list":
            tag = "ol" if block.attrs.get("ordered") else "ul"
            items = "\n".join(
                f'                    <li>{self._process_inline_html(item)}</li>'
                for item in block.items
            )
            return f'                <{tag} class="list">\n{items}\n                </{tag}>\n'

        elif block.block_type == "table":
            rows_html = ""
            for i, row in enumerate(block.rows):
                tag = "th" if i == 0 else "td"
                cells = "".join(f"<{tag}>{self._escape(cell)}</{tag}>" for cell in row)
                rows_html += f"                    <tr>{cells}</tr>\n"
            return f'                <table class="table">\n{rows_html}                </table>\n'

        elif block.block_type == "quote":
            return f'                <blockquote class="quote">{self._process_inline_html(block.content)}</blockquote>\n'

        elif block.block_type == "hr":
            return '                <hr class="divider">\n'

        elif block.block_type == "image":
            alt = block.attrs.get("alt", "")
            return f'                <div class="image-placeholder">🖼 {self._escape(alt)}</div>\n'

        elif block.block_type == "math":
            return f'                <div class="math-block">{self._escape(block.content)}</div>\n'

        return ""

    def _process_inline_html(self, text: str) -> str:
        """Process inline markdown formatting to HTML."""
        # Inline code
        text = text.replace('`', '<code class="inline-code">').replace('`', '</code>')
        # This is simplified - handle pairs properly
        import re
        text = re.sub(r'`([^`]+)`', r'<code class="inline-code">\1</code>', text)
        # Bold
        text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
        # Italic
        text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
        # Links
        text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)
        return text

    def _escape(self, text: str) -> str:
        """Escape HTML special characters."""
        return (text
                .replace('&', '&amp;')
                .replace('<', '&lt;')
                .replace('>', '&gt;')
                .replace('"', '&quot;'))

    def _generate_css(self) -> str:
        """Generate CSS styles for the presentation."""
        c = self.colors
        return f"""        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            background: {c['bg']};
            color: {c['fg']};
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            overflow: hidden;
            height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }}

        .presentation {{
            width: 100%;
            max-width: 960px;
            height: calc(100vh - 80px);
            position: relative;
        }}

        .slide {{
            display: none;
            padding: 60px 80px;
            height: 100%;
            overflow-y: auto;
            animation: fadeIn 0.3s ease;
        }}

        .slide.active {{
            display: block;
        }}

        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(10px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        .heading {{
            margin-bottom: 24px;
            color: {c['title']};
        }}

        .h1 {{
            font-size: 2.5em;
            font-weight: 700;
            text-align: center;
            margin-bottom: 16px;
        }}

        .h2 {{
            font-size: 1.8em;
            font-weight: 600;
            border-bottom: 2px solid {c['border']};
            padding-bottom: 12px;
        }}

        .h3 {{
            font-size: 1.4em;
            font-weight: 500;
            color: {c['subtitle']};
        }}

        .text {{
            font-size: 1.2em;
            line-height: 1.8;
            margin-bottom: 16px;
        }}

        .code-block {{
            background: {c['code_bg']};
            color: {c['code_fg']};
            padding: 20px 24px;
            border-radius: 8px;
            border-left: 4px solid {c['accent']};
            font-family: 'JetBrains Mono', 'Fira Code', 'Consolas', monospace;
            font-size: 0.9em;
            line-height: 1.6;
            overflow-x: auto;
            margin: 16px 0;
        }}

        .inline-code {{
            background: {c['code_bg']};
            color: {c['code_fg']};
            padding: 2px 6px;
            border-radius: 4px;
            font-family: 'JetBrains Mono', 'Fira Code', monospace;
            font-size: 0.85em;
        }}

        .list {{
            font-size: 1.1em;
            line-height: 2;
            padding-left: 32px;
            margin: 16px 0;
        }}

        .list li::marker {{
            color: {c['accent']};
        }}

        .table {{
            width: 100%;
            border-collapse: collapse;
            margin: 16px 0;
            font-size: 1em;
        }}

        .table th {{
            background: {c['code_bg']};
            color: {c['accent']};
            padding: 12px 16px;
            text-align: left;
            border-bottom: 2px solid {c['accent']};
            font-weight: 600;
        }}

        .table td {{
            padding: 10px 16px;
            border-bottom: 1px solid {c['border']};
        }}

        .table tr:hover {{
            background: {c['code_bg']};
        }}

        .quote {{
            border-left: 4px solid {c['quote']};
            padding: 16px 24px;
            margin: 16px 0;
            background: {c['code_bg']};
            border-radius: 0 8px 8px 0;
            font-style: italic;
            color: {c['quote']};
        }}

        .divider {{
            border: none;
            border-top: 1px solid {c['border']};
            margin: 24px 0;
        }}

        .image-placeholder {{
            text-align: center;
            padding: 40px;
            background: {c['code_bg']};
            border-radius: 8px;
            color: {c['fg']};
            font-size: 1.2em;
        }}

        .math-block {{
            text-align: center;
            font-family: 'Times New Roman', serif;
            font-size: 1.3em;
            padding: 20px;
            background: {c['code_bg']};
            border-radius: 8px;
            margin: 16px 0;
        }}

        .speaker-notes {{
            display: none;
            position: fixed;
            bottom: 80px;
            left: 20px;
            right: 20px;
            background: rgba(0,0,0,0.85);
            color: #fff;
            padding: 16px 24px;
            border-radius: 8px;
            font-size: 0.9em;
        }}

        .controls {{
            position: fixed;
            bottom: 20px;
            display: flex;
            align-items: center;
            gap: 20px;
            z-index: 10;
        }}

        .btn {{
            background: {c['accent']};
            color: {c['bg']};
            border: none;
            padding: 10px 24px;
            border-radius: 8px;
            font-size: 1em;
            cursor: pointer;
            transition: opacity 0.2s;
            font-weight: 600;
        }}

        .btn:hover {{
            opacity: 0.8;
        }}

        .slide-counter {{
            color: {c['fg']};
            font-size: 1em;
            opacity: 0.7;
        }}

        .progress-bar {{
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: {c['border']};
        }}

        .progress-fill {{
            height: 100%;
            background: {c['accent']};
            transition: width 0.3s ease;
            width: 0%;
        }}

        strong {{ color: {c['title']}; }}
        em {{ color: {c['subtitle']}; }}
        a {{ color: {c['accent']}; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}"""
