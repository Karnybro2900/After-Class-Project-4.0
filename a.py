n=int(input("Enter a number : "))
m=n
if n==0:
    print(m,"is not power of 8")
else:
    while n%8==0:
        n=n/8
    if n==1:
        print(m,"is power of 8")
    else:
        print(m,"is not power of 8")
