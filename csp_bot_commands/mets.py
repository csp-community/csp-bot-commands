import logging
from html import escape

from chatom.format import Bold, FormattedMessage, Table, Text
from csp_bot import BaseCommand, BaseCommandModel, BotCommand, Message, ReplyToOtherCommand

from .reply import reply

log = logging.getLogger(__name__)

try:
    import pandas
except ModuleNotFoundError:
    pandas = None
    log.warning("pandas is not installed, `/mets` commands will not function properly.")

for _optional_dependency in ("html5lib", "lxml", "tabulate"):
    try:
        __import__(_optional_dependency)
    except ModuleNotFoundError:
        log.warning("%s is not installed, `/mets` commands may not function properly.", _optional_dependency)

__all__ = (
    "MetsCommand",
    "MetsCommandModel",
    "get_roster",
    "get_schedule",
    "get_standings",
    "get_stats",
)


def get_stats():
    assert pandas is not None
    dfs = pandas.read_html("https://www.espn.com/mlb/team/stats/_/name/nym/new-york-mets")
    df = pandas.concat(dfs[:2], axis=1)
    return df


def get_roster():
    assert pandas is not None
    dfs = pandas.read_html("https://www.espn.com/mlb/team/roster/_/name/nym/new-york-mets")
    df = pandas.concat(dfs)[["Name", "POS", "BAT", "THW", "Age", "HT", "WT"]]
    df["Name"] = df["Name"].str.replace("\\d+", "")
    return df


def get_schedule():
    assert pandas is not None
    df = pandas.read_html("https://www.espn.com/mlb/team/schedule/_/name/nym")[0]
    df = df.iloc[1:]
    df.columns = ["Date", "Opponent", "Result", "W-L", "Win", "Loss", "Save", "Att"]
    df = df[df["Date"] != "DATE"]
    return df


def get_standings():
    assert pandas is not None
    dfs = pandas.read_html("https://www.espn.com/mlb/standings/_/group/overall")
    teams = dfs[0].columns.tolist() + dfs[0].iloc[:, 0].tolist()
    teams = [n.replace("e --", "") for n in teams]
    team_names = []
    team_acronyms = []
    for team in teams:
        # 2 letter
        for _ in ("TB", "SF", "SD", "KC"):
            if team.startswith(_):
                team_acronyms.append(_)
                team_names.append(team[2:])
                break
        else:
            team_acronyms.append(team[:3])
            team_names.append(team[3:])
    df = dfs[1]
    df["Team"] = team_acronyms
    df["Name"] = team_names
    df = df[
        [
            "Team",
            "Name",
            "W",
            "L",
            "PCT",
            "GB",
            "HOME",
            "AWAY",
            "RS",
            "RA",
            "DIFF",
            "STRK",
            "L10",
        ]
    ]
    return df


class MetsCommand(ReplyToOtherCommand):
    category = "Utility"

    def command(self) -> str:
        return "mets"

    def name(self) -> str:
        return "Mets Information"

    def help(self) -> str:
        return "Information about the Mets."

    def usage(self) -> str:
        return "/mets [stats | roster | schedule | standings]"

    def execute(self, command: BotCommand) -> Message:
        log.info(f"Mets command: {command}")

        try:
            if pandas is None:
                raise ValueError("pandas not installed")
            if "stats" in command.args:
                message = get_stats()
                kind = "Mets Statistics"
            elif "roster" in command.args:
                message = get_roster()
                kind = "Mets Roster"
            elif "schedule" in command.args:
                message = get_schedule()
                kind = "Mets Schedule"
            else:
                message = get_standings()
                kind = "League Standings"

            table = Table.from_data(data=message.astype(str).values.tolist(), headers=[str(column) for column in message.columns])
            if command.backend == "symphony":
                # A collapsed card keeps a long table from filling the Symphony chat.
                body = FormattedMessage(content=[table]).render_for(command.backend)
                return Message(
                    content=f'<expandable-card state="collapsed"><header>{escape(kind)}</header><body variant="default">{body}</body></expandable-card>',
                    channel=command.channel,
                    backend=command.backend,
                )
            return reply(command, Bold(child=Text(content=kind)), table)
        except ValueError:
            # error pulling tables
            log.exception("Error pulling Mets data")
            message = "Mets data unavailable right now!"
            if pandas is None:
                message += " (pandas not installed)"
            return reply(command, message)


class MetsCommandModel(BaseCommandModel):
    command: type[BaseCommand] = MetsCommand
