def variableadd(*how):
    print(type(how))
    sum = 0
    for i in how:
        sum += i

    print(sum)


variableadd(10,20)
variableadd(10,20,30)
variableadd(10,4,5,6,7,8)



"""


def variableadd(*args):
    print(type(args))
    sum = 0
    for i in args:
        if isinstance(i,list):
            for ele in i:
                sum += ele
        else:
            sum += i

    print(sum)


variableadd([10,20])
variableadd(10,20,30)
"""