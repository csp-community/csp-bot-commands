from datetime import UTC, datetime
from typing import Annotated, cast
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from csp_bot import BaseCommand, BaseCommandModel, BotCommand, Message, ReplyCommand
from pydantic import AfterValidator, BaseModel, Field

from .reply import reply

__all__ = ("TimeArgs", "TimeCommand", "TimeCommandModel")


def _zone(name: str) -> str:
    try:
        ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError):
        raise ValueError(f"Unknown timezone {name}. Use an IANA name such as America/New_York.") from None
    return name


Zone = Annotated[str, AfterValidator(_zone)]


class TimeArgs(BaseModel):
    when: str = Field(description="A local ISO date and time such as 2026-11-22T09:00, or now")
    zone: Zone = Field(description="The timezone of the time")
    targets: list[Zone] = Field(min_length=1, description="The timezones to convert to")


class TimeCommand(ReplyCommand):
    category = "Utility"
    args_model = TimeArgs
    examples = ("/time 2026-11-22T09:00 America/New_York in Europe/London", "/time now UTC in Asia/Tokyo America/Chicago")

    def command(self) -> str:
        return "time"

    def name(self) -> str:
        return "Time"

    def help(self) -> str:
        return "Convert a local ISO date and time, or now, between IANA timezones. Include a date for daylight saving time."

    def usage(self) -> str:
        return "/time <YYYY-MM-DDTHH:MM|now> <source-zone> [in] <target-zone> [<target-zone> ...]"

    def preexecute(self, command: BotCommand) -> BotCommand:
        # "in" before the target zones is optional.
        if len(command.args) >= 4 and command.args[2].lower() == "in":
            command.args = (*command.args[:2], *command.args[3:])
        return command

    def execute(self, command: BotCommand) -> Message:
        args = cast(TimeArgs, command.params)
        zones = [ZoneInfo(name) for name in [args.zone, *args.targets]]
        source = zones[0]
        try:
            if args.when.lower() == "now":
                instant = datetime.now(source).astimezone(UTC)
            else:
                try:
                    local = datetime.fromisoformat(args.when)
                except ValueError:
                    raise ValueError("Use an ISO date and time such as 2026-11-22T09:00, or now.") from None
                if local.tzinfo is not None:
                    raise ValueError("Supply a local date and time without a UTC offset, followed by its timezone.")
                aware = local.replace(tzinfo=source)
                instant = aware.astimezone(UTC)
                if instant.astimezone(source).replace(tzinfo=None) != local:
                    raise ValueError("That local time does not exist because of a daylight saving transition.")
                if aware.utcoffset() != local.replace(tzinfo=source, fold=1).utcoffset():
                    raise ValueError("That local time is ambiguous because of a daylight saving transition. Supply the time in UTC instead.")
        except ValueError as exc:
            return reply(command, str(exc))
        return reply(command, "\n".join(f"{instant.astimezone(zone).isoformat(timespec='seconds')} {zone.key}" for zone in zones))


class TimeCommandModel(BaseCommandModel):
    command: type[BaseCommand] = TimeCommand
