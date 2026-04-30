def outer():
    a = int(input("Enter value "))
    b = int(input("Enter value "))
    def inner(a,b):
        return a+b
    return inner(a,b)

print(outer())

    
