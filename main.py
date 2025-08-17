def find_lcm(x, y):   
    if x == 0 or y == 0:
        return 0  
    if x > y:
        greater = x
    else:
        greater = y
    while True:
        if (greater % x == 0) and (greater % y == 0):
            lcm = greater
            break
        greater += 1
    return lcm
num1 = int(input("Enter the greater number:"))
num2 = int(input("Enter the smaller number: "))
result = find_lcm(num1, num2)
print(f"The LCM of {num1} and {num2} is {result}")