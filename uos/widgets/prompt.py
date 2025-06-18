from textual.reactive import reactive
from textual.widgets import Static


class Prompt(Static):
    text: reactive[str] = reactive("")
    cursor: reactive[bool] = reactive(True)
    flashing: reactive[bool] = reactive(True)
    # TODO: the reactivity of 'flashing' does not appear to work at all

    def on_mount(self):
        self.styles.dock = "bottom"
        self.cursor_interval = self.set_interval(0.5, self.flash)

    def flash(self):
        self.cursor = not self.cursor

    def render(self) -> str:
        return f"> {self.text}{'█' if self.cursor and self.flashing else ' '}"
