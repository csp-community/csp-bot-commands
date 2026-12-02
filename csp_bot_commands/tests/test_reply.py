import pytest
from chatom.format import Bold, Code, Text
from csp_bot import BotCommand, User

from csp_bot_commands.choose import ChooseArgs, ChooseCommand
from csp_bot_commands.reply import joined, reply


def _command(backend: str, *args: str) -> BotCommand:
    return BotCommand.model_validate(
        {"backend": backend, "channel_id": "room", "channel_name": "room", "source": User(id="123", name="Ann"), "targets": (), "args": args}
    )


@pytest.mark.parametrize(
    "backend, expected",
    [
        ("slack", "a &lt;b&gt; &amp; c"),
        ("discord", "a <b> & c"),
        ("symphony", "a &lt;b&gt; &amp; c"),
        ("telegram", "a &lt;b&gt; &amp; c"),
        ("matrix", "a &lt;b&gt; &amp; c"),
    ],
)
def test_text_is_escaped_for_the_backend(backend, expected):
    assert reply(_command(backend), "a <b> & c").content == expected


@pytest.mark.parametrize("backend, expected", [("slack", "one\ntwo"), ("symphony", "one<br/>two"), ("matrix", "one<br/>two")])
def test_line_breaks_are_kept(backend, expected):
    assert reply(_command(backend), "one\ntwo").content == expected


@pytest.mark.parametrize("backend, expected", [("slack", "<@1> and <@2>"), ("symphony", '<mention uid="1"/> and <mention uid="2"/>')])
def test_users_become_mentions(backend, expected):
    users = [User(id="1", name="Ann"), User(id="2", name="Bo")]
    assert reply(_command(backend), *joined(users, " and ")).content == expected


def test_nodes_render_as_themselves():
    message = reply(_command("discord"), Bold(child=Text(content="Status")), " see ", Code(content="x"))
    assert message.content == "**Status** see `x`"


def test_reply_targets_the_command_channel_and_backend():
    message = reply(_command("slack"), "hi")
    assert (message.channel_id, message.backend) == ("room", "slack")


def test_choose_escapes_user_options_on_symphony():
    command = _command("symphony", "a<b", "a<b")
    command.params = ChooseArgs(options=list(command.args))
    message = ChooseCommand().execute(command)
    assert message.content == "a&lt;b"
