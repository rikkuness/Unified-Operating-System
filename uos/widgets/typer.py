from textual.message import Message
from textual.visual import VisualType
from textual.widgets import Static


class Typer(Static):
    """A widget that 'types out' static content a character at a time.

    Args:
        content: A Content object, Rich renderable, or string containing console markup.
        delay: The interval at which each character is typed out.
    """

    def __init__(
        self,
        content: VisualType,
        delay: float = 0.05,
        immediate: bool = False,
        id: str | None = None,
    ) -> None:
        self.full_content = content
        self.delay = delay
        self.immediate = immediate
        super().__init__(id=id)

    class Done(Message):
        """We have finished typing"""

    def on_mount(self) -> None:
        if self.immediate:
            self.update(self.full_content)
        else:
            self.update_timer = self.set_interval(self.delay, self.update_text)

    def action_stop(self) -> None:
        self.update(self.full_content)  # Make sure all content is rendered
        if hasattr(self, "update_timer"):
            self.update_timer.stop()  # Stop the timer from running updates
        self.post_message(self.Done())  # Send a message to say we're done

    def action_restart(self) -> None:
        self.update("")
        self.on_mount()

    def update_text(self) -> None:
        if len(self._content) >= len(self.full_content):
            self.action_stop()
            return  # Nothing more to add

        i = len(self._content)
        next_chunk = self.full_content[i]

        # Continue grabbing characters while they're space or newline
        while i + 1 < len(self.full_content) and self.full_content[i + 1] in " \n":
            i += 1
            next_chunk += self.full_content[i]

        # Add one more non-space character if possible
        if i + 1 < len(self.full_content):
            next_chunk += self.full_content[i + 1]
            i += 1

        self.update(self.full_content[: i + 1])

        # TODO: Playing sounds crashes app idk why
        # self.sound.play()
