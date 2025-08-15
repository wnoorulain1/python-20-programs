
# 1
for num in range(1500, 2701):
    if num % 7 == 0 and num % 5 == 0:
        print(num, end=" ")
print()

# 2
for i in range(7):
    if i == 3 or i == 6:
        continue
    print(i, end=" ")
print()

# 3
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

# 4
x = int(input("x: "))
y = int(input("y: "))
z = int(input("z: "))
if x == y == z:
    print("Equilateral triangle")
elif x == y or y == z or z == x:
    print("Isosceles triangle")
else:
    print("Scalene triangle")

# 5
total = count = 0
while True:
    n = int(input("Enter number (0 to stop): "))
    if n == 0:
        break
    total += n
    count += 1
if count > 0:
    print("Sum:", total)
    print("Average:", total / count)

# 6
for i in range(1, 10):
    print(str(i) * i)

# 7
lst = [12, 45, 67, 23, 89, 30, 31]
count = sum(1 for x in lst if x > 30)
print("Count greater than 30:", count)

# 8
length = int(input("Length: "))
breadth = int(input("Breadth: "))
print("Square" if length == breadth else "Not Square")

# 9
quantity = int(input("Quantity: "))
cost = quantity * 100
if cost > 1000:
    cost *= 0.9
print("Total cost:", cost)

# 10
salary = float(input("Salary: "))
years = int(input("Years of service: "))
if years > 5:
    print("Bonus:", salary * 0.05)
else:
    print("No Bonus")

# 11
marks = int(input("Marks: "))
if marks < 25:
    grade = 'F'
elif marks < 45:
    grade = 'E'
elif marks < 50:
    grade = 'D'
elif marks < 60:
    grade = 'C'
elif marks < 80:
    grade = 'B'
else:
    grade = 'A'
print("Grade:", grade)

# 12
classes_held = int(input("Classes held: "))
classes_attended = int(input("Classes attended: "))
attendance = (classes_attended / classes_held) * 100
print("Attendance:", attendance)
print("Allowed" if attendance >= 75 else "Not Allowed")

# 13
total = 0
for _ in range(10):
    total += int(input("Enter number: "))
print("Average:", total / 10)

# 14
for num in [24, 50, 29]:
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")
    print()

# 15
nums = []
while True:
    val = input("Enter number (q to quit): ")
    if val.lower() == 'q':
        break
    nums.append(int(val))
if nums:
    product = 1
    for n in nums:
        product *= n
    print("Average:", sum(nums) / len(nums))
    print("Product:", product)

# 16
lst = input("Enter list elements separated by space: ").split()
to_delete = input("Enter element to delete: ")
if to_delete in lst:
    lst.remove(to_delete)
for item in lst:
    print(item, end=" ")

# 17
evens = [x for x in range(1, 101) if x % 2 == 0]
odds = [x for x in range(1, 101) if x % 2 != 0]
primes = []
for num in range(2, 101):
    if all(num % i != 0 for i in range(2, int(num**0.5) + 1)):
        primes.append(num)
print("Evens:", evens)
print("Odds:", odds)
print("Primes:", primes)

# 18
lists_by_divisor = {}
for d in [4, 6, 8, 10, 3, 5, 7, 9]:
    lists_by_divisor[d] = [n for n in evens + odds if n % d == 0]
print(lists_by_divisor)

# 19
mixed_list = [1, 2.5, 'hello', 3, 'world', 4.8]
ints = [x for x in mixed_list if isinstance(x, int)]
floats = [x for x in mixed_list if isinstance(x, float)]
strings = [x for x in mixed_list if isinstance(x, str)]
print("Integers:", ints)
print("Floats:", floats)
print("Strings:", strings)

# 20
nums = [1, 2, 3, 4, 5]
squares = [x**2 for x in nums]
print("Squares:", squares)
