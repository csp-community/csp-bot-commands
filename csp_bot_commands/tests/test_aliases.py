import csp_bot_commands
from csp_bot_commands import ChooseCommand, TroutSlapCommand


def _commands():
    models = [value for name, value in vars(csp_bot_commands).items() if name.endswith("CommandModel") and name != "BaseCommandModel"]
    return [model.model_fields["command"].default() for model in models]


def test_names_and_aliases_do_not_collide():
    names = [name for command in _commands() for name in (command.command(), *getattr(command, "aliases", ()))]
    assert len(names) == len(set(names))


def test_aliases():
    assert ChooseCommand.aliases == ("pick",)
    assert TroutSlapCommand.aliases == ("trout",)
