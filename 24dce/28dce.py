n=int(input())
m=int(input())
o=int(input())
gcd=0
if n<m and n<o:
    gcd=n
elif m<n and m<o:
    gcd=m
else:
    gcd=o
for i in range(1,gcd+1):
    if i%n==0 and i%m==0 and i%o==0:
        gcd=i
print(gcd)





target = int(input())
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
            break
        elif arr[mid] < target:
            low = mid + 1
            elif arr[mid] > target:
            high = mid - 1
    return "comparisons:",c
    return "position:",res

x=Binarysearch([10,15,28,29,30,31,34,39,41,50,90],target)
print(x)





def cart(arr):
    total = 0
    for i in range(len(arr)):
        name = arr[i].split()[0]
        qty = int(arr[i].split()[1])
        
        if name == "M":
            total = total + qty * 500
            
        elif name == "J":
            total = total + qty * 300
            
        elif name == "T":
            total = total + qty * 1500
        
        elif name == "P":
            total = total + qty * 10
            
    return total



result = cart(["M 6", "J 3", "T 7"])
print("Total Price:", result, "INR")