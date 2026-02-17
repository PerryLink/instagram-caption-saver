"""核心 caption 提取逻辑。"""

from __future__ import annotations

import instaloader

from instagram_caption_saver.exceptions import (
    InvalidURLError,
    NetworkError,
    PostNotFoundError,
)
from instagram_caption_saver.utils import extract_post_id, validate_instagram_url


def extract_caption(post_url: str) -> dict:
    """提取 Instagram 帖子的 caption 与基础元数据。"""
    if not validate_instagram_url(post_url):
        raise InvalidURLError("无效的 Instagram URL")

    post_id = extract_post_id(post_url)
    if not post_id:
        raise InvalidURLError("无效的 Instagram URL")

    try:
        loader = instaloader.Instaloader()
        post = instaloader.Post.from_shortcode(loader.context, post_id)
    except instaloader.QueryReturnedNotFoundException as exc:
        raise PostNotFoundError("帖子不存在或无法访问") from exc
    except (ConnectionError, instaloader.ConnectionException) as exc:
        raise NetworkError("网络连接失败") from exc
    except Exception as exc:
        raise PostNotFoundError("帖子不存在或无法访问") from exc

    return {
        "caption": post.caption or "",
        "username": post.owner_username,
        "post_id": post_id,
        "timestamp": post.date_utc,
    }
