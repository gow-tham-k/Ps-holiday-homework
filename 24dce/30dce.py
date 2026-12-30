def vowels(a):
    c=0
    for i in range(0,len(a)):
        if a[i]=="a" or a[i]=="e" or a[i]=="i" or a[i]=="o" or a[i]=="u":
            c+=1
    return c 

a=input()
b=vowels(a)
print(b)




def prime(num):
    x=0
    for i in range(1,num+1):
        if num%i==0:
            x+=1

    if x==2:
        return "prime number"
    else:
        return"not prime number"

num=int(input())
y=prime(num)
prime(y)


def counp(arr):
    n=arr[0]
    o=0
    for i in range(0,len(arr)):
        if n<arr[i]:
            n=arr[i]
    for i in range(0,len(arr)):
        if n==arr[i]:
            o+=1
    return n,o
arr=[1,2,3,4,4,5,5,5]
p=counp(arr)
print(p)