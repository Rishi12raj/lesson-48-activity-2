def powerof4(n):
    count=0
    if (n & (n-1)==0):
        while(n>1):
            n>>=1
            count+=1

        if count%2==0:
            return 1
        else:
            return 0
        
n=int(input("Enter the number : "))
if(powerof4(n)):
    print(n ," is a power of 4")
else:
    print(n ," is not a power of 4")