"""测试核心 caption 提取逻辑。"""

from datetime import datetime

import pytest

from instagram_caption_saver.core import extract_caption
from instagram_caption_saver.exceptions import (
    InvalidURLError,
    NetworkError,
    PostNotFoundError,
)


class DummyPost:
    """用于测试的帖子对象。"""

    def __init__(self, caption="caption text", owner_username="alice", date_utc=None):
        self.caption = caption
        self.owner_username = owner_username
        self.date_utc = date_utc or datetime(2024, 1, 2, 3, 4, 5)


def test_extract_caption_returns_structured_data(mocker):
    """成功提取时应返回结构化结果。"""
    loader = mocker.Mock()
    post = DummyPost()
    context = object()

    mocker.patch("instagram_caption_saver.core.instaloader.Instaloader", return_value=loader)
    mocker.patch(
        "instagram_caption_saver.core.instaloader.Post.from_shortcode",
        return_value=post,
    )
    loader.context = context

    result = extract_caption("https://www.instagram.com/p/ABC123/")

    assert result == {
        "caption": "caption text",
        "username": "alice",
        "post_id": "ABC123",
        "timestamp": datetime(2024, 1, 2, 3, 4, 5),
    }


def test_extract_caption_rejects_invalid_url():
    """无效 URL 应抛出 InvalidURLError。"""
    with pytest.raises(InvalidURLError, match="无效的 Instagram URL"):
        extract_caption("https://www.facebook.com/post/123")


def test_extract_caption_raises_post_not_found_for_shortcode_failure(mocker):
    """帖子不存在时应抛出 PostNotFoundError。"""
    loader = mocker.Mock()
    loader.context = object()

    mocker.patch("instagram_caption_saver.core.instaloader.Instaloader", return_value=loader)
    mocker.patch(
        "instagram_caption_saver.core.instaloader.Post.from_shortcode",
        side_effect=RuntimeError("Post not found"),
    )

    with pytest.raises(PostNotFoundError, match="帖子不存在或无法访问"):
        extract_caption("https://www.instagram.com/p/ABC123/")


def test_extract_caption_raises_network_error_for_connection_issue(mocker):
    """网络失败时应抛出 NetworkError。"""
    mocker.patch(
        "instagram_caption_saver.core.instaloader.Instaloader",
        side_effect=ConnectionError("network down"),
    )

    with pytest.raises(NetworkError, match="网络连接失败"):
        extract_caption("https://www.instagram.com/p/ABC123/")
