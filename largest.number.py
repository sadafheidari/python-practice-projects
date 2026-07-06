#write a program to find the largest number in a list with loop


numbers= [1,50,963,1548,36458,12457,96589,3224,25,65,14,236,985,78,41,25365,22256,3522,68]
maximum = numbers[0]
for i in numbers:
    if i>maximum:
        maximum =i
print(maximum)