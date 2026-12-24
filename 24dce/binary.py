def binary(arr,t):
    if len(arr)==0:
        return 1
    else:
        start=0
        end=len(arr)-1
        mid=0
        p=-1
        while start<=end:
            mid= (start+end)//2
            if arr[mid]==t:
                p=mid
                return p
                break
            elif arr[mid]<t:
                start=mid+1
            elif arr[mid]>t:
                end=mid-1

arr=[2,4,5,7,8,19,20]
t=int(input())
a=binary(arr,t)
print(a)



        
def leapyear(arr):
     for i in range(0,len(arr)):
         if (arr[i]%4==0 and arr[i]%100!=0)or (arr[i]%400==0):
             print("Leap year")
         else:
             print("not  Leap year")
arr=[2000,2004,1900,2023]
a=leapyear(arr)



 
def smallstring(words):
        b=words[0]
        for i in range(0,len(words)):
             if b>words[i]:
                  b=words[i]
        return b

words = ["zebra", "apple", "apricot", "banana", "app"]
a = smallstring(words)
print(a)