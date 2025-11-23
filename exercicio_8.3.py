#The code below creates a function that takes that size of a shirt 
#and the text that is gonna go in it, and print this infotmation

def make_shit(size='g', text='I love python'):
    """makes a shirt"""
    print(f"You gonna make a shirt of size {size} and with the text {text}")

make_shit()
make_shit('m')
make_shit("m", "Hello world")
make_shit(size="g", text="Hello world")  