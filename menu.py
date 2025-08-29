while True:
    print("\n--- Menu ---")
    print("1. Play game")
    print("2. View scores")
    print("3. Quit")

    choice = input("Choose an option (1-3): ")

    if choice == '1':
        print("Game started!")
    elif choice == '2':
        print("Showing scores...")
    elif choice == '3':
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")