countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

#Explain the difference between map, filter, and reduce.
print("=== Differences ===")
print("""map    → transforms every element → returns same length iterable
filter → keeps only elements that satisfy condition → length ≤ original
reduce → combines all elements into single value (must import from functools)""")

#Explain the difference between higher order function, closure and decorator
print("\n=== Concepts ===")
print("""Higher-order function → function that takes/returns another function (map, filter, reduce are examples)
Closure              → inner function that remembers variables from outer scope even after outer function finishes
Decorator            → special higher-order function that adds functionality to another function (@syntax)""")

#Define a call function before map, filter or reduce, see examples.
def square(x):
    return x ** 2

#Use for loop to print each country in the countries list.
for country in countries:
    print(country)

#Use for to print each name in the names list.
for name in names:
    print(name)

#Use for to print each number in the numbers list.
for num in numbers:
    print(num)
