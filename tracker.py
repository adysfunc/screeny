import sqlite3
import win32gui
from datetime import datetime
import time

def tracker_loop(): 
    try:
        print("tracking started")
        last_title = None
        start_time = datetime.now()
        todays_date = start_time.date().isoformat()
        con = sqlite3.connect("tracker.db")

        #cursor object to execute sql
        cur = con.cursor()
        cur.execute(
            """CREATE TABLE IF NOT EXISTS session_logs(
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                duration INTEGER NOT NULL,
                logged_at TEXT NOT NULL,
                log_date TEXT NOT NULL,
                UNIQUE(title, log_date)
                )""")

        logs = cur.execute("SELECT title, duration FROM session_logs WHERE log_date = ?", (todays_date,))
        todays_totals = dict(logs.fetchall())
        print(todays_totals)

        #main loop
        while True:
            #check if its the same day/date, if not then add the current duration and start for a new day
            if datetime.now().date().isoformat() != todays_date:
                db_logs(todays_totals, todays_date, cur, con)
                todays_total.clear()
                todays_date = datetime.now().date().isoformat()

            window = win32gui.GetForegroundWindow()
            title = win32gui.GetWindowText(window)

            parsed_title = title_parsing(title) #send it to get parsed

            #if not able to access the string then set a message
            if not parsed_title or parsed_title.isspace():
                parsed_title = "Title unknown"

            #check if users window has changed
            if parsed_title != last_title:
                if last_title is not None:
                    end_time = datetime.now()
                    duration = int((end_time - start_time).total_seconds())
            
                    sessions  = db_logs(session_time_calculation(todays_totals, last_title, duration), todays_date, cur, con)

                last_title = parsed_title
                start_time = datetime.now()

            
            time.sleep(5)  # Check every 5secs


    except KeyboardInterrupt:
        print("LOGGING STOPPED")
        #calculate the data for the window the user was last active on so we dont lose it
        if last_title is not None:
            end_time = datetime.now()
            duration = int((end_time - start_time).total_seconds())
            
            last_session = db_logs(session_time_calculation(todays_totals, last_title, duration), todays_date, cur, con)
            print(todays_totals)


def title_parsing(title):
    parsings = title.split("- ")
    return parsings[-1]


def session_time_calculation(totals, title, duration):
    if title in totals:
        totals[title] += duration
    else:
        totals[title] = duration
    return totals




def db_logs(dict_logs, todays_date, cur, con):
    for title in dict_logs:
        #insert a new title
        logged_at = datetime.now().isoformat(sep=" ", timespec= "seconds")
        cur.execute(
            """INSERT INTO session_logs(title, duration, logged_at, log_date) VALUES(?, ?, ?, ?) 
            ON CONFLICT(title, log_date)
            DO UPDATE SET duration = excluded.duration""",
            (title, dict_logs[title],logged_at, todays_date))
        
    con.commit()



if __name__ == "__main__":
    tracker_loop()