# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "textual",
#     "pydub",
#     "audioop-lts",
#     "simpleaudio",
# ]
# ///

from textual import on
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import VerticalGroup
from textual.reactive import reactive
from textual.widget import Widget

from uos.widgets import MenuItem, OptionsMenu, Prompt, Typer

welcome_text = "Welcome to ROBCO Industries (TM) Termlink"
ternimal_name = "RB-2851: Robot Storage Control Terminal"
body = [
    """Standardized Turret Control Firmware v8.13
STATUS: ERROR, All Clear
ADMIN: Turret Defence System
UNITS CONNECTED:1
                     
Please exercise caution around turret. Users should always assume that turrets are loaded and capable of live-fire.
Please choose an option:
"""
]


class MainContent(Widget):
    def compose(self):
        yield VerticalGroup()


class MyApp(App):
    CSS_PATH = "main.tcss"

    BINDINGS = [
        Binding("q", "quit", "Quit", show=False, priority=True),
        Binding("escape", "stop_typer", "Stops any typing animation"),
    ]

    ready = reactive(False, recompose=True)

    def compose(self) -> ComposeResult:
        with MainContent():
            yield Typer(
                welcome_text + "\n\n" + ternimal_name + "\n\n" + body[0],
                id="typer",
                immediate=self.ready,
            )
            if self.ready:
                yield OptionsMenu(
                    MenuItem("Deactivate", "egg"),
                    MenuItem("About your Defense System", "egg"),
                    MenuItem("System Diagnostics", "egg"),
                )
            yield Prompt(id="prompt")

    def action_stop_typer(self) -> None:
        """Find a running typer instance and stop it from typing"""
        self.query_one("#typer", Typer).action_stop()

    def watch_ready(self) -> None:
        for prompt in self.query(Prompt):
            prompt.flashing = self.ready
            prompt.refresh()

    @on(Typer.Done)
    def update_ready(self):
        """When the typer is done typing, mark as ready for user input"""
        self.ready = True

    @on(OptionsMenu.MenuItemSelected)
    def update_label(self, event: OptionsMenu.MenuItemSelected) -> None:
        """If there's a menu and an item is selected, choose how to react"""
        for prompt in self.query(Prompt):
            prompt.text = event.item.response


if __name__ == "__main__":
    app = MyApp()
    app.run()
