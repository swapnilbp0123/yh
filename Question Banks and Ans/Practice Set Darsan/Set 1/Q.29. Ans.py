# Python | Sum of digits in number

num = int(input("Enter any 4 digit number: "))
sum = 0
f = num//1000
s = (num%1000)//100
t = (num%100)//10
l = (num%10)

sum = f + s + t + l
print(sum)