def big(arr,a,b):
    c=0
    for i in range(0,len(arr)):
        if a<arr[i] and arr[i]<b:
            c=c+arr[i]

    return c

a=int(input())
b=int(input())
arr= [4, 1, 4, 8, 2, 4, 10, 1]
print(big(arr,a,b))



 
def Binarysearch(arr,target):
    low = 0
    high = len(arr) - 1
    res = -1
    c = 0
    
    while low <= high:
        
        mid = (low + high) // 2
        c=c+1
        
        if arr[mid] == target:
            res = mid
            return "position:",res,"comparisons:",c
            break
        elif arr[mid] > target:
            low = mid + 1
        elif arr[mid] < target:
            high = mid - 1
     

arr = [70, 60, 50, 40, 30, 20, 10]
target = 50
x=Binarysearch(arr,target)
print(x)



def eb(arr):
    total=0
    for i in range(0,len(arr)):
        if arr[i]<=100:
            total+=100*8
        elif arr[i]>100 and arr[i]<=300:
            total+=(100*8)+((arr[i]-100)*12)
        elif arr[i]>300:
            total+=(100*8)+(200*12)+((arr[i]-300)*15)

    return total
arr= [350, 150, 100]
x=eb(arr)
print(x)




