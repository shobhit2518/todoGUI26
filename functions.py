def read_todos(filename="todos.txt"):
    with open(filename, "r") as file:
        todos_list = file.readlines()
    return todos_list

def write_todos( todos,filename="todos.txt"):
    with open(filename, "w") as file:
        file.writelines(todos)

if __name__ == "__main__":
    print("hello world")
    print(read_todos())