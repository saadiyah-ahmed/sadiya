num=int(input("enter the number:"))
sum_v=0
for i in range(1,num):
    if(num%i==0):
        sum_v=sum_v+i
        if(sum_v==num):
            print("the entered number is a perfect number")
    else:
        print("number not perfect number")
                

