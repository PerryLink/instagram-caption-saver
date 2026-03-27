"""测试 CLI 模块的功能。"""

from datetime import datetime

import pytest
from click.testing import CliRunner

from instagram_caption_saver.cli import main


class TestCLIBasics:
    """测试 CLI 基础功能。"""

    def test_cli_with_help_flag(self):
        """测试 --help 参数。"""
        runner = CliRunner()
        result = runner.invoke(main, ["--help"])

        assert result.exit_code == 0
        assert "Instagram Caption Saver" in result.output
        assert "使用示例" in result.output
        assert "--output" in result.output
        assert "--interactive" in result.output

    def test_cli_with_version_flag(self):
        """测试 --version 参数。"""
        runner = CliRunner()
        result = runner.invoke(main, ["--version"])

        assert result.exit_code == 0
        assert "0.1.0" in result.output

    def test_cli_with_no_arguments_enters_interactive_mode(self, mocker):
        """测试不带参数运行 CLI（应进入交互模式）。"""
        runner = CliRunner()
        interactive = mocker.patch("instagram_caption_saver.cli.run_interactive_mode")

        result = runner.invoke(main, [])

        assert result.exit_code == 0
        interactive.assert_called_once_with()

    def test_cli_with_interactive_flag(self, mocker):
        """测试 -i 参数进入交互模式。"""
        runner = CliRunner()
        interactive = mocker.patch("instagram_caption_saver.cli.run_interactive_mode")

        result = runner.invoke(main, ["-i"])

        assert result.exit_code == 0
        interactive.assert_called_once_with()


class TestCLICommandMode:
    """测试命令行参数模式。"""

    def test_cli_with_valid_url(self, mocker):
        """测试提供有效 URL。"""
        runner = CliRunner()
        url = "https://www.instagram.com/p/ABC123/"
        mocker.patch(
            "instagram_caption_saver.cli.extract_caption",
            return_value={
                "caption": "hello world",
                "username": "alice",
                "post_id": "ABC123",
                "timestamp": datetime(2024, 1, 2, 3, 4, 5),
            },
        )

        result = runner.invoke(main, [url])

        assert result.exit_code == 0
        assert "正在提取文案" in result.output
        assert "hello world" in result.output
        assert "alice" in result.output

    def test_cli_with_invalid_url(self):
        """测试提供无效 URL（应显示错误）。"""
        runner = CliRunner()
        url = "https://www.facebook.com/post/123"
        result = runner.invoke(main, [url])

        assert result.exit_code != 0
        assert "错误" in result.output or "无效" in result.output

    def test_cli_with_url_and_output_option(self, mocker):
        """测试同时提供 URL 和 --output 参数。"""
        runner = CliRunner()
        url = "https://www.instagram.com/p/ABC123/"
        mocker.patch(
            "instagram_caption_saver.cli.extract_caption",
            return_value={
                "caption": "hello world",
                "username": "alice",
                "post_id": "ABC123",
                "timestamp": datetime(2024, 1, 2, 3, 4, 5),
            },
        )
        save_to_file = mocker.patch("instagram_caption_saver.cli.save_to_file")

        result = runner.invoke(main, [url, "-o", "output.txt"])

        assert result.exit_code == 0
        assert "output.txt" in result.output
        save_to_file.assert_called_once()

    def test_cli_with_empty_url(self):
        """测试提供空字符串作为 URL。"""
        runner = CliRunner()
        result = runner.invoke(main, [""])

        assert result.exit_code != 0 or "交互模式" in result.output


class TestCLIErrorHandling:
    """测试 CLI 错误处理。"""

    def test_cli_with_malformed_url(self):
        """测试格式错误的 URL。"""
        runner = CliRunner()
        result = runner.invoke(main, ["not-a-url"])

        assert result.exit_code != 0
        assert "错误" in result.output or "无效" in result.output

    def test_cli_with_instagram_profile_url(self):
        """测试 Instagram 用户主页 URL（不是帖子）。"""
        runner = CliRunner()
        url = "https://www.instagram.com/username/"
        result = runner.invoke(main, [url])

        assert result.exit_code != 0
        assert "错误" in result.output or "无效" in result.output

    def test_cli_shows_friendly_message_for_post_not_found(self, mocker):
        """核心层异常应转换为友好提示。"""
        from instagram_caption_saver.exceptions import PostNotFoundError

        runner = CliRunner()
        mocker.patch(
            "instagram_caption_saver.cli.extract_caption",
            side_effect=PostNotFoundError("帖子不存在或无法访问"),
        )

        result = runner.invoke(main, ["https://www.instagram.com/p/ABC123/"])

        assert result.exit_code != 0
        assert "帖子不存在或无法访问" in result.output
