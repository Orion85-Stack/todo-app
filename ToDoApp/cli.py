from functions import * #this stands for all
import time

now = time.strftime("%b %d %Y, %H:%M:%S")
print(f"It is : {now}")

while True:
    # get user input and strip space chars from it
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()

    if user_action.startswith("add"):
        todo = user_action[4:]

        # context manager for files. This also closes the file. See also the function at the top
        todos = get_todos()

        todos.append(todo + "\n")

        write_todos(todos)

    elif user_action.startswith("show"):
        print(8*"****")

        todos = get_todos()

        # new_todos = [item.strip("\n") for item in todos]
        # (can use a list comprehension as well, just to assign to a new variable list)

        for index,item in enumerate(todos):
            item = item.strip("\n")     # here is easier to implement in the code directly as for-loop exist
            row = f"{index + 1}-{item}"
            print(row)

        print(8*"****")

    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:])
            print(number)
            number = number - 1

            todos = get_todos()

            new_todo = input("Enter new todo: ")
            todos[number] = new_todo + "\n"

            write_todos(todos)

        # remember to specify the type of Error - as there are many different errors and not to confuse
        except ValueError:
            print("Your command is not valid. Please try again.")
            continue

    elif user_action.startswith("complete"):
        try:
            number = int(user_action[9:])
            print(number)

            todos = get_todos()

            index = number - 1
            todo_to_remove = todos[index].strip("\n")
            todos.pop(index)

            write_todos(todos)

            message = f"Todo: {todo_to_remove}, was removed from the list"
            print(message)

        except IndexError:
            print(f"There is no item with that number {number}, please try again.")
            continue # continue will start from the top for an input

    elif user_action.startswith("exit"):
        print("Existing...")
        break

    else :
        print("Invalid command")

print("Goodbye")