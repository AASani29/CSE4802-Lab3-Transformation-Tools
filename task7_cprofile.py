def print_method(name):
    print(f"Hello, {name}!")

def test_print_method():
    names = ["Alice", "Bob", "Charlie"]
    for name in names:
        print_method(name)

test_print_method()
