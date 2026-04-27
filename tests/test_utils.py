"""测试 utils.py 模块的功能。"""

import pytest
from pathlib import Path
import tempfile
import os

from instagram_caption_saver.utils import (
    extract_post_id,
    format_caption_output,
    save_to_file,
    validate_instagram_url,
)


class TestValidateInstagramUrl:
    """测试 Instagram URL 验证功能。"""

    def test_valid_post_url_with_trailing_slash(self):
        """测试有效的 Instagram 帖子 URL（带尾部斜杠）。"""
        url = "https://www.instagram.com/p/ABC123/"
        assert validate_instagram_url(url) is True

    def test_valid_post_url_without_trailing_slash(self):
        """测试有效的 Instagram 帖子 URL（不带尾部斜杠）。"""
        url = "https://www.instagram.com/p/ABC123"
        assert validate_instagram_url(url) is True

    def test_valid_post_url_without_www(self):
        """测试有效的 URL（不带 www）。"""
        url = "https://instagram.com/p/ABC123/"
        assert validate_instagram_url(url) is True

    def test_valid_post_url_with_http(self):
        """测试使用 http 协议的有效 URL。"""
        url = "http://www.instagram.com/p/ABC123/"
        assert validate_instagram_url(url) is True

    def test_invalid_domain(self):
        """测试无效域名。"""
        url = "https://www.facebook.com/p/ABC123/"
        assert validate_instagram_url(url) is False

    def test_invalid_path_user_profile(self):
        """测试用户主页 URL（不是帖子）。"""
        url = "https://www.instagram.com/username/"
        assert validate_instagram_url(url) is False

    def test_invalid_path_reel(self):
        """测试 Reel URL（不是普通帖子）。"""
        url = "https://www.instagram.com/reel/ABC123/"
        assert validate_instagram_url(url) is False

    def test_empty_string(self):
        """测试空字符串。"""
        assert validate_instagram_url("") is False

    def test_none_value(self):
        """测试 None 值（应该返回 False）。"""
        # 函数应该能够优雅地处理 None 值
        assert validate_instagram_url(None) is False


class TestExtractPostId:
    """测试从 URL 提取帖子 ID 的功能。"""

    def test_extract_from_valid_url(self):
        """测试从有效 URL 提取 ID。"""
        url = "https://www.instagram.com/p/ABC123/"
        assert extract_post_id(url) == "ABC123"

    def test_extract_from_url_without_trailing_slash(self):
        """测试从不带尾部斜杠的 URL 提取 ID。"""
        url = "https://www.instagram.com/p/XYZ789"
        assert extract_post_id(url) == "XYZ789"

    def test_extract_from_invalid_url(self):
        """测试从无效 URL 提取 ID（应返回 None）。"""
        url = "https://www.facebook.com/post/123"
        assert extract_post_id(url) is None

    def test_extract_with_hyphen_in_id(self):
        """测试包含连字符的 ID。"""
        url = "https://www.instagram.com/p/ABC-123_XYZ/"
        assert extract_post_id(url) == "ABC-123_XYZ"


class TestFormatCaptionOutput:
    """测试输出格式化功能。"""

    def test_format_output_contains_sections_and_labels(self):
        """格式化结果应包含清晰的字段标签。"""
        content = format_caption_output(
            {
                "caption": "这是一段 caption",
                "username": "alice",
                "post_id": "ABC123",
                "timestamp": "2024-01-02 03:04:05",
            }
        )

        assert "Instagram Post Caption" in content
        assert "Author: @alice" in content
        assert "Post ID: ABC123" in content
        assert "Caption:" in content
        assert "这是一段 caption" in content


class TestSaveToFile:
    """测试文件保存功能。"""

    def test_save_to_existing_directory(self):
        """测试保存到已存在的目录。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "test.txt")
            content = "测试内容\n第二行"

            save_to_file(content, filepath)

            # 验证文件已创建且内容正确
            assert Path(filepath).exists()
            assert Path(filepath).read_text(encoding='utf-8') == content

    def test_save_creates_parent_directory(self):
        """测试自动创建父目录。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "subdir", "test.txt")
            content = "测试内容"

            save_to_file(content, filepath)

            # 验证父目录和文件都已创建
            assert Path(filepath).exists()
            assert Path(filepath).read_text(encoding='utf-8') == content

    def test_save_overwrites_existing_file(self):
        """测试覆盖已存在的文件。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "test.txt")

            # 先写入旧内容
            Path(filepath).write_text("旧内容", encoding='utf-8')

            # 再写入新内容
            new_content = "新内容"
            save_to_file(new_content, filepath)

            # 验证内容已更新
            assert Path(filepath).read_text(encoding='utf-8') == new_content

    def test_save_with_unicode_content(self):
        """测试保存包含 Unicode 字符的内容。"""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "unicode.txt")
            content = "你好世界 🌍 Hello World 🎉"

            save_to_file(content, filepath)

            assert Path(filepath).read_text(encoding='utf-8') == content
