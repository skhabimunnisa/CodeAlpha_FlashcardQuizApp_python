flashcards = [
    {"question": "What is Python?", "answer": "A programming language"},
    {"question": "Capital of France?", "answer": "Paris"},
    {"question": "What is AWS?", "answer": "A cloud platform"}]

def menu():
    print("\nFlashcard Quiz App")
    print("1. Show all flashcards")
    print("2. Add a flashcard")
    print("3. Edit a flashcard")
    print("4. Delete a flashcard")
    print("5. Quiz mode")
    print("6. Exit")
def show_flashcards():
    for i, card in enumerate(flashcards):
        print(f"{i+1}. Q: {card['question']} | A: {card['answer']}")

def add_flashcard():
    q = input("Enter question: ")
    a = input("Enter answer: ")
    flashcards.append({"question": q, "answer": a})
    print("Flashcard added!")

def edit_flashcard():
    show_flashcards()
    choice = int(input("Enter card number to edit: ")) - 1
    if 0 <= choice < len(flashcards):
        q = input("Enter new question: ")
        a = input("Enter new answer: ")
        flashcards[choice] = {"question": q, "answer": a}
        print("Flashcard updated!")
    else:
        print("Invalid choice.")

def delete_flashcard():
    show_flashcards()
    choice = int(input("Enter card number to delete: ")) - 1
    if 0 <= choice < len(flashcards):
        flashcards.pop(choice)
        print("Flashcard deleted!")
    else:
        print("Invalid choice.")
def quiz_mode():
    for card in flashcards:
        print(f"Q: {card['question']}")
        input("Press Enter to see the answer...")
        print(f"A: {card['answer']}\n")
        while True:
            menu()
            choice = input("Choose an option: ")
            if choice == "1":
                show_flashcards()
            elif choice =="2":
                add_flashcard()
            elif choice == "3":
                edit_flashcard()
            elif choice =="4":
                delete_flashcard()
            elif choice =="5":
                quiz_mode()
            elif choice == "6":
                print("Good Bye!")
                break
            else:
                print("Choose correct choice...!")
    
