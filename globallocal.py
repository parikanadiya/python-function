#global and Local scope of variable
##########################1
a = 10
def value():
    a = 5
    a += 10
    print(a)

def anothervalue():
    print(a)

value()
anothervalue()

##########################2

# #to make global available to the function to modify\
a = 10
def value():
    global a
    a = a + 5
    print(a)

def anothervalue():
    print(a)

value()
anothervalue()

# """

##########################3
x = 10  # global variable

# def modify():
#     global x 
#     x = x + 5  # Trying to modify global x
#     print(x)

# def changes():
#     print(x)
# modify()
# changes()


# When Python sees x = x + 5 inside a function it treats x as a local variable
# The right hand side x + 5 tries to read the local x before its assigned causing an error



##########################4
# x = 10  # global variable
# def modify():
#     global x
#     x = x + 5  # Trying to modify global x
#     print(x)

# modify()
# print(x)

