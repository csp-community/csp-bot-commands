import logging
from random import choice

from csp_bot import BaseCommand, BaseCommandModel, BotCommand, Message, ReplyToOtherCommand

from .common import (
    COLORS,
    FISH,
    SHAKEPEREAN_MODIFIERS_ONE,
    SHAKEPEREAN_MODIFIERS_TWO,
    SHAKESPEREAN_NOUNS,
    a_or_an,
)
from .reply import joined, reply

__all__ = (
    "TroutSlapCommand",
    "TroutSlapCommandModel",
)


log = logging.getLogger(__name__)


class TroutSlapCommand(ReplyToOtherCommand):
    aliases = ("trout",)

    category = "Fun"

    def command(self) -> str:
        return "slap"

    def name(self) -> str:
        return "Slap"

    def help(self) -> str:
        return "Slap someone with a wet fish. Syntax: /slap <user> [/channel <channel>]"

    def execute(self, command: BotCommand) -> Message | None:
        log.info(f"Trout command: {command}")
        targets = joined(command.targets)
        if not targets:
            return
        color = choice(COLORS)
        fish = choice(FISH) if "random" in command.args else "trout"
        modifier_one = choice(SHAKEPEREAN_MODIFIERS_ONE)
        modifier_two = choice(SHAKEPEREAN_MODIFIERS_TWO)
        noun = choice(SHAKESPEREAN_NOUNS)
        message = f' with {a_or_an(color)} {color} {fish} while yelling "Thou {modifier_one}, {modifier_two} {noun}!"'
        return reply(command, command.source, " slaps ", *targets, message)


class TroutSlapCommandModel(BaseCommandModel):
    command: type[BaseCommand] = TroutSlapCommand
