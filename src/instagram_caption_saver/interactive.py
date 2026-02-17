"""交互式模式实现。"""

import questionary
from rich.console import Console

from instagram_caption_saver.core import extract_caption
from instagram_caption_saver.exceptions import InstagramCaptionSaverError
from instagram_caption_saver.utils import format_caption_output, save_to_file

console = Console(force_terminal=True, legacy_windows=False)


def run_interactive_mode() -> None:
    """运行交互式循环，直到用户退出。"""
    console.print("[cyan]进入交互模式[/cyan]")
    console.print("[yellow]提示：输入 Instagram 帖子 URL，或输入 'quit' 退出[/yellow]")

    while True:
        url = questionary.text("请输入 Instagram 帖子 URL：").ask()

        if url is None:
            break

        normalized_url = url.strip()
        if normalized_url.lower() in {"quit", "exit"}:
            break
        if not normalized_url:
            continue

        try:
            data = extract_caption(normalized_url)
        except InstagramCaptionSaverError as exc:
            console.print(f"[red]错误：{exc}[/red]")
            continue

        formatted_output = format_caption_output(data)
        console.print(formatted_output, markup=False)

        should_save = questionary.confirm("是否保存到文件？", default=False).ask()
        if should_save:
            output_path = questionary.text("请输入保存路径：").ask()
            if output_path:
                save_to_file(formatted_output, output_path)
                console.print(f"[green]已保存到文件：{output_path}[/green]")
