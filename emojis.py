#use dictionary to return emojis in the input text


message = input(" enter tour text : ")
words_of_message = message.split(" ")

dictionary = {
    "):": "😒",
    ":)": "😊",
    ":*": "😘"
}

output = ""
for word in words_of_message:
    output += dictionary.get(word, word) + " "
print(output)