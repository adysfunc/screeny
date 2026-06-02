import sqlite3
import win32gui
from datetime import datetime
import time

def main(): 
    try:
        last_title = None
        start_time = datetime.now()
        totals = {}

        #main loop
        while True:
            window = win32gui.GetForegroundWindow()
            title = win32gui.GetWindowText(window)

            parsed_title = title_parsing(title) #send it to get parsed

            #if not able to access the string then set a message
            if not parsed_title or parsed_title.isspace():
                parsed_title = "Unknown title"


            if parsed_title != last_title:
                if last_title is not None:
                    end_time = datetime.now()
                    duration = int((end_time - start_time).total_seconds())
            
                    sessions  = db_logs(session_time_calculation(totals, last_title, duration))

                last_title = parsed_title
                start_time = datetime.now()

            
            time.sleep(1)  # Check every second


    except KeyboardInterrupt:
        print("LOGGING STOPPED")
        #calculate the data for the window the user was last active on so we dont lose it
        if last_title is not None:
                    end_time = datetime.now()
                    duration = int((end_time - start_time).total_seconds())
            
                    last_session = db_logs(session_time_calculation(totals, last_title, duration))
        # print(totals)


def title_parsing(title):
    parsings = title.split("- ")
    return parsings[-1]


def session_time_calculation(totals, title, duration):
    if title in totals:
        totals[title] += duration
    else:
        totals[title] = duration
    return totals


def db_logs(dict_logs):
    con = sqlite3.connect("tracker.db")

    #cursor object to execute sql
    cur = con.cursor()
    cur.execute(
        """CREATE TABLE IF NOT EXISTS session_logs(
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            duration INTEGER NOT NULL,
            logged_at TEXT NOT NULL DEFAULT current_timestamp
            )""")

    logs = cur.execute("SELECT title, duration FROM session_logs")
    #all db records returned as list of tuples
    tuple_records = logs.fetchall()

    #if the db is empty
    if not tuple_records:
        for title in dict_logs:
            cur.execute("INSERT INTO session_logs (title, duration) VALUES(?, ?)", (title, dict_logs[title]))
        con.commit()


#FIND A WAY TO INSERT NEW TABS IN THE DB
#LOOK INTO TEXTUAL WORKER(their own feature? for bg proccesses? and concurrecny?)
    else: 
        for tup in tuple_records:
            #get the new duration value from the dict
            new_duration = dict_logs.get(tup[0])
            if new_duration is not None and tup[1] != new_duration:
                cur.execute("UPDATE session_logs SET duration = ? WHERE title = ?", (new_duration, tup[0]))
        con.commit()



if __name__ == "__main__":
    main()