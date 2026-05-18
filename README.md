<p align="center">
  <a href="#简体中文">简体中文</a> | <a href="#繁體中文">繁體中文</a> | <a href="#english">English</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Dependencies-Zero-success.svg" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Version-1.0.0-orange.svg" alt="Version 1.0.0">
</p>

---

<a id="简体中文"></a>

# 🎬 SlidePilot — 轻量级终端 Markdown 幻灯片智能演示引擎

> 用最纯粹的方式，把 Markdown 变成优雅的终端幻灯片演示。

---

## 🎉 项目介绍

**SlidePilot** 是一款零依赖、纯 Python 实现的终端 Markdown 幻灯片演示引擎。你只需要一个 Markdown 文件和一台装有 Python 3.8+ 的机器，就能在终端中呈现精美的幻灯片演示。

无论是技术分享、代码教学还是团队汇报，SlidePilot 都能让你告别臃肿的演示工具，回归内容本身。

### 项目亮点

- **零依赖** — 不需要 `pip install` 任何第三方库，纯标准库实现
- **开箱即用** — 单文件即可运行，复制即走
- **智能渲染** — 自动适配终端窗口尺寸，内容始终居中美观
- **丰富主题** — 6 套精心调配的配色方案，覆盖多种使用场景
- **代码高亮** — 内置 Python、JavaScript、Go、Rust、Bash 语法着色
- **一键导出** — 支持导出为独立 HTML 文件，方便分享

---

## 📸 演示截图

```
┌──────────────────────────────────────────────────────────┐
│                                                          │
│            ✨ SlidePilot 演示引擎                        │
│            轻量级终端 Markdown 幻灯片                     │
│                                                          │
│            • 零依赖纯 Python 实现                        │
│            • 6 套内置配色主题                             │
│            • 智能终端自适应                               │
│            • 代码语法高亮                                 │
│                                                          │
│  ◀ 3/10                                    ⏱ 00:05:23  │
└──────────────────────────────────────────────────────────┘
```

> 实际效果以终端渲染为准，上图为 ASCII 示意。

---

## ✨ 核心特性

### 🎨 6 套内置主题

| 主题 | 风格 | 适用场景 |
|------|------|----------|
| **dark** | 经典深色（默认） | 通用场景 |
| **light** | 清爽浅色 | 明亮环境 |
| **ocean** | 海洋蓝调 | 技术演讲 |
| **forest** | 森林绿意 | 自然主题 |
| **sunset** | 暖色日落 | 创意分享 |
| **monokai** | 经典开发者 | 代码演示 |

### ⌨️ 键盘导航

| 按键 | 功能 |
|------|------|
| `←` / `→` 或 `H` / `L` | 上一页 / 下一页 |
| `Space` / `Enter` | 下一页 |
| `Home` / `End` | 第一页 / 最后一页 |
| `G` | 跳转到指定页码 |
| `T` | 切换主题 |
| `B` | 黑屏暂停 |
| `N` | 显示/隐藏演讲者备注 |
| `R` | 重置计时器 |
| `F` / `O` | 幻灯片总览模式 |
| `E` | 导出为 HTML |
| `?` | 显示帮助 |
| `Q` / `Esc` | 退出 |

### 📝 Markdown 支持

SlidePilot 支持以下 Markdown 元素：

- **标题** — `#`、`##`、`###` 多级标题
- **文本** — 段落、加粗、斜体、行内代码、链接
- **代码块** — 带语法高亮的围栏代码块
- **列表** — 有序列表和无序列表
- **表格** — GFM 风格表格
- **引用** — 块引用
- **图片** — 图片展示
- **数学公式** — LaTeX 数学公式
- **分割线** — 水平分隔线 `---`
- **演讲者备注** — 通过 HTML 注释 `<!-- notes: ... -->` 添加

---

## 🚀 快速开始

### 环境要求

- **Python** 3.8 或更高版本
- 兼容 ANSI 转义码的终端（Linux / macOS / Windows Terminal）

### 安装方式

**方式一：直接下载（推荐）**

```bash
# 克隆仓库
git clone https://github.com/gitstq/SlidePilot.git
cd SlidePilot

# 无需安装任何依赖，直接运行
python slidepilot.py examples/demo.md
```

**方式二：使用 pip 安装**

```bash
pip install slidepilot

# 安装后可直接使用命令
slidepilot your_presentation.md
```

### 运行演示

```bash
# 使用默认 dark 主题
python slidepilot.py examples/demo.md

# 指定主题
python slidepilot.py examples/demo.md -t ocean

# 查看所有可用主题
python slidepilot.py -l

# 查看演示文件信息
python slidepilot.py examples/demo.md -i

# 导出为 HTML
python slidepilot.py examples/demo.md -e output.html
```

### 编写你的第一份演示

创建一个 Markdown 文件，用 `---` 分隔每一页幻灯片：

```markdown
# 我的第一份演示

> 用 SlidePilot 开启终端演示之旅

---

## 为什么选择 SlidePilot？

- **零依赖** — 纯 Python，无需安装额外包
- **轻量级** — 单文件运行，复制即走
- **多主题** — 6 套精心设计的配色方案

---

## 代码展示

```python
def hello():
    print("Hello, SlidePilot!")
```

---

## 谢谢观看

> Built with ❤️ using pure Python
```

然后运行：

```bash
python slidepilot.py my_slides.md
```

---

## 📖 详细使用指南

### 命令行参数

```
用法: slidepilot <markdown文件> [选项]

参数:
  file                   Markdown 演示文件路径

选项:
  -t, --theme THEME      配色主题 (dark, light, ocean, forest, sunset, monokai)
  -l, --list-themes      列出所有可用主题
  -e, --export FILE      导出为 HTML 文件
  -i, --info             显示演示文件信息
  -v, --version          显示版本号
  -h, --help             显示帮助信息
```

### 演示者备注

在任意幻灯片中添加 HTML 注释格式的备注，演示时按 `N` 键即可查看：

```markdown
## 重要概念

这里是要展示的内容...

<!-- notes: 这部分需要重点讲解架构设计的思路 -->
```

### 演示信息查看

使用 `-i` 参数可以预览演示文稿的结构信息，包括总页数、每页标题和内容类型：

```bash
python slidepilot.py presentation.md -i
```

### HTML 导出

将演示文稿导出为独立的 HTML 文件，方便在浏览器中查看或分享给他人：

```bash
python slidepilot.py presentation.md -e slides.html
```

导出的 HTML 文件是自包含的，无需额外依赖即可在浏览器中正常显示。

### 终端自适应

SlidePilot 会自动检测当前终端窗口的尺寸，并据此调整内容布局。如果你在演示过程中调整了终端窗口大小，渲染结果也会实时更新。

---

## 💡 设计思路与迭代规划

### 设计理念

SlidePilot 的核心设计理念可以概括为三个关键词：

1. **纯粹** — 零第三方依赖，仅使用 Python 标准库，确保在任何 Python 3.8+ 环境下都能运行
2. **轻量** — 代码结构精简，单文件即可启动，不引入不必要的复杂度
3. **实用** — 覆盖演示场景的核心需求，不过度设计，保持工具的简洁高效

### 架构设计

SlidePilot 采用模块化的分层架构：

```
slidepilot.py          # CLI 入口 & 参数解析
src/
├── parser.py          # Markdown 解析器 → 结构化 Slide 对象
├── themes.py          # 主题引擎 → 配色方案管理
├── renderer.py        # 渲染器 → 终端 ANSI 输出
├── engine.py          # 演示引擎 → 导航 & 交互控制
└── exporter.py        # 导出器 → HTML 文件生成
```

### 迭代规划

| 阶段 | 内容 | 状态 |
|------|------|------|
| v1.0 | 核心功能：Markdown 解析、主题、代码高亮、HTML 导出 | ✅ 已完成 |
| v1.1 | 自定义主题支持（JSON 配置文件） | 🔜 规划中 |
| v1.2 | PDF 导出功能 | 🔜 规划中 |
| v1.3 | 演示过渡动画效果 | 🔜 规划中 |
| v2.0 | 插件系统 & 扩展生态 | 💭 远期愿景 |

---

## 📦 打包与部署指南

### 使用 setuptools 构建

项目已配置 `pyproject.toml`，可直接使用标准工具构建：

```bash
# 安装构建工具
pip install build

# 构建 sdist 和 wheel
python -m build

# 生成的包在 dist/ 目录下
ls dist/
# slidepilot-1.0.0.tar.gz
# slidepilot-1.0.0-py3-none-any.whl
```

### 本地安装

```bash
# 从源码安装（开发模式）
pip install -e .

# 或直接安装
pip install .
```

### 分发

构建完成后，可以将包上传到 PyPI：

```bash
# 上传到 PyPI（需要 twine）
pip install twine
twine upload dist/*
```

### 作为单文件分发

SlidePilot 的核心优势之一是支持单文件运行。你可以直接将 `slidepilot.py` 和 `src/` 目录打包分发，接收方无需安装任何依赖即可使用：

```bash
# 打包为压缩文件
tar -czf slidepilot-v1.0.0.tar.gz slidepilot.py src/

# 接收方解压后直接运行
python slidepilot.py presentation.md
```

---

## 🤝 贡献指南

我们欢迎并感谢每一位贡献者！以下是参与贡献的流程：

### 如何贡献

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature-name`
3. 提交你的改动：`git commit -m 'feat: 添加某功能'`
4. 推送到远程分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

### 贡献规范

- **代码风格** — 遵循 PEP 8 规范
- **提交信息** — 使用 [Conventional Commits](https://www.conventionalcommits.org/) 格式
- **测试覆盖** — 新功能请附带对应的测试用例
- **文档更新** — 如涉及功能变更，请同步更新 README

### 报告问题

如果你发现了 Bug 或有功能建议，请在 [GitHub Issues](https://github.com/gitstq/SlidePilot/issues) 中提交，并尽量附上复现步骤和环境信息。

---

## 📄 开源协议说明

本项目基于 **[MIT License](https://opensource.org/licenses/MIT)** 开源。

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

这意味着你可以自由地使用、复制、修改、合并、发布、分发本软件，但请保留原始的版权声明和许可声明。

---

<p align="center">
  <b>SlidePilot</b> — 用最纯粹的方式做演示<br>
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

---
---

<a id="繁體中文"></a>

# 🎬 SlidePilot — 輕量級終端 Markdown 幻燈片智慧演示引擎

> 用最純粹的方式，把 Markdown 變成優雅的終端幻燈片演示。

---

## 🎉 專案介紹

**SlidePilot** 是一款零依賴、純 Python 實作的終端 Markdown 幻燈片演示引擎。你只需要一個 Markdown 檔案和一台安裝了 Python 3.8+ 的機器，就能在終端中呈現精美的幻燈片演示。

無論是技術分享、程式碼教學還是團隊彙報，SlidePilot 都能讓你告別臃腫的演示工具，回歸內容本身。

### 專案亮點

- **零依賴** — 不需要 `pip install` 任何第三方函式庫，純標準函式庫實作
- **開箱即用** — 單檔案即可執行，複製即走
- **智慧渲染** — 自動適配終端視窗尺寸，內容始終居中美觀
- **豐富主題** — 6 套精心調配的配色方案，涵蓋多種使用場景
- **程式碼高亮** — 內建 Python、JavaScript、Go、Rust、Bash 語法著色
- **一鍵匯出** — 支援匯出為獨立 HTML 檔案，方便分享

---

## 📸 演示截圖

```
┌──────────────────────────────────────────────────────────┐
│                                                          │
│            ✨ SlidePilot 演示引擎                        │
│            輕量級終端 Markdown 幻燈片                     │
│                                                          │
│            • 零依賴純 Python 實作                        │
│            • 6 套內建配色主題                             │
│            • 智慧終端自適應                               │
│            • 程式碼語法高亮                               │
│                                                          │
│  ◀ 3/10                                    ⏱ 00:05:23  │
└──────────────────────────────────────────────────────────┘
```

> 實際效果以終端渲染為準，上圖為 ASCII 示意。

---

## ✨ 核心特性

### 🎨 6 套內建主題

| 主題 | 風格 | 適用場景 |
|------|------|----------|
| **dark** | 經典深色（預設） | 通用場景 |
| **light** | 清爽淺色 | 明亮環境 |
| **ocean** | 海洋藍調 | 技術演講 |
| **forest** | 森林綠意 | 自然主題 |
| **sunset** | 暖色日落 | 創意分享 |
| **monokai** | 經典開發者 | 程式碼演示 |

### ⌨️ 鍵盤導航

| 按鍵 | 功能 |
|------|------|
| `←` / `→` 或 `H` / `L` | 上一頁 / 下一頁 |
| `Space` / `Enter` | 下一頁 |
| `Home` / `End` | 第一頁 / 最後一頁 |
| `G` | 跳轉到指定頁碼 |
| `T` | 切換主題 |
| `B` | 黑暫停畫面 |
| `N` | 顯示/隱藏演講者備註 |
| `R` | 重置計時器 |
| `F` / `O` | 幻燈片總覽模式 |
| `E` | 匯出為 HTML |
| `?` | 顯示說明 |
| `Q` / `Esc` | 結束 |

### 📝 Markdown 支援

SlidePilot 支援以下 Markdown 元素：

- **標題** — `#`、`##`、`###` 多級標題
- **文字** — 段落、粗體、斜體、行內程式碼、連結
- **程式碼區塊** — 帶語法高亮的圍欄程式碼區塊
- **列表** — 有序列表和無序列表
- **表格** — GFM 風格表格
- **引用** — 區塊引用
- **圖片** — 圖片展示
- **數學公式** — LaTeX 數學公式
- **分隔線** — 水平分隔線 `---`
- **演講者備註** — 透過 HTML 註解 `<!-- notes: ... -->` 新增

---

## 🚀 快速開始

### 環境需求

- **Python** 3.8 或更高版本
- 相容 ANSI 跳脫碼的終端（Linux / macOS / Windows Terminal）

### 安裝方式

**方式一：直接下載（推薦）**

```bash
# 複製仓库
git clone https://github.com/gitstq/SlidePilot.git
cd SlidePilot

# 無需安裝任何依賴，直接執行
python slidepilot.py examples/demo.md
```

**方式二：使用 pip 安裝**

```bash
pip install slidepilot

# 安裝後可直接使用指令
slidepilot your_presentation.md
```

### 執行演示

```bash
# 使用預設 dark 主題
python slidepilot.py examples/demo.md

# 指定主題
python slidepilot.py examples/demo.md -t ocean

# 查看所有可用主題
python slidepilot.py -l

# 查看演示檔案資訊
python slidepilot.py examples/demo.md -i

# 匯出為 HTML
python slidepilot.py examples/demo.md -e output.html
```

### 撰寫你的第一份演示

建立一個 Markdown 檔案，用 `---` 分隔每一頁幻燈片：

```markdown
# 我的第一份演示

> 用 SlidePilot 開啟終端演示之旅

---

## 為什麼選擇 SlidePilot？

- **零依賴** — 純 Python，無需安裝額外套件
- **輕量級** — 單檔案執行，複製即走
- **多主題** — 6 套精心設計的配色方案

---

## 程式碼展示

```python
def hello():
    print("Hello, SlidePilot!")
```

---

## 謝謝觀看

> Built with ❤️ using pure Python
```

然後執行：

```bash
python slidepilot.py my_slides.md
```

---

## 📖 詳細使用指南

### 命令列參數

```
用法: slidepilot <markdown檔案> [選項]

參數:
  file                   Markdown 演示檔案路徑

選項:
  -t, --theme THEME      配色主題 (dark, light, ocean, forest, sunset, monokai)
  -l, --list-themes      列出所有可用主題
  -e, --export FILE      匯出為 HTML 檔案
  -i, --info             顯示演示檔案資訊
  -v, --version          顯示版本號
  -h, --help             顯示說明資訊
```

### 演講者備註

在任意幻燈片中新增 HTML 註解格式的備註，演示時按 `N` 鍵即可查看：

```markdown
## 重要概念

這裡是要展示的內容...

<!-- notes: 這部分需要重點講解架構設計的思路 -->
```

### 演示資訊查看

使用 `-i` 參數可以預覽演示文稿的結構資訊，包括總頁數、每頁標題和內容類型：

```bash
python slidepilot.py presentation.md -i
```

### HTML 匯出

將演示文稿匯出為獨立的 HTML 檔案，方便在瀏覽器中檢視或分享給他人：

```bash
python slidepilot.py presentation.md -e slides.html
```

匯出的 HTML 檔案是自包含的，無需額外依賴即可在瀏覽器中正常顯示。

### 終端自適應

SlidePilot 會自動偵測目前終端視窗的尺寸，並據此調整內容佈局。如果你在演示過程中調整了終端視窗大小，渲染結果也會即時更新。

---

## 💡 設計思路與迭代規劃

### 設計理念

SlidePilot 的核心設計理念可以概括為三個關鍵詞：

1. **純粹** — 零第三方依賴，僅使用 Python 標準函式庫，確保在任何 Python 3.8+ 環境下都能執行
2. **輕量** — 程式碼結構精簡，單檔案即可啟動，不引入不必要的複雜度
3. **實用** — 涵蓋演示場景的核心需求，不過度設計，保持工具的簡潔高效

### 架構設計

SlidePilot 採用模組化的分層架構：

```
slidepilot.py          # CLI 入口 & 參數解析
src/
├── parser.py          # Markdown 解析器 → 結構化 Slide 物件
├── themes.py          # 主題引擎 → 配色方案管理
├── renderer.py        # 渲染器 → 終端 ANSI 輸出
├── engine.py          # 演示引擎 → 導航 & 互動控制
└── exporter.py        # 匯出器 → HTML 檔案生成
```

### 迭代規劃

| 階段 | 內容 | 狀態 |
|------|------|------|
| v1.0 | 核心功能：Markdown 解析、主題、程式碼高亮、HTML 匯出 | ✅ 已完成 |
| v1.1 | 自訂主題支援（JSON 設定檔） | 🔜 規劃中 |
| v1.2 | PDF 匯出功能 | 🔜 規劃中 |
| v1.3 | 演示過渡動畫效果 | 🔜 規劃中 |
| v2.0 | 外掛系統 & 擴充生態 | 💭 遠期願景 |

---

## 📦 打包與部署指南

### 使用 setuptools 建置

專案已配置 `pyproject.toml`，可直接使用標準工具建置：

```bash
# 安裝建置工具
pip install build

# 建置 sdist 和 wheel
python -m build

# 生成的套件在 dist/ 目錄下
ls dist/
# slidepilot-1.0.0.tar.gz
# slidepilot-1.0.0-py3-none-any.whl
```

### 本地安裝

```bash
# 從原始碼安裝（開發模式）
pip install -e .

# 或直接安裝
pip install .
```

### 發布

建置完成後，可以將套件上傳到 PyPI：

```bash
# 上傳到 PyPI（需要 twine）
pip install twine
twine upload dist/*
```

### 作為單檔案分發

SlidePilot 的核心優勢之一是支援單檔案執行。你可以直接將 `slidepilot.py` 和 `src/` 目錄打包分發，接收方無需安裝任何依賴即可使用：

```bash
# 打包為壓縮檔案
tar -czf slidepilot-v1.0.0.tar.gz slidepilot.py src/

# 接收方解壓縮後直接執行
python slidepilot.py presentation.md
```

---

## 🤝 貢獻指南

我們歡迎並感謝每一位貢獻者！以下是參與貢獻的流程：

### 如何貢獻

1. **Fork** 本倉庫
2. 建立特性分支：`git checkout -b feature/your-feature-name`
3. 提交你的變更：`git commit -m 'feat: 新增某功能'`
4. 推送到遠端分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

### 貢獻規範

- **程式碼風格** — 遵循 PEP 8 規範
- **提交資訊** — 使用 [Conventional Commits](https://www.conventionalcommits.org/) 格式
- **測試覆蓋** — 新功能請附帶對應的測試案例
- **文件更新** — 如涉及功能變更，請同步更新 README

### 回報問題

如果你發現了 Bug 或有功能建議，請在 [GitHub Issues](https://github.com/gitstq/SlidePilot/issues) 中提交，並盡量附上重現步驟和環境資訊。

---

## 📄 開源協議說明

本專案基於 **[MIT License](https://opensource.org/licenses/MIT)** 開源。

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

這意味著你可以自由地使用、複製、修改、合併、發布、分發本軟體，但請保留原始的著作權聲明和許可聲明。

---

<p align="center">
  <b>SlidePilot</b> — 用最純粹的方式做演示<br>
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

---
---

<a id="english"></a>

# 🎬 SlidePilot — Lightweight Terminal Markdown Slide Presentation Engine

> Turn your Markdown into elegant terminal presentations, the purest way possible.

---

## 🎉 Project Introduction

**SlidePilot** is a zero-dependency, pure Python terminal Markdown slide presentation engine. All you need is a Markdown file and a machine with Python 3.8+ to deliver beautiful slide presentations right from your terminal.

Whether it's a tech talk, a code walkthrough, or a team standup, SlidePilot lets you ditch bloated presentation tools and focus on what matters — your content.

### Highlights

- **Zero Dependencies** — No third-party packages required, built entirely on the Python standard library
- **Ready to Run** — Single-file execution, copy and go
- **Smart Rendering** — Automatically adapts to your terminal window size, content always centered and polished
- **Rich Themes** — 6 carefully crafted color schemes for diverse use cases
- **Syntax Highlighting** — Built-in support for Python, JavaScript, Go, Rust, and Bash
- **One-Click Export** — Export to standalone HTML files for easy sharing

---

## 📸 Demo Screenshot

```
┌──────────────────────────────────────────────────────────┐
│                                                          │
│            ✨ SlidePilot Presentation Engine             │
│            Lightweight Terminal Markdown Slides          │
│                                                          │
│            • Zero dependencies, pure Python              │
│            • 6 built-in color themes                     │
│            • Smart terminal auto-sizing                  │
│            • Syntax highlighting                         │
│                                                          │
│  ◀ 3/10                                    ⏱ 00:05:23  │
└──────────────────────────────────────────────────────────┘
```

> Actual rendering may vary. The above is an ASCII illustration.

---

## ✨ Core Features

### 🎨 6 Built-in Themes

| Theme | Style | Best For |
|-------|-------|----------|
| **dark** | Classic dark (default) | General use |
| **light** | Clean light | Bright environments |
| **ocean** | Ocean blue | Tech talks |
| **forest** | Forest green | Nature topics |
| **sunset** | Warm sunset | Creative sessions |
| **monokai** | Classic developer | Code demos |

### ⌨️ Keyboard Navigation

| Key | Action |
|-----|--------|
| `←` / `→` or `H` / `L` | Previous / Next slide |
| `Space` / `Enter` | Next slide |
| `Home` / `End` | First / Last slide |
| `G` | Go to slide number |
| `T` | Switch theme |
| `B` | Blank screen (pause) |
| `N` | Toggle speaker notes |
| `R` | Reset timer |
| `F` / `O` | Slide overview mode |
| `E` | Export to HTML |
| `?` | Show help |
| `Q` / `Esc` | Quit |

### 📝 Markdown Support

SlidePilot supports the following Markdown elements:

- **Headings** — `#`, `##`, `###` multi-level headings
- **Text** — Paragraphs, bold, italic, inline code, links
- **Code Blocks** — Fenced code blocks with syntax highlighting
- **Lists** — Ordered and unordered lists
- **Tables** — GFM-style tables
- **Blockquotes** — Block quotes
- **Images** — Image display
- **Math** — LaTeX math formulas
- **Horizontal Rules** — `---` separators
- **Speaker Notes** — Via HTML comments `<!-- notes: ... -->`

---

## 🚀 Quick Start

### Requirements

- **Python** 3.8 or later
- A terminal with ANSI escape code support (Linux / macOS / Windows Terminal)

### Installation

**Option 1: Clone directly (recommended)**

```bash
# Clone the repository
git clone https://github.com/gitstq/SlidePilot.git
cd SlidePilot

# No dependencies to install — run directly
python slidepilot.py examples/demo.md
```

**Option 2: Install via pip**

```bash
pip install slidepilot

# Use the CLI command after installation
slidepilot your_presentation.md
```

### Run the Demo

```bash
# With the default dark theme
python slidepilot.py examples/demo.md

# Specify a theme
python slidepilot.py examples/demo.md -t ocean

# List all available themes
python slidepilot.py -l

# Show presentation info
python slidepilot.py examples/demo.md -i

# Export to HTML
python slidepilot.py examples/demo.md -e output.html
```

### Write Your First Presentation

Create a Markdown file and separate slides with `---`:

```markdown
# My First Presentation

> Start your terminal presentation journey with SlidePilot

---

## Why SlidePilot?

- **Zero Dependencies** — Pure Python, no extra packages needed
- **Lightweight** — Single-file execution, copy and go
- **Multiple Themes** — 6 carefully designed color schemes

---

## Code Showcase

```python
def hello():
    print("Hello, SlidePilot!")
```

---

## Thank You

> Built with ❤️ using pure Python
```

Then run:

```bash
python slidepilot.py my_slides.md
```

---

## 📖 Detailed Usage Guide

### Command-Line Arguments

```
Usage: slidepilot <markdown_file> [options]

Arguments:
  file                   Path to the Markdown presentation file

Options:
  -t, --theme THEME      Color theme (dark, light, ocean, forest, sunset, monokai)
  -l, --list-themes      List all available themes
  -e, --export FILE      Export to an HTML file
  -i, --info             Show presentation info
  -v, --version          Show version
  -h, --help             Show help message
```

### Speaker Notes

Add HTML comment notes to any slide, then press `N` during your presentation to view them:

```markdown
## Key Concepts

Content to present...

<!-- notes: Make sure to explain the architectural design thinking here -->
```

### Presentation Info

Use the `-i` flag to preview the structure of your presentation, including total slide count, slide titles, and content types:

```bash
python slidepilot.py presentation.md -i
```

### HTML Export

Export your presentation as a standalone HTML file for viewing in a browser or sharing with others:

```bash
python slidepilot.py presentation.md -e slides.html
```

The exported HTML file is self-contained and requires no additional dependencies to display correctly in a browser.

### Terminal Auto-Sizing

SlidePilot automatically detects your current terminal window dimensions and adjusts the content layout accordingly. If you resize your terminal window during a presentation, the rendering updates in real time.

---

## 💡 Design Philosophy & Roadmap

### Design Philosophy

SlidePilot's core design philosophy can be summarized in three principles:

1. **Purity** — Zero third-party dependencies, using only the Python standard library to ensure it runs in any Python 3.8+ environment
2. **Lightweight** — Minimal code footprint, single-file startup, no unnecessary complexity
3. **Practicality** — Covers the essential needs of presentation scenarios without over-engineering, keeping the tool simple and efficient

### Architecture

SlidePilot follows a modular, layered architecture:

```
slidepilot.py          # CLI entry point & argument parsing
src/
├── parser.py          # Markdown parser → structured Slide objects
├── themes.py          # Theme engine → color scheme management
├── renderer.py        # Renderer → terminal ANSI output
├── engine.py          # Presentation engine → navigation & interaction
└── exporter.py        # Exporter → HTML file generation
```

### Roadmap

| Phase | Content | Status |
|-------|---------|--------|
| v1.0 | Core features: Markdown parsing, themes, syntax highlighting, HTML export | ✅ Done |
| v1.1 | Custom theme support (JSON config files) | 🔜 Planned |
| v1.2 | PDF export | 🔜 Planned |
| v1.3 | Slide transition animations | 🔜 Planned |
| v2.0 | Plugin system & extension ecosystem | 💭 Long-term vision |

---

## 📦 Packaging & Deployment

### Building with setuptools

The project is configured with `pyproject.toml` and can be built using standard tools:

```bash
# Install build tools
pip install build

# Build sdist and wheel
python -m build

# Generated packages are in the dist/ directory
ls dist/
# slidepilot-1.0.0.tar.gz
# slidepilot-1.0.0-py3-none-any.whl
```

### Local Installation

```bash
# Install from source (editable/development mode)
pip install -e .

# Or install directly
pip install .
```

### Publishing to PyPI

After building, you can upload the packages to PyPI:

```bash
# Upload to PyPI (requires twine)
pip install twine
twine upload dist/*
```

### Single-File Distribution

One of SlidePilot's key advantages is single-file execution. You can simply package `slidepilot.py` and the `src/` directory for distribution — recipients can use it immediately without installing any dependencies:

```bash
# Package as a compressed archive
tar -czf slidepilot-v1.0.0.tar.gz slidepilot.py src/

# Recipients extract and run directly
python slidepilot.py presentation.md
```

---

## 🤝 Contributing Guide

We welcome and appreciate every contributor! Here is how you can get involved:

### How to Contribute

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m 'feat: add some feature'`
4. Push to the remote branch: `git push origin feature/your-feature-name`
5. Submit a **Pull Request**

### Contribution Guidelines

- **Code Style** — Follow PEP 8 conventions
- **Commit Messages** — Use the [Conventional Commits](https://www.conventionalcommits.org/) format
- **Test Coverage** — Please include test cases for new features
- **Documentation** — If your changes affect functionality, update the README accordingly

### Reporting Issues

If you find a bug or have a feature request, please file it on [GitHub Issues](https://github.com/gitstq/SlidePilot/issues) with reproduction steps and environment details when possible.

---

## 📄 License

This project is licensed under the **[MIT License](https://opensource.org/licenses/MIT)**.

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

You are free to use, copy, modify, merge, publish, and distribute this software, provided that the original copyright and license notices are retained.

---

<p align="center">
  <b>SlidePilot</b> — Presentations, the purest way<br>
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
