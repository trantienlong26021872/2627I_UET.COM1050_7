con=int(input())
chan=int(input())  
for i in range(0, con+1):
    if i*4 +(con-i)*2==chan:
        print(f"so cho la {i}, so ga la {con-i}")
        break
else:
    print("invalid")
