"""工具函数模块。

包含 URL 验证、文本格式化、文件保存等辅助功能。
"""

import re
from pathlib import Path
from typing import Optional


def validate_instagram_url(url: str) -> bool:
    """
    验证 Instagram 帖子 URL 格式。

    Args:
        url: Instagram URL 字符串

    Returns:
        bool: URL 是否有效

    Examples:
        >>> validate_instagram_url("https://www.instagram.com/p/ABC123/")
        True
        >>> validate_instagram_url("https://www.facebook.com/post/123")
        False
    """
    # 处理 None 或空字符串
    if not url or not isinstance(url, str):
        return False

    # Instagram post URL pattern: https://www.instagram.com/p/{post_id}/
    # 支持 http/https，支持 www. 可选，支持尾部斜杠可选
    pattern = r'^https?://(www\.)?instagram\.com/p/[\w-]+/?$'
    return bool(re.match(pattern, url))


def extract_post_id(url: str) -> Optional[str]:
    """
    从 Instagram URL 中提取帖子 ID。

    Args:
        url: Instagram 帖子 URL

    Returns:
        Optional[str]: 帖子 ID，如果 URL 无效则返回 None

    Examples:
        >>> extract_post_id("https://www.instagram.com/p/ABC123/")
        'ABC123'
    """
    if not validate_instagram_url(url):
        return None

    # 使用正则表达式提取 /p/ 后面的 ID
    match = re.search(r'/p/([\w-]+)', url)
    return match.group(1) if match else None


def format_caption_output(data: dict) -> str:
    """将提取结果格式化为可显示或保存的纯文本。"""
    return (
        "Instagram Post Caption\n"
        "======================\n"
        f"Author: @{data['username']}\n"
        f"Post ID: {data['post_id']}\n"
        f"Date: {data['timestamp']}\n\n"
        "Caption:\n"
        f"{data['caption']}"
    )


def save_to_file(content: str, filepath: str) -> None:
    """
    保存文案到文件。

    Args:
        content: 要保存的文本内容
        filepath: 目标文件路径

    Raises:
        IOError: 文件写入失败时抛出
    """
    try:
        path = Path(filepath)
        # 确保父目录存在
        path.parent.mkdir(parents=True, exist_ok=True)
        # 写入文件
        path.write_text(content, encoding='utf-8')
    except Exception as e:
        raise IOError(f"无法写入文件 {filepath}: {str(e)}")
