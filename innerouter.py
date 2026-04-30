def outer():
  a = int(input("enter value : "))
  b = int(input("enter value : "))

  def inner(a,b):
    return a + b
  
  return inner(a,b)

ans = outer()
print(ans)


# def outer():
#     print("hello outer")
#     def inner():
#         return 5
#     return inner()
    

# print(outer())
