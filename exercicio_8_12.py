def make_sandwich(*args):
    """Make a sandwich"""
    print(f"Making a sandwich with the ingredients: ")
    for arg in args:
        print(f"-{arg}")

make_sandwich("peperoni")
make_sandwich("chesse", "ham","olives")