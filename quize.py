# 🧡 Friendship Quiz in Python 🧡

score = 0

print("👋 Welcome to the Friendship Quiz!")
print("-----------------------------------")

# Question 1
print("\n1. What is the most important thing in friendship?")
print("a) Money")
print("b) Trust")
print("c) Looks")
answer = input("Enter your answer (a/b/c): ").lower()
if answer == "b":
    print("✅ Correct! Trust is everything in friendship.")
    score += 1
else:
    print("❌ Wrong! Correct answer is b) Trust.")

# Question 2
print("\n2. What do real friends do when you're sad?")
print("a) Ignore you")
print("b) Laugh at you")
print("c) Support you")
answer = input("Enter your answer (a/b/c): ").lower()
if answer == "c":
    print("✅ Correct! True friends always support.")
    score += 1
else:
    print("❌ Wrong! Correct answer is c) Support you.")

# Question 3
print("\n3. What day is celebrated as Friendship Day?")
print("a) First Sunday of August")
print("b) February 14")
print("c) October 2")
answer = input("Enter your answer (a/b/c): ").lower()
if answer == "a":
    print("✅ Correct! Friendship Day is the first Sunday of August.")
    score += 1
else:
    print("❌ Wrong! Correct answer is a) First Sunday of August.")

# Question 4
print("\n4. Which color friendship band is popular?")
print("a) Red")
print("b) Yellow")
print("c) Black")
answer = input("Enter your answer (a/b/c): ").lower()
if answer == "b":
    print("✅ Correct! Yellow is the color of friendship.")
    score += 1
else:
    print("❌ Wrong! Correct answer is b) Yellow.")

# Question 5
print("\n5. What makes a friendship strong?")
print("a) Communication and care")
print("b) Secrets and lies")
print("c) Competition")
answer = input("Enter your answer (a/b/c): ").lower()
if answer == "a":
    print("✅ Correct! Communication and care make it strong.")
    score += 1
else:
    print("❌ Wrong! Correct answer is a) Communication and care.")

# Final Score
print("\n-----------------------------------")
print(f"🎯 Your final friendship score: {score}/5")

if score == 5:
    print("💖 You are a *True Friend*! Awesome!")
elif score >= 3:
    print("😊 Good Friend! Keep your bond strong.")
else:
    print("🤔 You need to learn what real friendship means!")
