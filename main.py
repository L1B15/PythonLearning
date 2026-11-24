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

    #Index Slicing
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
    word[0] = "J" #TypeError: 'str' object does not support item assignment
    new_word = "J" + word[1:] #output: Jython 这里创建了一个新的字符串对象，而不是修改原来的字符串对象
    print(new_word)



if __name__ == "__main__":
    main()