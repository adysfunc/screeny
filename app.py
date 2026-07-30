from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, DataTable
from textual.widget import Widget
from textual.containers import VerticalScroll
from textual import work
from tracker import tracker_loop
import sqlite3

#LOOK INTO TEXTUAL WORKER(their own feature? for bg proccesses? and concurrecny?)

#connect to the db

db_con = sqlite3.connect("tracker.db")
db_cur = db_con.cursor()
data_list = db_cur.execute("SELECT title, duration FROM session_logs")
RECORDS = data_list.fetchall()
db_con.commit()

class Table(Widget):
    def compose(self):
        yield DataTable()

    def on_mount(self):
        table = self.query_one(DataTable)
        table.add_columns("App", "UsedFor")
        table.add_rows(RECORDS)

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

    #starting the app will start the 
    # @work(thread= True)
    # def run_tracker(self):
    #     tracker.tracker_loop()

    def action_toggle_dark(self):
        #action to change to dark mode
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )


app = Screeny()
if __name__ == "__main__":
    app.run()