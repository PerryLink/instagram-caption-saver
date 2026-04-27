# Instagram Caption Saver Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a CLI tool that extracts Instagram post captions using instaloader, supporting both command-line arguments and interactive modes.

**Architecture:** Click-based CLI with core extraction logic in separate module, rich for terminal output, questionary for interactive mode. TDD approach with pytest.

**Tech Stack:** Python 3.8+, instaloader, click, rich, questionary, pytest

---

## Milestone 1: 基础框架搭建

### Task 1: 项目结构初始化

**Files:**
- Create: `pyproject.toml`
- Create: `.gitignore`
- Create: `src/instagram_caption_saver/__init__.py`
- Create: `src/instagram_caption_saver/__main__.py`

**Step 1: 创建 pyproject.toml**

```toml
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "instagram-caption-saver"
version = "0.1.0"
description = "Extract Instagram post captions from the command line"
readme = "README.md"
requires-python = ">=3.8"
license = {text = "MIT"}
authors = [
    {name = "PerryLink", email = "novelnexusai@outlook.com"}
]
dependencies = [
    "instaloader>=4.10",
    "click>=8.1",
    "rich>=13.0",
    "questionary>=2.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0",
    "pytest-cov>=4.0",
    "black>=23.0",
    "ruff>=0.1.0",
]

[project.scripts]
instagram-caption-saver = "instagram_caption_saver.cli:main"

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]

[tool.black]
line-length = 88
target-version = ["py38"]

[tool.ruff]
line-length = 88
target-version = "py38"
```

**Step 2: 创建 .gitignore**

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Testing
.pytest_cache/
.coverage
htmlcov/

# OS
.DS_Store
Thumbs.db
```

**Step 3: 创建 src/instagram_caption_saver/__init__.py**

```python
"""Instagram Caption Saver - Extract Instagram post captions from CLI."""

__version__ = "0.1.0"
```

**Step 4: 创建 src/instagram_caption_saver/__main__.py**

```python
"""Entry point for python -m instagram_caption_saver."""

from instagram_caption_saver.cli import main

if __name__ == "__main__":
    main()
```

**Step 5: 验证项目结构**

Run: `ls -R src/`

Expected: 显示创建的文件结构

**Step 6: Commit**

```bash
git init
git add pyproject.toml .gitignore src/
git commit -m "chore: initialize project structure"
```

---

### Task 2: 实现 utils.py 的 URL 验证功能

**Files:**
- Create: `src/instagram_caption_saver/utils.py`
- Create: `tests/test_utils.py`

**Step 1: 编写 URL 验证的失败测试**

```python
# tests/test_utils.py
import pytest
from instagram_caption_saver.utils import validate_instagram_url


def test_validate_instagram_url_with_valid_post_url():
    """测试有效的 Instagram 帖子 URL"""
    url = "https://www.instagram.com/p/ABC123/"
    assert validate_instagram_url(url) is True


def test_validate_instagram_url_with_valid_post_url_no_trailing_slash():
    """测试没有尾部斜杠的有效 URL"""
    url = "https://www.instagram.com/p/ABC123"
    assert validate_instagram_url(url) is True


def test_validate_instagram_url_with_invalid_domain():
    """测试无效域名"""
    url = "https://www.facebook.com/p/ABC123/"
    assert validate_instagram_url(url) is False


def test_validate_instagram_url_with_invalid_path():
    """测试无效路径"""
    url = "https://www.instagram.com/user/ABC123/"
    assert validate_instagram_url(url) is False


def test_validate_instagram_url_with_empty_string():
    """测试空字符串"""
    assert validate_instagram_url("") is False
```

**Step 2: 运行测试确认失败**

Run: `pytest tests/test_utils.py -v`

Expected: FAIL - ModuleNotFoundError: No module named 'instagram_caption_saver.utils'

**Step 3: 实现最小化的 URL 验证功能**

```python
# src/instagram_caption_saver/utils.py
"""Utility functions for Instagram Caption Saver."""

import re
from typing import Optional


def validate_instagram_url(url: str) -> bool:
    """
    验证 Instagram 帖子 URL 格式

    Args:
        url: Instagram URL 字符串

    Returns:
        bool: URL 是否有效
    """
    if not url:
        return False

    # Instagram post URL pattern: https://www.instagram.com/p/{post_id}/
    pattern = r'^https?://(www\.)?instagram\.com/p/[\w-]+/?$'
    return bool(re.match(pattern, url))
```

**Step 4: 运行测试确认通过**

Run: `pytest tests/test_utils.py -v`

Expected: PASS - 所有测试通过

**Step 5: Commit**

```bash
git add src/instagram_caption_saver/utils.py tests/test_utils.py
git commit -m "feat: add Instagram URL validation"
```

---

### Task 3: 实现基础 CLI 框架

**Files:**
- Create: `src/instagram_caption_saver/cli.py`
- Create: `tests/test_cli.py`

**Step 1: 编写 CLI 基础测试**

```python
# tests/test_cli.py
from click.testing import CliRunner
from instagram_caption_saver.cli import main


def test_cli_with_no_arguments():
    """测试不带参数运行 CLI"""
    runner = CliRunner()
    result = runner.invoke(main, [])
    assert result.exit_code == 0


def test_cli_with_help_flag():
    """测试 --help 参数"""
    runner = CliRunner()
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0
    assert "Instagram" in result.output
```

**Step 2: 运行测试确认失败**

Run: `pytest tests/test_cli.py -v`

Expected: FAIL - ModuleNotFoundError

**Step 3: 实现基础 CLI 框架**

```python
# src/instagram_caption_saver/cli.py
"""Command-line interface for Instagram Caption Saver."""

import click
from rich.console import Console

console = Console()


@click.command()
@click.argument("url", required=False)
@click.option("--output", "-o", help="保存文案到文件")
@click.option("--interactive", "-i", is_flag=True, help="进入交互模式")
def main(url, output, interactive):
    """
    Instagram Caption Saver - 提取 Instagram 帖子文案

    示例:
        instagram-caption-saver https://www.instagram.com/p/ABC123/
        instagram-caption-saver -i
    """
    if url:
        console.print(f"[yellow]URL received: {url}[/yellow]")
        console.print("[red]功能尚未实现[/red]")
    elif interactive:
        console.print("[yellow]进入交互模式...[/yellow]")
        console.print("[red]功能尚未实现[/red]")
    else:
        console.print("[yellow]进入交互模式...[/yellow]")
        console.print("[red]功能尚未实现[/red]")


if __name__ == "__main__":
    main()
```

**Step 4: 运行测试确认通过**

Run: `pytest tests/test_cli.py -v`

Expected: PASS

**Step 5: 手动测试 CLI**

Run: `python -m instagram_caption_saver --help`

Expected: 显示帮助信息

**Step 6: Commit**

```bash
git add src/instagram_caption_saver/cli.py tests/test_cli.py
git commit -m "feat: add basic CLI framework with click"
```

---

## Milestone 2: 核心功能实现

### Task 4: 实现自定义异常类

**Files:**
- Create: `src/instagram_caption_saver/exceptions.py`
- Create: `tests/test_exceptions.py`

**Step 1: 编写异常类测试**

```python
# tests/test_exceptions.py
import pytest
from instagram_caption_saver.exceptions import (
    InstagramCaptionSaverError,
    InvalidURLError,
    PostNotFoundError,
    NetworkError,
)


def test_invalid_url_error():
    """测试 InvalidURLError 异常"""
    with pytest.raises(InvalidURLError) as exc_info:
        raise InvalidURLError("Invalid URL format")
    assert "Invalid URL format" in str(exc_info.value)


def test_post_not_found_error():
    """测试 PostNotFoundError 异常"""
    with pytest.raises(PostNotFoundError) as exc_info:
        raise PostNotFoundError("Post not found")
    assert "Post not found" in str(exc_info.value)


def test_network_error():
    """测试 NetworkError 异常"""
    with pytest.raises(NetworkError) as exc_info:
        raise NetworkError("Network connection failed")
    assert "Network connection failed" in str(exc_info.value)


def test_exception_inheritance():
    """测试异常继承关系"""
    assert issubclass(InvalidURLError, InstagramCaptionSaverError)
    assert issubclass(PostNotFoundError, InstagramCaptionSaverError)
    assert issubclass(NetworkError, InstagramCaptionSaverError)
```

**Step 2: 运行测试确认失败**

Run: `pytest tests/test_exceptions.py -v`

Expected: FAIL - ModuleNotFoundError

---

## Milestone 4: 用户体验优化

### Task 9: 美化终端输出

**Files:**
- Modify: `src/instagram_caption_saver/utils.py`
- Modify: `src/instagram_caption_saver/cli.py`

**Step 1: 使用 rich Panel 美化输出**

修改 `format_caption_output` 函数使用 rich 组件：

```python
# 在 src/instagram_caption_saver/utils.py 中修改
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

def format_caption_for_rich(data: dict) -> Panel:
    """使用 rich Panel 格式化输出"""
    table = Table(show_header=False, box=None, padding=(0, 1))
    table.add_column(style="cyan bold")
    table.add_column()
    
    table.add_row("👤 Author", f"@{data['username']}")
    table.add_row("🆔 Post ID", data['post_id'])
    table.add_row("📅 Date", str(data['timestamp']))
    
    panel = Panel(
        f"{table}\n\n📝 Caption:\n{data['caption']}",
        title="📸 Instagram Post",
        border_style="cyan",
    )
    return panel
```

**Step 2: 更新 CLI 使用新的格式化函数**

**Step 3: 手动测试**

Run: `python -m instagram_caption_saver [URL]`

Expected: 显示美化的输出

**Step 4: Commit**

```bash
git add src/instagram_caption_saver/utils.py src/instagram_caption_saver/cli.py
git commit -m "feat: enhance terminal output with rich panels"
```

---

### Task 10: 完善 README 文档

**Files:**
- Create: `README.md`

**Step 1: 编写 README**

```markdown
# Instagram Caption Saver 📸

> 从命令行提取 Instagram 帖子文案的轻量级工具

## 特性

- ✨ 简单易用的 CLI 界面
- 🎨 美观的终端输出
- 💾 支持保存到文件
- 🔄 支持交互式模式
- 🚀 基于 instaloader，稳定可靠

## 安装

```bash
pip install instagram-caption-saver
```

## 使用方法

### 命令行模式（推荐）

```bash
# 提取并显示文案
instagram-caption-saver https://www.instagram.com/p/ABC123/

# 保存到文件
instagram-caption-saver https://www.instagram.com/p/ABC123/ -o caption.txt
```

### 交互式模式

```bash
# 进入交互模式
instagram-caption-saver

# 或显式指定
instagram-caption-saver -i
```

## 示例

[这里添加 GIF 演示]

## 开发

```bash
# 克隆仓库
git clone https://github.com/PerryLink/instagram-caption-saver.git
cd instagram-caption-saver

# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest

# 代码格式化
black src/ tests/
ruff check src/ tests/
```

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
```

**Step 2: Commit**

```bash
git add README.md
git commit -m "docs: add comprehensive README"
```

---

## Milestone 5: 发布准备

### Task 11: 配置 GitHub Actions

**Files:**
- Create: `.github/workflows/test.yml`
- Create: `.github/workflows/publish.yml`

**Step 1: 创建测试工作流**

```yaml
# .github/workflows/test.yml
name: Tests

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.8", "3.9", "3.10", "3.11"]

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -e ".[dev]"
    
    - name: Run tests
      run: |
        pytest --cov=instagram_caption_saver --cov-report=xml
    
    - name: Upload coverage
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml
```

**Step 2: 创建发布工作流**

```yaml
# .github/workflows/publish.yml
name: Publish to PyPI

on:
  release:
    types: [published]

jobs:
  deploy:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: "3.10"
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install build twine
    
    - name: Build package
      run: python -m build
    
    - name: Publish to PyPI
      env:
        TWINE_USERNAME: __token__
        TWINE_PASSWORD: ${{ secrets.PYPI_API_TOKEN }}
      run: twine upload dist/*
```

**Step 3: Commit**

```bash
git add .github/
git commit -m "ci: add GitHub Actions workflows"
```

---

### Task 12: 添加 LICENSE

**Files:**
- Create: `LICENSE`

**Step 1: 创建 MIT LICENSE**

```
MIT License

Copyright (c) 2026 [PerryLink]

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
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

**Step 2: Commit**

```bash
git add LICENSE
git commit -m "docs: add MIT license"
```

---

### Task 13: 最终测试和发布

**Step 1: 运行完整测试套件**

Run: `pytest --cov=instagram_caption_saver --cov-report=html`

Expected: 测试覆盖率 >80%

**Step 2: 本地构建测试**

Run: `python -m build`

Expected: 在 dist/ 目录生成 .whl 和 .tar.gz 文件

**Step 3: 本地安装测试**

Run: `pip install dist/instagram_caption_saver-0.1.0-py3-none-any.whl`

Expected: 成功安装

**Step 4: 功能测试**

Run: `instagram-caption-saver --help`

Expected: 显示帮助信息

**Step 5: 创建 Git tag**

```bash
git tag -a v0.1.0 -m "Release version 0.1.0"
git push origin v0.1.0
```

**Step 6: 在 GitHub 创建 Release**

1. 访问 GitHub 仓库
2. 点击 "Releases" -> "Create a new release"
3. 选择 tag v0.1.0
4. 填写 Release notes
5. 发布

Expected: GitHub Actions 自动触发，发布到 PyPI

---

## 完成检查清单

- [ ] 所有测试通过
- [ ] 测试覆盖率 >80%
- [ ] README 完整且包含示例
- [ ] LICENSE 文件已添加
- [ ] GitHub Actions 配置正确
- [ ] 代码格式化（black + ruff）
- [ ] 本地构建成功
- [ ] 功能手动测试通过
- [ ] 发布到 PyPI 成功

---

## 注意事项

1. **TDD 原则**: 每个功能都先写测试，再写实现
2. **频繁提交**: 每完成一个小任务就提交
3. **DRY**: 避免重复代码
4. **YAGNI**: 只实现必要的功能
5. **错误处理**: 所有异常都要有友好的错误提示
6. **文档**: 代码注释和文档要清晰

---

**计划结束**
