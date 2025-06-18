from textual.content import Content
from textual.message import Message
from textual.widget import Widget
from textual.widgets import OptionList
from textual.widgets.option_list import Option


class MenuItem(Widget):
    text: str
    response: str  # Shown in Prompt

    # eg. Display Text, there is also a submenu terminal type, which appears to load another terminal entry as a child
    item_type: str

    # if type is 'display text'
    display_text: str

    def __init__(
        self,
        text: str,
        response: str = "",
        item_type: str = "",
        display_text: str = None,
    ):
        self.text = text
        self.response = response
        self.item_type = item_type
        self.display_text = display_text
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

    def action_select(self):
        if self.highlighted:
            option = self.menu_options[self.highlighted]
            self.post_message(self.MenuItemSelected(option))

    def _make_entry_content(self, opt: MenuItem) -> Content:
        return Content.from_markup(f"\[{opt.text}]")
