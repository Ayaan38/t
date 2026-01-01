def checkIfsame(number1, number2):
    if ((number1 ^ number2)):
        print("Numbers are not equal")
    else:
        print("Numbers are equal")
number1 = int(input("Enter first number to compare"))
number2 = int(input("Enter 2nd number to compare"))
checkIfsame(number1, number2)

def oddoccurring(arr):
    res = 0
    for element in arr:
        res = res ^ element
    return res
arr = []
n = int(input("Enter array size "))
while(n):
    num = int(input("Enter number: "))
    arr.append(num)
    n-=1

def findtwooddnumbers(arr, size):
    xor_result = 0
    for num in arr:
        xor_result ^= num
    set_bit = xor_result & -xor_result
    num1 = 0
    num2 = 0
    for num in arr:
        if num & set_bit:
            num1 ^= num
        else:
            num2 ^= num
    print("The two odd-occuring numbers are:", num1, "and", num2)
size = int(input("Enter size of the array: "))
array =[]
print("Enter the elements of the array:")
for _ in range(size):
    element = int(input())
    array.append(element)
findtwooddnumbers(array, size)
