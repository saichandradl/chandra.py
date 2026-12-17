def big(x,y,z):
    if x>y and x>z:
        return x
    elif y>3:
        return y
    else:
        return z
a=int(input("enter a"))
b=int(input("enter b"))
c=int(input("enter c"))
res=big(a,b,c)
print("big=",res)
