from math import isfinite
from typing import Annotated, cast

from csp_bot import BaseCommand, BaseCommandModel, BotCommand, Message, ReplyCommand
from pydantic import AfterValidator, BaseModel, Field

from .reply import reply

__all__ = ("ConvertArgs", "ConvertCommand", "ConvertCommandModel")

_UNITS = {
    "mm": ("length", 0.001, 0),
    "cm": ("length", 0.01, 0),
    "m": ("length", 1, 0),
    "km": ("length", 1000, 0),
    "in": ("length", 0.0254, 0),
    "ft": ("length", 0.3048, 0),
    "yd": ("length", 0.9144, 0),
    "mi": ("length", 1609.344, 0),
    "mg": ("mass", 0.000001, 0),
    "g": ("mass", 0.001, 0),
    "kg": ("mass", 1, 0),
    "oz": ("mass", 0.028349523125, 0),
    "lb": ("mass", 0.45359237, 0),
    "ml": ("volume", 0.001, 0),
    "l": ("volume", 1, 0),
    "ms": ("duration", 0.001, 0),
    "s": ("duration", 1, 0),
    "min": ("duration", 60, 0),
    "h": ("duration", 3600, 0),
    "day": ("duration", 86400, 0),
    "c": ("temperature", 1, 0),
    "f": ("temperature", 5 / 9, -32 * 5 / 9),
    "k": ("temperature", 1, -273.15),
}


def _unit(name: str) -> str:
    unit = name.lower()
    if unit not in _UNITS:
        raise ValueError(f"Unknown unit {name}. Supported units: {', '.join(_UNITS)}.")
    return unit


Unit = Annotated[str, AfterValidator(_unit)]


class ConvertArgs(BaseModel):
    value: float = Field(allow_inf_nan=False, description="The amount to convert")
    unit: Unit = Field(description="The unit to convert from")
    to: Unit = Field(description="The unit to convert to")


class ConvertCommand(ReplyCommand):
    category = "Utility"
    args_model = ConvertArgs
    examples = ("/convert 10 mi to km", "/convert 72 f c")

    def command(self) -> str:
        return "convert"

    def name(self) -> str:
        return "Convert"

    def help(self) -> str:
        return f"Convert length, mass, volume, duration, or temperature. Supported units: {', '.join(_UNITS)}."

    def usage(self) -> str:
        return "/convert <value> <unit> [to] <unit>"

    def preexecute(self, command: BotCommand) -> BotCommand:
        # "to" between the units is optional: /convert 10 mi to km and /convert 10 mi km are the same.
        if len(command.args) == 4 and command.args[2].lower() == "to":
            command.args = (*command.args[:2], command.args[3])
        return command

    def execute(self, command: BotCommand) -> Message:
        args = cast(ConvertArgs, command.params)
        (source_kind, source_scale, source_offset), (target_kind, target_scale, target_offset) = _UNITS[args.unit], _UNITS[args.to]
        if source_kind != target_kind:
            return reply(command, "Units must measure the same kind of quantity.")
        result = args.value * (source_scale / target_scale) + (source_offset - target_offset) / target_scale
        if not isfinite(result):
            return reply(command, "Conversion result is too large.")
        return reply(command, f"{args.value:.10g} {args.unit} = {result:.10g} {args.to}")


class ConvertCommandModel(BaseCommandModel):
    command: type[BaseCommand] = ConvertCommand
