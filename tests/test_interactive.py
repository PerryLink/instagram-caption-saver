"""测试交互模式。"""

from datetime import datetime

from instagram_caption_saver.interactive import run_interactive_mode


class AnswerStub:
    """模拟 questionary 提示对象的 ask() 返回值。"""

    def __init__(self, answer):
        self._answer = answer

    def ask(self):
        return self._answer


class ConfirmStub:
    """模拟 questionary.confirm(...).ask() 返回值。"""

    def __init__(self, answers):
        self._answers = iter(answers)

    def ask(self):
        return next(self._answers)


def test_run_interactive_mode_extracts_one_caption_and_exits(mocker):
    """交互模式应能提取一次并退出。"""
    mocker.patch(
        "instagram_caption_saver.interactive.questionary.text",
        side_effect=[
            AnswerStub("https://www.instagram.com/p/ABC123/"),
            AnswerStub("quit"),
        ],
    )
    extract_caption = mocker.patch(
        "instagram_caption_saver.interactive.extract_caption",
        return_value={
            "caption": "hello world",
            "username": "alice",
            "post_id": "ABC123",
            "timestamp": datetime(2024, 1, 2, 3, 4, 5),
        },
    )
    mocker.patch(
        "instagram_caption_saver.interactive.questionary.confirm",
        return_value=ConfirmStub([False]),
    )
    console_print = mocker.patch("instagram_caption_saver.interactive.console.print")

    run_interactive_mode()

    extract_caption.assert_called_once_with("https://www.instagram.com/p/ABC123/")
    printed = "\n".join(str(call.args[0]) for call in console_print.call_args_list if call.args)
    assert "hello world" in printed


def test_run_interactive_mode_saves_output_when_user_confirms(mocker):
    """用户确认时应保存输出。"""
    mocker.patch(
        "instagram_caption_saver.interactive.questionary.text",
        side_effect=[
            AnswerStub("https://www.instagram.com/p/ABC123/"),
            AnswerStub("caption.txt"),
            AnswerStub("quit"),
        ],
    )
    mocker.patch(
        "instagram_caption_saver.interactive.questionary.confirm",
        return_value=ConfirmStub([True]),
    )
    mocker.patch(
        "instagram_caption_saver.interactive.extract_caption",
        return_value={
            "caption": "hello world",
            "username": "alice",
            "post_id": "ABC123",
            "timestamp": datetime(2024, 1, 2, 3, 4, 5),
        },
    )
    save_to_file = mocker.patch("instagram_caption_saver.interactive.save_to_file")
    mocker.patch("instagram_caption_saver.interactive.console.print")

    run_interactive_mode()

    save_to_file.assert_called_once()
