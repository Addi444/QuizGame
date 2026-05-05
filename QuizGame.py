score = 0

answer = input("Question 1: What color is the sky on a clear day? ").lower()

if answer == "blue":
    print("Correct!")
    score = score + 1
else:
    print("Incorrect.")

answer = input("Question 2: What animal says meow? ").lower()

if answer == "cat":
    print("Correct!")
    score = score + 1
else:
    print("Incorrect.")

answer = input("Question 3: How many days are in a week? ").lower()

if answer == "7" or answer == "seven":
    print("Correct!")
    score = score + 1
else:
    print("Incorrect.")

print("Your final score is", score, "out of 3.")
