from random import choice
from typing import Annotated, cast

from csp_bot import BaseCommand, BaseCommandModel, BotCommand, Message, ReplyCommand
from pydantic import AfterValidator, BaseModel, Field

from .reply import reply

__all__ = ("ChooseArgs", "ChooseCommand", "ChooseCommandModel")


def _options(options: list[str]) -> list[str]:
    options = [option.strip() for option in options if option.strip()]
    if len(options) < 2:
        raise ValueError("Give at least two options.")
    return options


class ChooseArgs(BaseModel):
    options: Annotated[list[str], AfterValidator(_options)] = Field(description="The options to pick from")


class ChooseCommand(ReplyCommand):
    aliases = ("pick",)
    category = "Utility"
    args_model = ChooseArgs
    examples = ('/choose pizza "fish and chips" sushi',)

    def command(self) -> str:
        return "choose"

    def name(self) -> str:
        return "Choose"

    def help(self) -> str:
        return "Pick one option at random. Use double quotes for options containing spaces."

    def usage(self) -> str:
        return "/choose <option> <option> [<option> ...]"

    def execute(self, command: BotCommand) -> Message:
        return reply(command, choice(cast(ChooseArgs, command.params).options))


class ChooseCommandModel(BaseCommandModel):
    command: type[BaseCommand] = ChooseCommand
