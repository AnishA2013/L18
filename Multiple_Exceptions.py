try:
    num1, num2 = eval(input("Enter two numbers to divide: "))
    result = num1 / num2
    print("The result of division is", result)

except ZeroDivisionError:
    print("Cannot divide by zero!")

except SyntaxError:
    print("Invalid input! Please enter two numbers separated by a comma like this,   1, 2")

except:
    print("Wrong input")

else:
    print("No exeptions")

finally:
    print("This will execute no matter what!")