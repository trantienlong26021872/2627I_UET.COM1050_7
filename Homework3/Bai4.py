h=int(input())
a=" "
if h==1:
    print("*")
elif h>1:
    print((h-1)*a+"*")
    for i in range(2,h):
        print((h-i)*a+"*"+(2*(i-2)+1)*a+"*")
    print((2*h-1)*"*")
