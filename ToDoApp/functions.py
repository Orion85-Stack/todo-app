# after a def funtion, keep 2 spaces between the function and rest of the code.
# also - all new functions should be on top of the code
# constant parameters are placed at the top and written in all caps

FILEPATH = "todos.txt"


def get_todos(filepath=FILEPATH):
    """ Reads a text file and returns a list of to-do items. """
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local

# this function is more like a procedure and doesn't return anything, just modifies
def write_todos(todos_arg, filepath=FILEPATH):
    """ Write the to-do items list in the text file to the specified path."""
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)

if __name__ == "__main__":
    print(get_todos())
    print("hello")