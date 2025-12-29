def oddoccuring(arr):
    res =0
    for element in arr:
        res = res^element
    return res
arr= [0]

n = int(input("enter your array size"))
while(n):
    num= int(input("enter number:"))
    arr.append(num)
    n-=1

print("the odd occuring element is:", oddoccuring(arr))    