# Instagram Caption Saver

一个轻量级的 Python CLI 工具，用来提取 Instagram 公开帖子的 caption 文案，并支持在终端显示或保存到文件。

## 功能

- 提取 Instagram 帖子 caption
- 支持命令行参数模式
- 支持交互式模式
- 支持保存输出到文件
- 提供友好的错误提示

## 安装

```bash
pip install -e .
```

如果你需要开发依赖：

```bash
pip install -e ".[dev]"
```

## 使用方法

### 命令行模式

```bash
instagram-caption-saver https://www.instagram.com/p/ABC123/
```

保存到文件：

```bash
instagram-caption-saver https://www.instagram.com/p/ABC123/ -o caption.txt
```

### 交互式模式

直接运行：

```bash
instagram-caption-saver
```

或显式指定交互模式：

```bash
instagram-caption-saver -i
```

在交互模式下，你可以连续输入多个帖子 URL；输入 `quit` 或 `exit` 可以退出。

## 输出示例

```text
Instagram Post Caption
======================
Author: @alice
Post ID: ABC123
Date: 2024-01-02 03:04:05

Caption:
hello world
```

## 开发

运行测试：

```bash
pytest
```

运行详细测试输出：

```bash
pytest -v
```

## 限制说明

- 当前仅支持公开的 Instagram 帖子
- 依赖 `instaloader` 获取帖子信息
- 如果网络异常、帖子不可访问或不存在，会显示友好错误提示
- 不包含图片、视频下载功能
