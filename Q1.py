numbers = []

while True:
    user_input = input("Enter a number: ")

    try:
        number = float(user_input)
        numbers.append(number)
    except:
        break

if len(numbers) > 0:
    average = sum(numbers) / len(numbers)
    print("Mean average =", average)
else:
    print("No valid numbers were entered.")