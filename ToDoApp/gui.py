import functions
from functions import *

import FreeSimpleGUI as sg

# This creates the text on the window. It has to be a string
label = sg.Text("Type in a to-do")

input_box = sg.InputText(tooltip="Enter to-do", key="todo")

add_button = sg.Button("Add")
edit_button = sg.Button("Edit")
complete_button = sg.Button("Complete")

"""
This creates the window
In layout:
 - if you want single line, place all instances in square brackets
 - if you want in multiple lines, place each instance in their own square brackets 

"""
window = sg.Window("My To-Do App",
                   layout=[[label], [input_box],
                           [add_button, edit_button, complete_button]],
                   font=("Helvetica", 11))

# This method display the window on the screen
while True:
    event, values = window.read()
    print(event)
    print(values)
    match event:
        case "Add":
            todos = functions.get_todos()
            new_todo = values["todo"] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)

        case sg.WINDOW_CLOSED:
            break

window.close()