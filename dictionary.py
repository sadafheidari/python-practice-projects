#write a program which translate your phone number to words


dictionary= {
    '1' : 'one ',
    '2' : 'two ',
    '3' : 'three ',
    '4': 'four ',
    '5' : 'five ',
    '6' : 'six ',
    '7' : 'seven ',
    '8' : 'eight ',
    '9' : 'nine ',
    '0' : 'zero '
}

your_number= input("Enter your phone number: ")
output = ""

for letter in your_number:
    output += dictionary.get(letter, "!")

print(f' your phone number in words : {output}')

