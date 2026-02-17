"""Instagram Caption Saver - 从命令行提取 Instagram 帖子文案的轻量级工具。

这个包提供了一个简单的 CLI 工具，用于提取 Instagram 帖子的文案文本。
支持命令行参数模式和交互式模式。
"""

__version__ = "0.1.0"
__author__ = "PerryLink"
__email__ = "novelnexusai@outlook.com"

# 导出主要的公共接口
from instagram_caption_saver.cli import main

__all__ = ["main", "__version__"]
