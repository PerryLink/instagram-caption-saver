"""自定义异常定义。"""


class InstagramCaptionSaverError(Exception):
    """项目基础异常。"""


class InvalidURLError(InstagramCaptionSaverError):
    """Instagram URL 无效。"""


class PostNotFoundError(InstagramCaptionSaverError):
    """Instagram 帖子不存在或无法访问。"""


class NetworkError(InstagramCaptionSaverError):
    """网络请求失败。"""
