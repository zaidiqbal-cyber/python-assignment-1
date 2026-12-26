#Take a password as input. Print Strong if it is at least 8 
#characters long and has at least one uppercase letter, one lowercase letter and one 
#igit; otherwise print Weak with the reason.
#Input: hello123
#output: Weak: no uppercase letter
password=str(input())
lower=False
upper=False
digit=False

for i in password:
    if i in "abcdefghijkimnopqrstuvwxyz":
        lower=True
    elif i in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        upper=True
    elif i in "0123456789":
        digit=True
        if len(password)<8:
            print("insufficient lenght")
        elif not upper:
            print(password,'weak:no uppercase letter')
        elif not lower:
            print(password,'weak:no lowercase letter')
        elif not digit:
            print(password,'weak:no digit')
        else:
         print('password is strong')  

     