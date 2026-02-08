num = int(input("Enter a number: "))
odd_list_1 = [i for i in range(1, num + 1) if i % 2 != 0]
odd_list_2 = [i for i in range(num, 0, -1) if i % 2 != 0]
print("\nOdd numbers (ascending):", odd_list_1)
print("Odd numbers (descending):", odd_list_2)
fruits = ["mangosteen", "banana", "cherry", "mango", "orange"]
capital_fruits = [fruit.capitalize() for fruit in fruits]
print("\nOriginal fruit list:", fruits)
print("new  list:", capital_fruits)