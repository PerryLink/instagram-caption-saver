"""测试自定义异常类。"""

import pytest

from instagram_caption_saver.exceptions import (
    InstagramCaptionSaverError,
    InvalidURLError,
    NetworkError,
    PostNotFoundError,
)


def test_invalid_url_error_preserves_message():
    """InvalidURLError 应保留错误消息。"""
    with pytest.raises(InvalidURLError, match="Invalid URL format"):
        raise InvalidURLError("Invalid URL format")


def test_post_not_found_error_preserves_message():
    """PostNotFoundError 应保留错误消息。"""
    with pytest.raises(PostNotFoundError, match="Post not found"):
        raise PostNotFoundError("Post not found")


def test_network_error_preserves_message():
    """NetworkError 应保留错误消息。"""
    with pytest.raises(NetworkError, match="Network connection failed"):
        raise NetworkError("Network connection failed")


def test_custom_errors_inherit_from_base_error():
    """所有自定义异常都应继承基础异常。"""
    assert issubclass(InvalidURLError, InstagramCaptionSaverError)
    assert issubclass(PostNotFoundError, InstagramCaptionSaverError)
    assert issubclass(NetworkError, InstagramCaptionSaverError)
