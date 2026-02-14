#Use for loop to iterate from 0 to 100 and print the sum of all numbers.
print()
sum_all = 0
for i in range(101):
    sum_all += i 

print("The sum of all numbers is", sum_all)

#Use for loop to iterate from 0 to 100 and print the sum of all evens and the sum of all odds.
print()
sum_evens = 0
sum_odds = 0

for i in range(101):
    if i % 2 == 0:
        sum_evens += i
    else:
        sum_odds += i

print(f"The sum of all evens is {sum_evens}. And the sum of all odds is {sum_odds}.")


# Even numbers only
sum_evens = 0
for i in range(0, 101, 2):
    sum_evens += i

# Odd numbers only
sum_odds = 0
for i in range(1, 101, 2):
    sum_odds += i

print("The sum of all evens is", sum_evens)
print("The sum of all odds is", sum_odds)