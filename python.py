num1 = float(input('Enter the first number: '))
num2 = float(input('Enter the second number: '))
operation = input('Enter the operation (+ - * %)')
if operation == '+':
	printresult = num1 + num2
elif operation == '-':
	printresult = num1 - num2
elif operation == '*':
	printresult = num1 * num2
elif operation == '%':
	printresult = num1 % num2
else:
	printresult = 'Invalid operation'
print(printresult)