from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, DataTable, Label, Pretty
from textual.widget import Widget
from textual.containers import VerticalScroll
from textual import work
from tracker import tracker_loop
from rich import print
from rich.panel import Panel
from rich.text import Text
import sqlite3


#connect to the db
db_con = sqlite3.connect("tracker.db")
db_cur = db_con.cursor()
data_list = db_cur.execute("SELECT id, title, duration FROM session_logs")
RECORDS = data_list.fetchall()
db_con.commit()

class Table(Widget):
    def compose(self):

        if not RECORDS:
            yield Label("Seems like you haven't used Screeny long enough :)")
        else:
            yield DataTable()

    def on_mount(self):
        if not RECORDS:
            return 
        table = self.query_one(DataTable)
        table.add_columns("App", "UsedFor")
        
        for tup in RECORDS:
            if tup[2] >= 120:
                mins = tup[2] // 60
                table.add_row(*(tup[1], mins), key= tup[0])
            
            else:
                table.add_row(*(tup[1], tup[2]), key= tup[0])
        # table.add_rows(RECORDS)

class Screeny(App):
    #app to display the screen times

    BINDINGS = [
        ("^q", "quit", "Quit the app"),
        ("d", "toggle_dark", "Toggle dark mode")
    ]
    
    #composing the app
    def compose(self):
        yield Header(show_clock=True, icon="O")
        yield Footer(show_command_palette=False)
        yield Table()

    def on_mount(self):
        self.run_tracker()

    # starting the app will start the worker thread
    @work(thread= True)
    def run_tracker(self):
        print("worker started")
        tracker_loop()
        

    
    def action_toggle_dark(self):
        #action to change to dark mode
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )


app = Screeny()
if __name__ == "__main__":
    app.run()