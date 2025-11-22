print("Welcome to your chatbot")
print("Answer the questions by typing a, b, c or d")
score = 0

questions = [
    {
        "Question": "1. What color is the sky on a clear day?",
        "A": "Green",
        "B": "Blue",
        "C": "Red",
        "D": "Yellow",
        "Answer": "b"
    },
    {
        "Question": "2. How many days are in a week?",
        "A": "5",
        "B": "6",
        "C": "7",
        "D": "8",
        "Answer": "c"
    },
    {
        "Question": "3. Who wrote Romeo and Juliet?",
        "A": "Charles Dickens",
        "B": "William Shakespeare",
        "C": "Mark Twain",
        "D": "Jane Austen",
        "Answer": "b"
    },
    {
        "Question": "4. Which animal is the largest?",
        "A": "Mouse",
        "B": "Elephant",
        "C": "Rabbit",
        "D": "Cat",
        "Answer": "b"
    },
    {
        "Question": "5. How many wheels does a bicycle have?",
        "A": "1",
        "B": "2",
        "C": "3",
        "D": "4",
        "Answer": "b"
    },
    {
        "Question": "6. What do you wear on your head?",
        "A": "Socks",
        "B": "Hat",
        "C": "Gloves",
        "D": "Belt",
        "Answer": "b"
    },
    {
        "Question": "7. Which animal lives in the ocean and has eight arms?",
        "A": "Shark",
        "B": "Octopus",
        "C": "Whale",
        "D": "Dolphin",
        "Answer": "b"
    },
    {
        "Question": "8. Where do fish live?",
        "A": "Sky",
        "B": "Water",
        "C": "Desert",
        "D": "Forest",
        "Answer": "b"
    },
    {
        "Question": "9. What shape is a ball?",
        "A": "Square",
        "B": "Circle",
        "C": "Triangle",
        "D": "Rectangle",
        "Answer": "b"
    },
    {
        "Question": "10. What shines in the sky during the day?",
        "A": "Moon",
        "B": "Stars",
        "C": "Sun",
        "D": "Clouds",
        "Answer": "c"
    }
]
for q in questions:
    print("\n" + q["Question"])
    print("A.", q["A"])
    print("B.", q["B"])
    print("C.", q["C"])
    print("D.", q["D"])

    user_answer = input("Your answer: ").lower()

    if user_answer == q["Answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is", q["Answer"].upper())

print("\nYour final score is:", score, "out of", len(questions))
