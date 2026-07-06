'Write a program to remove the duplicates in the list'

main_list = [1, 6, 3, 2, 6, 1]
new_list = []

for number in main_list:
    if number not in new_list:
        new_list.append(number)

print(new_list)