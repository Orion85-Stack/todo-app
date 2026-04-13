import functions
import FreeSimpleGUI as sg
import time

sg.theme('DarkTeal12')

clock = sg.Text("", key="clock")
# This creates the text on the window. It has to be a string
label = sg.Text("Type in a to-do")

input_box = sg.InputText(tooltip="Enter to-do", key="todo")

add_button = sg.Button("Add")
edit_button = sg.Button("Edit")
complete_button = sg.Button("Complete")
exit_button = sg.Button("Exit")

list_box = sg.Listbox(values=functions.get_todos(), key="todos",
                      enable_events=True, size=[45,10])

"""
This creates the window
In layout:
 - if you want single line, place all instances in square brackets
 - if you want in multiple lines, place each instance in their own square brackets 

"""
window = sg.Window("My To-Do App",
                   layout=[[clock],
                           [label], [input_box],
                           [add_button],
                           [list_box],
                           [edit_button, complete_button, exit_button]],
                   font=("Helvetica", 11))

# This method display the window on the screen
while True:
    event, values = window.read(timeout=200)
    window["clock"].update(value=time.strftime("%b %d, %Y %H:%M:%S"))
    # print(1, event)
    # print(2, values)
    # print(3, values["todos"])
    match event:
        case "Add":
            todos = functions.get_todos()
            new_todo = values["todo"] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            window["todos"].update(values=todos)

        case "Edit":
            try:
                todo_to_edit = values["todos"][0]
                new_todo = values["todo"]

                todos = functions.get_todos()
                index = todos.index(todo_to_edit)
                todos[index] = new_todo
                functions.write_todos(todos)
                window["todos"].update(values=todos)
            except IndexError:
                sg.popup("Please select a to-do to edit", font=("Helvetica", 11))
                print("Please select an item first")

        case "todos":
            window["todo"].update(value=values['todos'][0])

        case "Complete":
            try:
                todo_to_complete = values["todos"][0]
                todos = functions.get_todos()
                todos.remove(todo_to_complete)
                functions.write_todos(todos)
                window["todos"].update(values=todos)
                window["todo"].update(value="")
            except IndexError:
                sg.popup("Please select a to-do to complete", font=("Helvetica", 11))

        case "Exit":
            break

        case sg.WINDOW_CLOSED:
            break

window.close()