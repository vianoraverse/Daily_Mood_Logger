log_again = "yes"
while log_again.lower() == "yes":

    print("╭──────────.★..──────────╮")
    print("  Daily Mood Logger • 🪷  ")
    print("╰─..★.───────────────────╯")
    print("")

    print("───── ⋆⋅ ☾⋅⋆ ─────")
    print("  Mood Menu • 🍃  ")
    print("───── ⋆⋅ ☾⋅⋆ ─────")
    print("1 - Bad 😞")
    print("2 - Meh 😐")
    print("3 - Okay 🙂")
    print("4 - Good 😊")
    print("5 - Great 😄")
    print("")

    while True:
        raw_input = (input("Select your mood for today (1-5): "))
        print("")

        if not raw_input.isdigit():
            print("Invalid input. Please enter a number between 1 and 5.")
            print("")
            continue

        mood_choice = int(raw_input)

        if mood_choice < 1 or mood_choice > 5:
            print("Please select a number between 1 - 5.")
            print("")
            continue
        break

    if mood_choice == 1:
        mood = "Bad 😞"
        print("You selected: Bad 😞")
        print("Remember, it's okay to have bad days. Take care of yourself!")
        print("")
    elif mood_choice == 2:
        mood = "Meh 😐"
        print("You selected: Meh 😐")
        print("It's a neutral day. Maybe try to do something you enjoy!")
        print("")
    elif mood_choice == 3:
        mood = "Okay 🙂"
        print("You selected: Okay 🙂")
        print("An okay day! Keep going, better days are ahead.")
        print("")
    elif mood_choice == 4:
        mood = "Good 😊"
        print("You selected: Good 😊")
        print("Great to hear you're feeling good! Keep up the positive vibes.")
        print("")
    elif mood_choice == 5:
        mood = "Great 😄"
        print("You selected: Great 😄")
        print("Awesome! Enjoy your great day to the fullest!")
        print("")
    
    log_again = input("Would you like to log another mood? (yes/no): ")
    while log_again.lower() != "yes" and log_again.lower() != "no":
        print("Please answer with 'yes' or 'no'.")
        log_again = input("Would you like to log another mood? (yes/no): ")

print("Thank you for using Daily Mood Logger! Goodbye! 👋")
