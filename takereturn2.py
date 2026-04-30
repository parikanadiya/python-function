#program to check whether a person can vote or not
#takes something & retun something

def checkvote(age):
    if age >= 18:
        return True
    else:
        return False
    
age = int(input("Enter your age : "))
ans = checkvote(age)
if ans:
    print("yes you can vote !!")


#provide needed arguments while calling the functions