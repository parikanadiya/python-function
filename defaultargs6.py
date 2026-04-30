def greet(name="anonymous",msg="good morning "):
    print(msg + name)

greet()
greet("birva")
greet(msg = "good evening ")
greet("birva","good evening ")

"""
after default argument you are not allowed to place non-default arguments

so default should be last argument
def greet(name,msg="good morning "): right
def greet(msg="good morning ",name): wrong

if your argument is default then only it wont raise error otherwise will
"""