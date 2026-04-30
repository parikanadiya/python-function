def args(a, b=10, *args, e, **kwargs):
    print("a =", a)
    print("b =", b)
    print("c =", b)
    print("args =", args)
    print("e  =", e)
    print("kwargs =", kwargs)

args(1, 2, 3, 4, 5,e = 789, d=788, x=200, y=300)