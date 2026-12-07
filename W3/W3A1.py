a,b= map(float, input().split())
if a!=0:
    x=-b/a
    print(f'{x:.2f}')
elif a==0 and b==0:
    print("Vo so nghiem")
elif a==0 and b!=0:
    print("Vo nghiem")
    