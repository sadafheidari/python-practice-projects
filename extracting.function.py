#extract the code written for returning emojis

def emoji_convertor(message):
    words_of_message = message.split(" ")

    dictionary = {
        "):": "😒",
        ":)": "😊",
        ":*": "😘"
    }

    output = ""
    for word in words_of_message:
        output += dictionary.get(word, word) + " "
    return output

message = input(" enter tour text : ")
print(emoji_convertor(message))