from tkinter import *

PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

reps = 1

TICK = ""
timer = None

WORK_SEC = WORK_MIN * 60
SHORT_BREAK_SEC = SHORT_BREAK_MIN * 60
LONG_BREAK_SEC = LONG_BREAK_MIN * 60

def reset():
    global timer, TICK, reps

    if timer is not None:
        window.after_cancel(timer)

    timer = None

    canvas.itemconfig(timer_text, text="25:00")
    title_label.config(text="Timer")

    TICK = ""
    check_marks.config(text="")
    reps = 1

def start_timer():
    global reps, WORK_SEC, SHORT_BREAK_SEC, LONG_BREAK_SEC, TICK, timer

    if timer is not None:
        return

    if reps %8 == 0:
        count_down(LONG_BREAK_SEC)
        title_label.config(text="Break", fg=RED)
        TICK = ""
        check_marks.config(text=TICK)
    elif reps % 2 == 0:
        count_down(SHORT_BREAK_SEC)
        title_label.config(text="Break", fg=PINK)
        TICK += "✔"
        check_marks.config(text=TICK)
    else:
        count_down(WORK_SEC)
        title_label.config(text="Work", fg=GREEN)


def count_down(count):
    global reps

    seconds = count % 60
    minutes = count // 60
    if seconds < 10:
         seconds = f"0{seconds}"
    if minutes < 10:
        minutes = f"0{minutes}"
    canvas.itemconfig(timer_text, text=f"{minutes}:{seconds}")

    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    elif count == 0:
        reps += 1
        start_timer()

window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)


title_label = Label(text="Timer", fg=GREEN, font=(FONT_NAME, 50), bg=YELLOW, highlightthickness=0)
title_label.grid(column=1, row=0)

canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100,112, image=tomato_img)
timer_text = canvas.create_text(100, 130, text="00:00", fill='white', font=(FONT_NAME, 35, 'bold'))
canvas.grid(column=1, row=1)

start_button = Button(text="Start", highlightthickness=0, command=start_timer)
start_button.grid(column=0, row=2)


reset_button = Button(text="Reset", highlightthickness=0, command=reset)
reset_button.grid(column=2, row=2)

check_marks = Label(text="", highlightthickness=0, bg=YELLOW, fg=GREEN)
check_marks.grid(column=1, row=3)
window.mainloop()