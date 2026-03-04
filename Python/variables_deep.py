# x = 500
# print(id(x))
# x = x + 1
# y = x + 2
# print(id(x))---> demonstrate the immutability of integers by showing that the id of the variable changes when its value is modified
# print(id(y))


# a = [10, 20]
# b = a                
# b.append(30)
# print(a)---> demonstrate the mutability of lists by showing that modifying one variable also modifies the other variable that references the same list


# c = [10, 20]
# d = c.copy()           
# d.append(99)
# print(c)               
# print(d)---> demonstrate how to create a copy of a list using the copy() method and show that modifying the copied list does not affect the original list


# p = 256
# q = 256
# print(p is q)---> demonstrate the concept of interning in Python by showing that small integers are cached and have the same id, while larger integers may not be cached and have different ids

# r = 257
# s = 257
# print(r is s)--> we getting true in vscode but we getting false in command line because vscode taking the same memory location for r and s and in commandline python is not taking the same memory location for r and s because they are larger than 256 and not cached.

# student_roll_number = 221
# max_attempts_allowed = 3
# IS_LOGGED_IN = True     ---> demonstrate the use of different types of variables (integer, boolean) and print their values to the console
# print(student_roll_number, max_attempts_allowed, IS_LOGGED_IN)

# print(5 == 5.0)        
# print(5 is 5.0) ---> demonstrate the difference between equality (==) and identity (is) by comparing an integer and a float with the same value and showing that they are equal but not identical due to different types.

# print(0.1 + 0.2)       --> demonstrate the issue of floating-point precision in Python by showing that the sum of 0.1 and 0.2 does not exactly equal 0.3 due to how floating-point numbers are represented in memory.
# print(0.1 + 0.2 == 0.3)


# age = 25
# # print("Age is " + age)      # TypeError!
# print("Age is " + str(age))   # Correct
# print(f"Age is {age}")        # Best (f-string – Python 3.6+)


# print(bool(0))       
# print(bool(1))      
# print(bool(""))     
# print(bool(" "))-----> demonstrate the truthiness and falsiness of different values in Python by showing that 0 and an empty string are considered false, while 1 and a non-empty string are considered true when converted to boolean.

# def do_nothing():
#     pass
# result = do_nothing()
# print(result)          
# print(result is None)


# values = [0, 0.0, "", [], None, "hello", 42, [1]]
# for v in values:
#     print(f"{v!r:>8} → {bool(v)}")---> demonstrate the truthiness and falsiness of different values in Python by iterating through a list of various values and printing their boolean representation using the bool() function. The !r in the f-string ensures that the value is represented in a way that shows its type (e.g., empty string as ''), and the >8 formats the output to be right-aligned with a width of 8 characters for better readability.

# x=3.14
# y=3.14
# print(x is y)--> demonstrate the issue of floating-point precision in Python by showing that two variables assigned the same floating-point literal may not be identical due to how floating-point numbers are represented in memory, and that using the 'is' operator to compare them may yield unexpected results due to identity comparison rather than value comparison.


# x=3.14
# y=3.14
# print(x + y is 6.28)--> demonstrate the issue of floating-point precision in Python by showing that the sum of two floating-point numbers may not exactly equal the expected result due to how floating-point numbers are represented in memory, and that using the 'is' operator to compare the result with a literal value may yield unexpected results due to identity comparison rather than value comparison.

# name1 = "interview"
# name2 = "interview"
# print("Strings same object?", name1 is name2) ---> it is true because it has only one word#  

# long_str1 = "this is a very long string for testing interning behavior"
# long_str2 = "this is a very long string for testing interning behavior"
# print("Long strings same object?", long_str1 is long_str2)---> it is false because it has long sentance we cannot use is 


# print(10 // 3)     # 3
# print(-10 // 3)    # -4   ← not -3! (because -3.333 → floor to -4)
# print(10 // -3)    # -4   ← -3.333 → -4
# print(-10 // -3)

# print(10 % 3)     # 1
# print(-10 % 3)    # 2     ← because -10 = 3*(-4) + 2
# print(10 % -3)    # -2    ← 10 = (-3)*(-4) + (-2)
# print(-10 % -3)   # -1

# print(2 ** 3 ** 2)     # 512   ← right-associative: 2 ** (3 ** 2) = 2 ** 9
# print((2 ** 3) ** 2)   # 64    ← left if parentheses

# print(17 + 5)
# print(17 - 5)
# print(17 * 5)
# print(17 / 5)
# print(17 // 5)
# print(17 % 5)
# print(2 ** 4)

# print(type(17 / 5))
# print(type(17 // 5))
# print(type(17.0 // 5))

# print(-17 // 5)      
# print(17 // -5)      
# print(-17 % 5)       
# print(17 % -5)

# print(2 ** 3 ** 2)          
# print(5 + 4 * 3 // 2)
# print( -2 ** 2 + 5 )

# print(10 + 3.5)             
# print(8 ** (1/3))

# items = ["pen", "book", "bag"] 
# items.insert(1, "scale") 
# items.pop(2) 
# print(items)


# employees = {
#     "Ravi": "Present",
#     "Sita": "Absent",
#     "Arjun": "Present",
#     "Meena": "Absent",
#     "Kiran": "Present"
# }

# print("Present Employees:")--> iterate through the employees dictionary and print the names of employees who are marked as "Present" using a

# for name, status in employees.items():
#     if status == "Present":
#         print(name)

# print(10 and 20 and 30)      
# print(10 and 0 and 30)       
# print(0 or 20 or 30)    ----> demonstrate the short-circuit behavior of the 'and' and 'or' logical operators in Python by showing that 'and' returns the first falsy value or the last value if all are truthy, while 'or' returns the first truthy value or the last value if all are falsy.
# print("" or [] or "default")

# print( [] or "fallback" )    
# print( "value" and None )    
# print( not 0 or not "" )

# comparesion operators

# print("apple" < "banana")   # True   ← 'a' < 'b'
# print("apple" < "apricot")  # True   ← common prefix same, then 'p' vs 'r'
# print("Apple" < "apple")    # True   ← 'A' (65) < 'a' (97)  ← uppercase before lowercase
# print("abc" < "abd")        # True
# print("abc" < "ab")         # False  ← "abc" is longer, but prefix match → longer is greater
# print("abc" < "abc")        # False  ← equal

# print(0.1 + 0.2 == 0.3)          
# print(abs(0.1 + 0.2 - 0.3) < 1e-10)---> demonstrate the issue of floating-point precision in Python by showing that the sum of 0.1 and 0.2 does not exactly equal 0.3 due to how floating-point numbers are represented in memory, and that using a tolerance check (e.g., abs(a - b) < epsilon) is a more reliable way to compare floating-point values for equality.

# print(int("101", 2))      # 5      ← binary
# print(int("FF", 16))      # 255    ← hexadecimal
# print(int("777", 8))


# print("Hello World 123!".upper())  
# print("HELLO WORLD 123!".lower())---> demonstrate the use of string methods in Python by showing how to convert a string to uppercase and lowercase using the upper() and lower() methods, respectively.

# s = "   Hello World   \n\t  "
# print(s.strip())          # "Hello World"          ← removes leading/trailing whitespace
# print(s.lstrip())         # "Hello World   \n\t  "  ← left only
# print(s.rstrip())         # "   Hello World"       ← right only

# print("***python***".strip("*"))---> demonstrate the use of the strip() method in Python by showing how to remove specific characters (e.g., asterisks) from the beginning and end of a string using the strip() method with an argument.

# print("python is fun".split())          # ['python', 'is', 'fun']     ← default: any whitespace
# print("one,two,three".split(","))       # ['one', 'two', 'three']
# print("a  b   c".split())               # ['a', 'b', 'c']

# print("a b c d".split(" ", 2))          # ['a', 'b', 'c d']---> demonstrate the use of the split() method in Python by showing how to split a string into a list of substrings based on a specified delimiter (e.g., space, comma) and how to limit the number of splits using the maxsplit parameter.

# words = ["python", "is", "awesome"]
# print(" ".join(words))          # python is awesome
# print("-".join(["2025", "12", "31"]))  # 2025-12-31
# print(",".join(["a", "b", "c"]))       # a,b,c

# print("".join(["h","i"]))       # hi
# print("x".join([]))             # "" (empty string)

# print("hello world hello".replace("hello", "hi"))          # hi world hi
# print("banana".replace("a", "x", 2))                       # bxnxna     ← only first 2
# print("mississippi".replace("iss", "x"))                   # mxsxippi   ← non-overlapping


# print("hello world".find("world"))     # 6
# print("hello world".find("xyz"))       # -1
# print("banana".find("ana"))            # 1  ----> demonstrate the use of the find() method in Python by showing how to search for a substring within a string and return the index of its first occurrence, or -1 if the substring is not found. Also, show that find() returns the index of the first occurrence even if there are multiple occurrences of the substring.

# print("mississippi".count("i"))     # 4
# print("mississippi".count("iss"))   # 2     ← non-overlapping
# print("aaa".count("aa"))            # 1     ← non-overlapping!

# print("python.py".endswith(".py"))          # True
# print("http://site.com".startswith("http")) # True
# print("Python".startswith(("Py", "Ja")))    # True – accepts tuple
# print("PYTHON".startswith("py"))

# dirty = "   Saivasanth   , Roll: 221   "
# clean = dirty.strip().upper()
# print(clean)

# data = "apple, banana , cherry, date"
# fruits = data.split(",")
# clean_fruits = [f.strip() for f in fruits]
# result = " | ".join(clean_fruits)
# print(result)

# text = "python is fun, python is easy, python is best"
# print(text.replace("python", "Java", 2))
# print(text.count("python"))

# filename = "report_final_v2.pdf"
# print(filename.endswith(".pdf"))
# print(filename.startswith("report"))
# print(filename.find("v2"))

# print("aaa".count("aa"))

# pi = 3.1415926535
# print(f"{pi:.2f}")          # 3.14
# print(f"{pi:.4f}")         # 3.1416 ---> demonstrate the use of f-strings in Python by showing how to format a floating-point number to a specific number of decimal places using the format specifier (e.g., .2f for 2 decimal places) within an f-string.


# price = 1499.99
# print(f"₹{price:,.2f}")     # ₹1,499.99   ← thousand separator

# num = 42
# print(f"{num:05d}")         # 00042       ← zero padding
# print(f"{num:>10}")         #        42   ← right align
# print(f"{num:<10}")         # 42          ← left align
# print(f"{num:^10}")         #    42      ← center

# name = "Saivasanth" -----> demonstrate the use of string formatting in Python by showing how to insert variables into a string using the format() method and f-strings, and how to format the output in a readable way.
# print("Hello, {}!".format(name))                # Hello, Saivasanth!
# print("Hello, {0}! You are {1} years old.".format(name, 25))  # Hello, Saivasanth! You are 25 years old.

# name = "Saivasanth"
# age = 25
# cgpa = 8.75
# salary = 450000

# # 1. Convert all these to f-strings
# print("Name:", name, "Age:", age, "CGPA:", cgpa)
# print("Expected salary: ₹" + str(salary))

# # 2. Use format specifiers
# print(f"CGPA rounded: {cgpa:.1f}")
# print(f"Salary with comma: {salary:,}")
# print(f"Age padded: {age:03d}")

# # 3. Debugging style (Python 3.8+)
# print(f"{name = }")
# print(f"{age = }, {cgpa = }")

# # 4. Mixed expressions
# print(f"In 5 years: {age + 5} years old, CGPA still {cgpa:.2f}")

# # 5. .format() version of above (for comparison)
# print("Name: {}, Age: {}, CGPA: {:.1f}".format(name, age, cgpa))

# # 6. Alignment
# print(f"{'Left':<10} | {'Center':^10} | {'Right':>10}")


# Lists• Creation, indexing (positive/negative), slicing

# a = [[1,2]] * 4
# print("Bad repeat:", a)
# a[0][0] = 99
# print("After change:", a)          # all changed!

# b = [[1,2] for _ in range(4)]
# b[0][0] = 99
# print("Good repeat:", b)


# colors = ["red", "green", "blue", "yellow", "purple"]
# print(colors[0], colors[-1], colors[-3])
# print(colors[1:4])      # ['green', 'blue', 'yellow']
# print(colors[:3])       # ['red', 'green', 'blue']
# print(colors[2:])       # ['blue', 'yellow', 'purple']
# print(colors[::2])      # ['red', 'blue', 'purple']
# print(colors[::-1])     # ['purple', 'yellow', 'blue', 'green', 'red']
# print(colors[2::-1])      # ['blue', 'green', 'red']  <-- start at index 2, go backwards to the beginning
# print(colors[-1:1:-1])    # ['purple', 'yellow', 'blue']  <-- start at last index, go backwards to index 2 (exclusive)  

# nums = [0,1,2,3,4,5,6]
# nums[2:5] = [99, 100]
# print(nums)

# input_str = "10 20 30 40 50"
# numbers = [int(x) for x in input_str.split()]
# print("Last two:", numbers[-2:])
# print("Reversed:", numbers[::-1])

# list methods

# Predict every print BEFORE running!

# lst = [5, 15, 25, 10, 15, 20]

# # 1
# lst.append([30, 40])
# print("After append list:", lst)

# # 2
# lst.extend([50, 60])
# print("After extend:", lst)

# # 3
# lst.insert(1, 999)
# print("After insert at 1:", lst)

# # 4
# lst.remove(15)
# print("After remove first 15:", lst)

# # 5
# removed = lst.pop(2)
# print("Popped:", removed, " → list now:", lst)

# # 6
# lst.clear()
# print("After clear:", lst)

# # Reset for next part
# lst = [7, 2, 8, 2, 5, 2, 9]

# # 7
# print("First 2 at:", lst.index(2))
# print("Second 2 at:", lst.index(2, 3))

# # 8
# print("Count of 2:", lst.count(2))

# # 9
# lst.sort()
# print("Sorted ascending:", lst)

# lst.sort(reverse=True)
# print("Sorted descending:", lst)

# # 10
# lst.reverse()
# print("After reverse:", lst)


for i in range(1,6):
    for j in range(20,25):
        print(i + j)