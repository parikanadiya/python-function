def variableadd(**kwargs):
    print(type(kwargs))

    for key,val in kwargs.items():
        print(key,":",val)


variableadd(a = 10,b = 20)
variableadd(a = 10,b = 20,c = 30)

