number = 9
flag = 0
for i in range(2,number):
    if number%i==0:
        flag=1
        break
if flag==0:
    print(f"{number} is prime")
else:
    print(f"{number} is not prime")    
    
    
#find prime number between 2 to 100


num = 2

while num <= 100:
    i = 2
    count = 0

    while i < num:
        if num % i == 0:
            count = count + 1
        i = i + 1

    if count == 0:
        print(num)

    num = num + 1