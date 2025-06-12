from textual.app import App, ComposeResult, RenderResult
from textual.widget import Widget
from textual.binding import Binding
from textual.widgets import OptionList, Static
from textual.widgets.option_list import Option
from textual.content import Content
from textual.reactive import var
from textual import on
from textual.containers import VerticalGroup


class MainContent(Widget):
    def on_mount(self):
        self.styles.background = "black 0%"
        self.styles.max_width = 50
        self.styles.max_height = 21
        self.styles.margin = [1, 4]

    def compose(self):
        yield VerticalGroup()


class MyOptionList(OptionList):
    DEFAULT_CSS = """
    MyOptionList > .option-list--option-highlighted {
      color: black;
      background: white;
    }
    MyOptionList:focus > .option-list--option-highlighted {
      color: black;
      background: white;
    }
    """

    def on_mount(self) -> None:
        self.styles.border = "none"
        self.styles.background = "black 0%"
        self.styles.padding = 0

        options = [self._make_entry_content(i) for i in self.options]
        self.clear_options()
        self.add_options(options)

        self.highlighted = 0

    def _make_entry_content(self, opt: Option) -> Content:
        return Content.from_markup(f"\[{opt.prompt}]")


class MyStatic(Static):
    index: var[int] = var(0)

    def on_mount(self):
        self.styles.dock = "bottom"

    def watch_index(self) -> None:
        content = Content.from_markup(f"> {self.index}")
        self.update(content)


class MyApp(App):
    BINDINGS = [Binding("q", "quit", "Quit", show=False, priority=True)]

    async def on_mount(self) -> None:
        pass

    def compose(self) -> ComposeResult:
        yield MainContent(
            Static(
                """Welcome to ROBCO Industries (TM) Termlink
RB-2851: Robot Storage Control Terminal
                     
Standardized Turret Control Firmware v8.13
STATUS: ERROR, All Clear
ADMIN: Turret Defence System
UNITS CONNECTED:1
                     
Please exercise caution around turret. Users should always assume that turrets are loaded and capable of live-fire.
"""
            ),
            Static("Please choose an option:"),
            MyOptionList(
                "Deactivate", "About your Defense System", "System Diagnostics"
            ),
            MyStatic(),
        )

    @on(MyOptionList.OptionHighlighted)
    def update_label(self, event: MyOptionList.OptionHighlighted) -> None:
        self.query_one(MyStatic).index = event.option_index


if __name__ == "__main__":
    app = MyApp()
    app.run()
