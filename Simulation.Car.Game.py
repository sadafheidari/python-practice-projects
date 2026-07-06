"Car Game , the car engine simulation"

user_command = ""
is_started = False



while True:
    user_command = input("Enter your command: ").lower()
    if user_command == "start" :
        if is_started :
           print(" Attention! car is already started!")
        else:
            is_started= True
            print(" car is starting")
    elif user_command == "stop" :
        if  not is_started :
            print(" Attention! car is already stopped!")
        else:
            is_started = False
            print(" car is stopping")
    elif user_command == "help" :
        print("""
Start: the Engine is started working
Stop: the Engine is stopped working
Exit: Game is stopped!
        """)
    elif user_command == "exit" :
        print(" You have stopped the Game!")
        break
    else:
        print(" Ooops! your command is not defined, try again!")