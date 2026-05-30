from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, DataTable
from textual.containers import VerticalScroll



class Table(App):
    def compose(self):
        yield DataTable()

class TrackerApp(App):
    """App to display the screen times"""

    BINDINGS = [
        ("^q", "quit", "Quit the app"),
        ("d", "toggle_dark", "Toggle dark mode")
    ]
    
    #composing the app
    def compose(self):
        yield Header(show_clock=True, icon="O")
        yield Footer(show_command_palette=False)
        yield VerticalScroll(Table())

    def action_toggle_dark(self):
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )



if __name__ == "__main__":
    app = TrackerApp()
    app.run()