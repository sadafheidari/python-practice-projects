" build your desired shape by employing loop"


"********* first solution:********** "
"""
numbers=[13,17,19,17,13]

for number in numbers:
    print( "@" * number )
"""

"********* second solution,  inner loop **********:"

numbers=[13,17,19,17,13]
for number in numbers:
    output = ""
    for count in range(number):
        output += '@'
    print(output)

