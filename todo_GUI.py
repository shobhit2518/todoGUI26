import FreeSimpleGUI as sg
import functions
import time
import os
sg.theme("DarkBrown1")
if not os.path.exists('todos.txt'):
    with open('todos.txt','w') as file:
        pass
clock = sg.Text("",key="clock")
label = sg.Text("Enter a todo")
input_text = sg.InputText(tooltip="Enter a todo",key="todo")
add_button = sg.Button("Add")
edit_button = sg.Button("Edit")
delete_button = sg.Button("Delete")
exit_button = sg.Button("Exit")
list_box = sg.Listbox(values=functions.read_todos(),size=(45,10),enable_events=True,key="todos")
window = sg.Window("My Todo App",
                   layout=[[clock],
                           [label,input_text,add_button],
                           [list_box],
                           [edit_button,delete_button,exit_button]],
                   font=("Arial",14))

while True:
    event, value = window.read(timeout=200)
    window["clock"].update(value=time.strftime("%d %b %Y %H:%M:%S"))
    # print(event)
    # print(value)
    match event:
        case "Add":
            todos = functions.read_todos()
            new_todo = value['todo'] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            window["todos"].update(values=todos)
            window["todo"].update(value="")
        case sg.WINDOW_CLOSED:
            break
        case "Edit":
            try:
                todos = functions.read_todos()
                existing_todo = value["todos"][0]
                new_todo = value["todo"] + "\n"
                existing_todo_index = todos.index(existing_todo)
                todos[existing_todo_index] = new_todo
                functions.write_todos(todos)
                window["todos"].update(values=todos)
                window["todos"].update(value=" ")
            except IndexError:
                sg.popup("please select a todo to edit",font=("Arial",14))

        case "todos":
            window["todo"].update(value=value["todos"][0])
        case "Delete":
            try:
                todos = functions.read_todos()
                todo_to_delete = value["todos"][0]
                todo_to_delete_index = todos.index(todo_to_delete)
                todos.pop(todo_to_delete_index)
                functions.write_todos(todos)
                window["todos"].update(values=todos)
                window["todo"].update(value=" ")
            except IndexError:
                sg.popup("please select a todo to delete", font=("Arial", 14))
        case "Exit":
            break
window.close()