message = "I am a global variable"

def show_scope():

    local_message = "I am a local variable"
    print("Inside function:", message)
    print("Inside function:", local_message)

show_scope()
print("Outside function:", message)

count = 10

def update_count():
    global count
    count = count + 5
    print("Count inside function:", count)

print("Before function call:", count)
update_count()
print("After function call:", count)

square = lambda n: n * n
cube = lambda n: n * n * n
maximum = lambda a, b: a if a > b else b
addition = lambda a, b: a + b

print("Square of 4:", square(4))
print("Cube of 3:", cube(3))
print("Maximum of 10 and 20:", maximum(10, 20))
print("Addition of 5 and 7:", addition(5, 7))
