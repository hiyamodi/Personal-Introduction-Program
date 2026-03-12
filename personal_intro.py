

# --- Section 1: User Input (Day 2) ---
print("--- Welcome to the Introductions Creator! ---")

name = input("Hi there! What's your name? ")
age = input(f"Nice to meet you, {name}! How old are you? ")
hobby = input("That's a great age. What is your favorite hobby? ")
favorite_food = input("Last question: What is your favorite vegetarian dish? ")

# --- Section 2: The Welcome Message (Day 3 & 4) ---
print("\n" + "="*30) # Visual separator
print(f"🌟 Welcome to the community, {name}! 🌟")

# Using f-strings to inject our variables into the message
message = (
    f"It's awesome that you are {age} years old and enjoy {hobby}.\n"
    f"I'll make sure to remember that you love {favorite_food}!"
)

print(message)
print("="*30)