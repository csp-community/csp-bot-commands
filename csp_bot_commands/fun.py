import logging
from random import choice

from csp_bot import BaseCommand, BaseCommandModel, BotCommand, Message, ReplyToOtherCommand

from .common import (
    BEER,
    BUSH,
    CHUCK_NORRIS,
    CHURCHILL,
    COCKTAILS,
    COLORS,
    COMPLIMENTS,
    CONFUCIUS,
    CONSPIRACY,
    CORPORATE,
    DAD_JOKES,
    DRINKING_ESTABLISHMENTS,
    DUNE,
    FORTUNE,
    GERMAN,
    HAIKU,
    HEMINGWAY,
    HITCHHIKER,
    ICELANDIC,
    LATIN,
    MAGIC8,
    MOTIVATIONAL,
    NIETZSCHE,
    PIRATE,
    PRATCHETT,
    PROGRAMMING_JOKES,
    SHAKEPEREAN_MODIFIERS_ONE,
    SHAKEPEREAN_MODIFIERS_TWO,
    SHAKESPEREAN_NOUNS,
    SOVIET,
    STARWARS,
    STOIC,
    TOLKIEN,
    TWAIN,
    WHISKEY,
    WILDE,
    WINE,
    YOGI,
    ZEN,
    a_or_an,
)
from .reply import joined, reply

__all__ = (
    "FunCommand",
    "FunCommandModel",
)
log = logging.getLogger(__name__)


class FunCommand(ReplyToOtherCommand):
    category = "Fun"

    def command(self) -> str:
        return "_fun"

    def name(self) -> str:
        return ""

    def help(self) -> str:
        return ""

    def execute(self, command: BotCommand) -> Message | None:
        log.info(f"Fun command: {command}")
        author = command.source
        targets = joined(command.targets)
        if not targets:
            return
        if "icelandic" in command.args:
            message = [author, " consoles ", *targets, f' with an Icelandic folk saying: "{choice(ICELANDIC)}"']
        elif "german" in command.args:
            message = [author, " teaches ", *targets, f" some German: {choice(GERMAN)}. Prost!"]
        elif "cocktail" in command.args:
            venue = choice(DRINKING_ESTABLISHMENTS)
            cocktail = choice(COCKTAILS)
            message = [author, " calls ", *targets, f' over to the {venue} for a cocktail: "How about {a_or_an(cocktail)} {cocktail}?"']
        elif "beer" in command.args:
            venue = choice(DRINKING_ESTABLISHMENTS)
            beer = choice(BEER)
            message = [author, " calls ", *targets, f' over to the {venue} for a beer: "How about {a_or_an(beer)} {beer}?"']
        elif "dune" in command.args:
            quote = choice(DUNE)
            message = [author, " scrapes wisdom for ", *targets, f' off the sands of Arrakis: "{quote}"']
        elif "bush" in command.args:
            quote = choice(BUSH)
            message = [author, " impresses ", *targets, f' with a quote from George W. Bush: "{quote}"']
        elif "shakespeare" in command.args:
            insult = f"Thou {choice(SHAKEPEREAN_MODIFIERS_ONE)} {choice(SHAKEPEREAN_MODIFIERS_TWO)} {choice(SHAKESPEREAN_NOUNS)}!"
            message = [author, " hurls a Shakespearean insult at ", *targets, f': "{insult}"']
        elif "yogi" in command.args:
            quote = choice(YOGI)
            message = [author, " shares some Yogi Berra wisdom with ", *targets, f': "{quote}"']
        elif "tolkien" in command.args:
            quote = choice(TOLKIEN)
            message = [author, " offers ", *targets, f' wisdom from Middle-earth: "{quote}"']
        elif "fortune" in command.args:
            quote = choice(FORTUNE)
            message = [author, " cracks open a fortune cookie for ", *targets, f': "{quote}"']
        elif "pratchett" in command.args:
            quote = choice(PRATCHETT)
            message = [author, " enlightens ", *targets, f' with Pratchett: "{quote}"']
        elif "wilde" in command.args:
            quote = choice(WILDE)
            message = [author, " graces ", *targets, f' with an Oscar Wilde quip: "{quote}"']
        elif "wine" in command.args:
            venue = choice(DRINKING_ESTABLISHMENTS)
            wine = choice(WINE)
            message = [author, " calls ", *targets, f' over to the {venue} for a glass of wine: "How about {a_or_an(wine)} {wine}?"']
        elif "nietzsche" in command.args:
            quote = choice(NIETZSCHE)
            message = [author, " darkly enlightens ", *targets, f' with Nietzsche: "{quote}"']
        elif "twain" in command.args:
            quote = choice(TWAIN)
            message = [author, " shares a Mark Twain quip with ", *targets, f': "{quote}"']
        elif "zen" in command.args:
            quote = choice(ZEN)
            message = [author, " offers ", *targets, f' a moment of zen: "{quote}"']
        elif "stoic" in command.args:
            quote = choice(STOIC)
            message = [author, " offers ", *targets, f' some Stoic counsel: "{quote}"']
        elif "churchill" in command.args:
            quote = choice(CHURCHILL)
            message = [author, " channels Churchill for ", *targets, f': "{quote}"']
        elif "confucius" in command.args:
            quote = choice(CONFUCIUS)
            message = [author, " shares ancient wisdom with ", *targets, f': "Confucius says: {quote}"']
        elif "starwars" in command.args:
            quote = choice(STARWARS)
            message = [author, " reaches for the Force on behalf of ", *targets, f': "{quote}"']
        elif "hitch" in command.args:
            quote = choice(HITCHHIKER)
            message = [author, " consults the Guide for ", *targets, f': "{quote}"']
        elif "hemingway" in command.args:
            quote = choice(HEMINGWAY)
            message = [author, " pours a drink and quotes Hemingway for ", *targets, f': "{quote}"']
        elif "dad" in command.args:
            joke = choice(DAD_JOKES)
            message = [author, " subjects ", *targets, f' to a dad joke: "{joke}"']
        elif "chuck" in command.args:
            fact = choice(CHUCK_NORRIS)
            message = [author, " informs ", *targets, f' of a Chuck Norris fact: "{fact}"']
        elif "soviet" in command.args:
            soviet = choice(SOVIET)
            message = [author, " reminds ", *targets, f': "{soviet}"']
        elif "conspiracy" in command.args:
            theory = choice(CONSPIRACY)
            message = [author, " whispers to ", *targets, f': "{theory}"']
        elif "magic8" in command.args:
            response = choice(MAGIC8)
            message = [author, " shakes the Magic 8-Ball for ", *targets, f': "\U0001f3b1 {response}"']
        elif "compliment" in command.args:
            compliment = choice(COMPLIMENTS)
            message = [author, " lavishes praise on ", *targets, f': "{compliment}"']
        elif "latin" in command.args:
            phrase = choice(LATIN)
            message = [author, " schools ", *targets, f' in Latin: "{phrase}"']
        elif "pirate" in command.args:
            taunt = choice(PIRATE)
            message = [author, " makes ", *targets, f' walk the plank: "{taunt}"']
        elif "corporate" in command.args:
            buzzword = choice(CORPORATE)
            message = [author, " synergizes with ", *targets, f': "{buzzword}"']
        elif "motivational" in command.args:
            poster = choice(MOTIVATIONAL)
            message = [author, " puts a poster on ", *targets, f'\u2019s wall: "{poster}"']
        elif "haiku" in command.args:
            haiku = choice(HAIKU)
            message = [author, " composes a haiku for ", *targets, f":\n{haiku}"]
        elif "programming" in command.args:
            joke = choice(PROGRAMMING_JOKES)
            message = [author, " shares a programming joke with ", *targets, f': "{joke}"']
        elif "whiskey" in command.args:
            venue = choice(DRINKING_ESTABLISHMENTS)
            dram = choice(WHISKEY)
            message = [author, " calls ", *targets, f' over to the {venue} for a dram: "How about {a_or_an(dram)} {dram}?"']
        elif "highfive" in command.args:
            color = choice(COLORS)
            message = [author, " gives ", *targets, f" a magnificent {color} high five! \u270b"]
        else:
            return None
        return reply(command, *message)


class FunCommandModel(BaseCommandModel):
    command: type[BaseCommand] = FunCommand
