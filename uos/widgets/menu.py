from textual.content import Content
from textual.message import Message
from textual.widget import Widget
from textual.widgets import OptionList


class MenuItem(Widget):
    text: str
    response: str  # Shown in Prompt
    action: str

    def __init__(self, text: str, response: str = "", action: str = None):
        self.text = text
        self.response = response
        self.action = action

        super().__init__()


class OptionsMenu(OptionList):
    def __init__(self, *menu_options: MenuItem) -> None:
        self.menu_options = menu_options
        super().__init__()

    def on_mount(self) -> None:
        options = [self._make_entry_content(i) for i in self.menu_options]
        self.clear_options()
        self.add_options(options)

        self.highlighted = 0
        self.focus()

    class MenuItemSelected(Message):
        def __init__(self, item: MenuItem) -> None:
            self.item = item
            super().__init__()

    def action_cursor_up(self):
        # TODO: Play select sound
        pass

    def action_cursor_down(self):
        # TODO: Play select sound
        pass

    def action_select(self):
        if self.highlighted:
            option = self.menu_options[self.highlighted]
            self.post_message(self.MenuItemSelected(option))

    def _make_entry_content(self, opt: MenuItem) -> Content:
        return Content.from_markup(f"\[{opt.text}]")
