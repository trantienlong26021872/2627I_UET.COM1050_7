n=int(input())
if n!=-1:
    lonnhat=n
    benhat=n
    while True:
        n=int(input())
        if n==-1:
            break
        if n>lonnhat:
            lonnhat=n
        if n<benhat:
            benhat=n
print(lonnhat,benhat)