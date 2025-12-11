"""Simple command-line to-do app.

Lets you add, view, and remove tasks stored in a text file with basic deadlines.
"""

import typer
import datetime
from datetime import date
app=typer.Typer()
@app.command()
def add(t: str) -> None:
    """Add a task to the list.

    Asks for a due date and time, combines them with the task text, and saves the
    result to ``tasks.txt``.

    Args:
        t (str): Task text supplied from the command line.

    Returns:
        None: Writes the task to the file and finishes.

    Raises:
        typer.Abort: The user cancels a prompt.
    """
    time=''
    time = typer.prompt("deadline?(dd/mm/yyyy)")
    at=''
    at = typer.prompt("at?(HH:MM)")
    # Keep every task in the same "dd/mm/yyyy at HH:MM text" layout so read()
    # can look at the same character spots each time.
    t=time+" at "+at+" "+t+'\n'
    file1=open("tasks.txt",'a')
    file1.write(t)
    file1.close()
@app.command()
def read() -> None:
    """Show every saved task.

    Reads ``tasks.txt`` and prints each task with how much time is left or if it
    is overdue.

    Returns:
        None: Writes the task list to stdout.

    Raises:
        FileNotFoundError: ``tasks.txt`` does not exist yet.
        ValueError: A task entry uses an unexpected date or time format.
    """
    today1 = datetime.datetime.now()
    file1=open("tasks.txt",'r')
    res=file1.readlines()
    file1.close()
    for i in range(0,len(res)):
        u=res[i]
        # Grab day, month, year, hour, and minute using the fixed character spots
        # from the format saved in add().
        d=int(u[0]+u[1])
        m=int(u[3]+u[4])
        y=int(u[6]+u[7]+u[8]+u[9])
        h=int(u[14]+u[15])
        min=int(u[17]+u[18])
        now=datetime.datetime(y,m,d,h,min)
        # When the deadline passes, this string starts with '-' so we can show
        # that the task is overdue.
        lefttime=str(now-today1)
        print((i+1),". ",res[i])
        if(lefttime[0]=="-"):
            print("Overdue")
        else:
            print("Time left is:",lefttime)
@app.command()
def delete(num: int) -> None:
    """Remove a task by number.

    Rewrites ``tasks.txt`` and skips the entry that matches the chosen list
    number.

    Args:
        num (int): 1-based task number shown by the ``read`` command.

    Returns:
        None: Updates the task file only.

    Raises:
        FileNotFoundError: ``tasks.txt`` cannot be found.
    """
    with open(r"tasks.txt", 'r+') as fp:
        lines = fp.readlines()
        fp.seek(0)
        fp.truncate()
        # Write every line back except the one that matches the chosen number.
        for number, line in enumerate(lines):
            if number not in [num-1]:
                fp.write(line)
if __name__ == "__main__":
    app()
