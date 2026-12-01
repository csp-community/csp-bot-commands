import logging
from random import choice, randint

from csp_bot import BaseCommand, BaseCommandModel, BotCommand, Message, ReplyToOtherCommand

from .common import COLORS, MONEY, RANDOM_SINGULAR_NOUNS, a_or_an
from .reply import joined, reply

__all__ = (
    "ThanksCommand",
    "ThanksCommandModel",
)

log = logging.getLogger(__name__)


class ThanksCommand(ReplyToOtherCommand):
    category = "Fun"

    def command(self) -> str:
        return "thanks"

    def name(self) -> str:
        return "Thanks"

    def help(self) -> str:
        return "Thank someone. Syntax: /thanks <user> [/channel <channel>]"

    def execute(self, command: BotCommand) -> Message | None:
        log.info(f"Thanks command: {command}")
        targets = joined(command.targets)
        if not targets:
            return

        if "cash" in command.args:
            amount = randint(1, 11) * choice((10, 100))
            payment_type = choice(MONEY)
            message = f" with ${amount} in {payment_type}"
        else:
            color = choice(COLORS)
            gift = choice(RANDOM_SINGULAR_NOUNS)
            message = f" with {a_or_an(color)} {color} {gift}"
        return reply(command, command.source, " thanks ", *targets, message)


class ThanksCommandModel(BaseCommandModel):
    command: type[BaseCommand] = ThanksCommand
