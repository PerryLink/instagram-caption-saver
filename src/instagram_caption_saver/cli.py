"""命令行界面模块。

使用 Click 框架构建 CLI，支持命令行参数和交互式两种模式。
"""

import click
from rich.console import Console

from instagram_caption_saver.core import extract_caption
from instagram_caption_saver.exceptions import InstagramCaptionSaverError
from instagram_caption_saver.interactive import run_interactive_mode
from instagram_caption_saver.utils import (
    format_caption_output,
    save_to_file,
    validate_instagram_url,
)

# 创建 rich console 实例用于美化输出
# 在 Windows 上强制使用 UTF-8 编码
console = Console(force_terminal=True, legacy_windows=False)


@click.command()
@click.argument("url", required=False)
@click.option("--output", "-o", help="保存文案到指定文件")
@click.option("--interactive", "-i", is_flag=True, help="进入交互模式")
@click.version_option(version="0.1.0", prog_name="instagram-caption-saver")
def main(url, output, interactive):
    """
    Instagram Caption Saver - 提取 Instagram 帖子文案的 CLI 工具。

    \b
    使用示例：
        # 提取并显示文案
        instagram-caption-saver https://www.instagram.com/p/ABC123/

        # 保存到文件
        instagram-caption-saver https://www.instagram.com/p/ABC123/ -o caption.txt

        # 进入交互模式
        instagram-caption-saver
        instagram-caption-saver -i

    \b
    注意：
        - 仅支持公开的 Instagram 帖子
        - 需要稳定的网络连接
    """
    # 如果提供了 URL 参数，使用命令行模式
    if url:
        _handle_command_mode(url, output)
    # 如果指定了交互模式或没有提供任何参数，进入交互模式
    elif interactive or not url:
        _handle_interactive_mode()


def _handle_command_mode(url: str, output: str = None):
    """
    处理命令行参数模式。

    Args:
        url: Instagram 帖子 URL
        output: 输出文件路径（可选）
    """
    # 验证 URL 格式
    if not validate_instagram_url(url):
        console.print("[red]错误：无效的 Instagram URL[/red]")
        console.print("[yellow]提示：URL 格式应为 https://www.instagram.com/p/POST_ID/[/yellow]")
        raise click.Abort()

    console.print(f"[cyan]正在提取文案...[/cyan]")
    console.print(f"[yellow]URL: {url}[/yellow]")

    if output:
        console.print(f"[yellow]输出文件: {output}[/yellow]")

    try:
        data = extract_caption(url)
    except InstagramCaptionSaverError as exc:
        console.print(f"[red]错误：{exc}[/red]")
        raise click.Abort() from exc

    formatted_output = format_caption_output(data)
    console.print(formatted_output, markup=False)

    if output:
        save_to_file(formatted_output, output)
        console.print(f"[green]已保存到文件：{output}[/green]")


def _handle_interactive_mode():
    """进入交互式模式。"""
    run_interactive_mode()


if __name__ == "__main__":
    main()
