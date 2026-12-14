def main():

    # VARIABLES
    name = "MIT"
    age = 30
    salary = 85000.50

    age = 40

    print(age)

    # NUMERIC & ARITHMETICS
    x = 10
    y = 10.5

    print(type(x))
    print(type(y))

    # 运算符号 + - * /
    print(10/2) # /回返回float
    print(10 // 3) # 返回int，这叫floor division
    print(10 % 3) # %返回余数，这叫modulus
    print(2 ** 3) # **返回幂，这叫exponentiation

    #STRINGS
    name = "MIT"
    message = 'Hello, World!'

    #String Concatenation
    first_name = "Ibis"
    last_name = "Liu"
    full_name = first_name + " " + last_name
    message = f"Hello, {first_name} {last_name}" #f-string

    print("Hello " * 3) #output: Hello Hello Hello

    #Escape Characters
    message = "Hello\nWorld!" # \t Tab, \n New Line, \\ Backslash, \' Single Quote, \" Double Quote
    print(message)

    #Raw String
    path = r"C:Users\Users\Lu\nPython"
    print(path)

    #String Length
    print(len(message))

    #INDEX SLICING
    word = "Python"
    print(word[0]) #output: P
    print(word[-1]) #output: n
    print(word[-2]) #output: o
    print(word[:2]) #output: Py
    print(word[1:4]) #output: yth
    print(word[-2:]) #output: on
    print(word[:]) #output: Python
    #不写start，默认从头开始。不写end，默认到结尾。负数表示从后往前数。

    #String is immutable
    #word[0] = "J" #TypeError: 'str' object does not support item assignment
    new_word = "J" + word[1:] #output: Jython 这里创建了一个新的字符串对象，而不是修改原来的字符串对象
    print(new_word)

    #LISTS
    numbers = [1, 2, 3, 4, 5]
    items = [1, "Python", True, 10.5] 
    print(numbers[0])
    print(items[-1])
    print(numbers[1:3]) #output: [2, 3]

    numbers.append(6)
    numbers.remove(2)
    numbers.pop()
    numbers.insert(0, 100) #insert 100 at index 0
    print(len(numbers))

    data = [
        [1, 2, 3],
        [4, 5, 6]
    ]  #List within a list
    print(data[0]) #output: [1, 2, 3]
    print(data[1][2]) #output: 6

    #ASSIGNMENT & MUTABILITY
    rgb = ["Red", "Green", "Blue"]
    rgba = rgb #两个variables指向同一个list object
    rgba.append("Alpha")
    print(rgb) #output: ['Red', 'Green', 'Blue', 'Alpha'] 这里rgb也被修改了，因为它们指向同一个list object

    rgba = rgb[:] #这里创建了一个新的list object，rgba和rgb不再指向同一个list object
    print(rgba) #output: ['Red', 'Green', 'Blue', 'Alpha']

    #只有list\dict\set是mutable，其他都是immutable

    #CONDITIONS & LOOPS

    #While Loop
    count = 0
    while count < 5:
        print(count)
        count += 1

    #If / Else
    age = 25
    if age >= 18:
        print("Adult")
    else:
        print("Minor")

    score = 85
    if score >= 90:
        print("A")
    elif score >= 80:
        print("B")
    elif score >= 70:
        print("C")
    else:
        print("D")

    #FOR LOOP
    numbers = [1, 2, 3, 4, 5]

    for number in numbers:
        print(number)

    #RANGE
    for i in range(5):
        print(i) #output: 0 1 2 3 4

if __name__ == "__main__":
    main()