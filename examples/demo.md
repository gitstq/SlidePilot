# SlidePilot Example Presentation

> Turn your Markdown into beautiful terminal presentations

---

## ✨ Why SlidePilot?

- **Zero Dependencies** - Pure Python, no pip install needed
- **Beautiful Themes** - 6 built-in color themes
- **Smart Rendering** - Auto-fit to terminal size
- **Code Highlighting** - Syntax highlighting for 6+ languages
- **HTML Export** - One-click export to standalone HTML
- **Speaker Notes** - Built-in notes support

---

## 🚀 Quick Start

Create a markdown file with `---` separators between slides:

```markdown
# My Presentation

Content here...

---

## Next Slide
More content...
```

Then run:

```bash
python slidepilot.py presentation.md
```

---

## 🎨 Themes

| Theme | Style | Best For |
|-------|-------|----------|
| Dark | Default dark | General use |
| Light | Clean light | Bright rooms |
| Ocean | Blue tones | Tech talks |
| Forest | Green tones | Nature topics |
| Sunset | Warm colors | Creative talks |
| Monokai | Classic dev | Developer talks |

Switch themes during presentation with **T** key

---

## ⌨️ Keyboard Controls

- **←/→** or **H/L** - Navigate slides
- **Space/Enter** - Next slide
- **G** - Go to slide number
- **T** - Switch theme
- **B** - Blank screen (pause)
- **N** - Toggle speaker notes
- **F** - Slide overview
- **E** - Export to HTML
- **Q/Esc** - Quit

---

## 📝 Code Highlighting

Python example:

```python
def fibonacci(n: int) -> list:
    """Generate Fibonacci sequence."""
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[-1] + fib[-2])
    return fib[:n]

# Generate first 10 numbers
result = fibonacci(10)
print(result)  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

JavaScript example:

```javascript
const greet = (name) => {
    return `Hello, ${name}!`;
};

console.log(greet("World"));
```

---

## 📊 Tables & Formatting

| Feature | Status | Priority |
|---------|--------|----------|
| Markdown parsing | ✅ Done | High |
| Theme engine | ✅ Done | High |
| Code highlighting | ✅ Done | Medium |
| HTML export | ✅ Done | Medium |
| PDF export | 🔜 Soon | Low |

> 💡 **Pro tip:** Use `<!-- notes: your notes here -->` to add speaker notes!

---

## 🔧 Advanced Features

### Speaker Notes
Add notes to any slide using HTML comments:

```markdown
<!-- notes: Remember to explain the architecture first -->
```

### Slide Metadata
Control layout and transitions:

```markdown
<!-- layout: centered -->
<!-- transition: fade -->
```

### Math Support
Display mathematical formulas:

$$
E = mc^2
$$

---

## 🏗️ Architecture

SlidePilot is built with a clean modular architecture:

1. **Parser** - Markdown → structured Slide objects
2. **Theme Engine** - Color scheme management
3. **Renderer** - Terminal output with ANSI codes
4. **Engine** - Presentation controller & navigation
5. **Exporter** - HTML/PDF export functionality

---

## 🤝 Contributing

We welcome contributions! Here's how:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new features
5. Submit a Pull Request

---

## 📄 Thank You!

### Resources

- 📦 GitHub: `github.com/gitstq/SlidePilot`
- 📖 Documentation: See README.md
- 🐛 Issues: GitHub Issues page

> Built with ❤️ using pure Python - zero dependencies required

<!-- notes: Thank the audience, open for Q&A -->
