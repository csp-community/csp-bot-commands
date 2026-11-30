"""Build command replies rendered for the backend they are sent to."""

from collections.abc import Iterable
from typing import Any, cast

from chatom.format import FormattedMessage, LineBreak, Table, Text, TextNode
from chatom.format.text import Raw
from csp_bot import BotCommand, Message, User, mention_user
from csp_bot.utils import Backend

__all__ = ("joined", "reply")

Part = str | User | TextNode | Table


def joined(parts: Iterable[Part], separator: str = " ") -> list[Part]:
    """Return ``parts`` with ``separator`` between each pair, for passing to :func:`reply`."""
    result: list[Part] = []
    for part in parts:
        if result:
            result.append(separator)
        result.append(part)
    return result


def _nodes(part: Part, backend: str) -> list[TextNode | Table]:
    if isinstance(part, User):
        return [Raw(content=mention_user(part, cast(Backend, backend)))]
    if isinstance(part, str):
        nodes: list[TextNode | Table] = []
        for index, line in enumerate(part.split("\n")):
            if index:
                nodes.append(LineBreak())
            if line:
                nodes.append(Text(content=line))
        return nodes
    return [part]


def reply(command: BotCommand, *parts: Part, **message_fields: Any) -> Message:
    """Return a reply to ``command`` built from ``parts`` and rendered for its backend.

    Strings become text escaped for the backend's format, with line breaks
    kept. Users become mentions. chatom nodes such as ``Bold``, ``Code``, or
    ``Table`` render as themselves.
    """
    message = FormattedMessage()
    for part in parts:
        message.content.extend(_nodes(part, command.backend))
    return Message(
        content=message.render_for(command.backend),
        channel=command.channel,
        backend=command.backend,
        **message_fields,
    )
