from textual.app import App, ComposeResult, RenderResult
from textual.widget import Widget
from textual.binding import Binding
from textual.widgets import OptionList, Static
from textual.widgets.option_list import Option
from textual.content import Content
from textual.reactive import var
from textual import on
from textual.containers import VerticalGroup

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


class MenuItem:
    text: var[str] = var("")
    response: var[str] = var("")  # Shown in Prompt

    # eg. Display Text, there is also a submenu terminal type, which appears to load another terminal entry as a child
    item_type: var[str] = var("")

    # if type is 'display text'
    display_text: var[str] = var("")


class MainContent(Widget):
    def compose(self):
        yield VerticalGroup()


class MyOptionList(OptionList):
    def on_mount(self) -> None:
        options = [self._make_entry_content(i) for i in self.options]
        self.clear_options()
        self.add_options(options)

        self.highlighted = 0

    def _make_entry_content(self, opt: Option) -> Content:
        return Content.from_markup(f"\[{opt.prompt}]")


class Prompt(Static):
    index: var[int] = var(0)

    def on_mount(self):
        self.styles.dock = "bottom"

    def watch_index(self) -> None:
        content = Content.from_markup(f"> {self.index}")
        self.update(content)


class MyApp(App):
    CSS_PATH = "main.tcss"
    BINDINGS = [Binding("q", "quit", "Quit", show=False, priority=True)]

    async def on_mount(self) -> None:
        pass

    def compose(self) -> ComposeResult:
        yield MainContent(
            Static(welcome_text),
            Static(ternimal_name),
            Static(""),
            Static(body[0]),
            MyOptionList(
                "Deactivate", "About your Defense System", "System Diagnostics"
            ),
            Prompt(),
        )

    @on(MyOptionList.OptionHighlighted)
    def update_label(self, event: MyOptionList.OptionHighlighted) -> None:
        self.query_one(Prompt).index = event.option_index


if __name__ == "__main__":
    app = MyApp()
    app.run()
