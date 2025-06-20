# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "textual",
#     "pydub",
#     "audioop-lts",
#     "simpleaudio",
# ]
# ///

from os import path
from pathlib import Path

import tomllib
from textual import on
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import VerticalGroup
from textual.events import ScreenResume, ScreenSuspend
from textual.reactive import reactive
from textual.screen import Screen

from uos.widgets import MenuItem, OptionsMenu, Prompt, Typer


class MainContent(Screen):
    CSS_PATH = "main.tcss"
    BINDINGS = [
        Binding("escape", "stop_typer", "Stops any typing animation"),
    ]

    ready = reactive(False, recompose=True)

    def action_stop_typer(self) -> None:
        """Find a running typer instance and stop it from typing"""
        if not self.ready:
            self.query_one("#typer", Typer).action_stop()
        else:
            self.app.pop_screen()

    @on(Typer.Done)
    def update_ready(self):
        """When the typer is done typing, mark as ready for user input"""
        self.ready = True

    @on(ScreenSuspend)
    def screen_suspend(self):
        self.ready = False

    @on(ScreenResume)
    def screen_resume(self):
        self.query_one("#typer", Typer).action_restart()

    def __init__(
        self,
        welcome_text: str = "",
        terminal_name: str = "",
        body: list[str] = [],
        menu_items: list[MenuItem] = None,
        name=None,
        id=None,
        classes=None,
    ):
        self.welcome_text = welcome_text
        self.terminal_name = terminal_name
        self.body = body
        self.menu_items = menu_items
        super().__init__(name, id, classes)

    def watch_ready(self) -> None:
        for prompt in self.query(Prompt):
            prompt.flashing = self.ready
            prompt.refresh()

    @on(OptionsMenu.MenuItemSelected)
    def update_label(self, event: OptionsMenu.MenuItemSelected) -> None:
        """If there's a menu and an item is selected, choose how to react"""
        for prompt in self.query(Prompt):
            prompt.text = event.item.response

        exec(f"self.app.{event.item.action}")

    def compose(self) -> ComposeResult:
        with VerticalGroup():
            yield Typer(
                self.welcome_text
                + "\n\n"
                + self.terminal_name
                + "\n\n"
                + "\n\n".join(self.body),
                id="typer",
                immediate=self.ready,
            )
            if self.ready and self.menu_items:
                yield OptionsMenu(*self.menu_items)
        yield Prompt(id="prompt")


class MyApp(App):
    BINDINGS = [
        Binding("q", "quit", "Quit", show=False, priority=True),
    ]

    def on_mount(self) -> None:
        pa = Path(__file__).absolute()

        with open("config.toml", "rb") as f:
            data = tomllib.load(f)

            for screen_name, screen in data.get("screens", {}).items():
                self.install_screen(
                    MainContent(
                        welcome_text=screen.get("welcome", ""),
                        terminal_name=screen.get("name", ""),
                        body=[screen.get("text", "")],
                        menu_items=[
                            MenuItem(
                                i.get("label", ""),
                                i.get("response", ""),
                                i.get("action"),
                            )
                            for i in screen.get("menu", [])
                        ],
                    ),
                    name=screen_name,
                )

        self.push_screen("main")


if __name__ == "__main__":
    app = MyApp()
    app.run()
