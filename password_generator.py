import random
import time

# Given Data
names = ["Ali", "Mustafa"]
years = ["1990"]
football = ["Messi"]
cars = ["Nissan"]
cats = ["Siri"]
sons = ["Ahmed"]
special_chars = ["@", "#", "_", "!", "$"]

all_words = names + years + football + cars + cats + sons
passwords = set()

start_time = time.time()

print("Generating 100,000 passwords... Please wait.")

# Password Generation Logic
while len(passwords) < 100000:
    w1 = random.choice(all_words)
    w2 = random.choice(all_words)
    symbol = random.choice(special_chars)
    num = str(random.randint(0, 9999))
    
    patterns = [
        f"{w1}{w2}", 
        f"{w1}{symbol}{years[0]}", 
        f"{w1}{num}", 
        f"{w1.upper()}{symbol}{num}", 
        f"{w1.lower()}{w2.capitalize()}"
    ]
    passwords.add(random.choice(patterns))

# Save to file
with open("passwords.txt", "w", encoding="utf-8") as f:
    for pw in passwords:
        f.write(pw + "\n")

end_time = time.time()

print(f"Successfully generated {len(passwords)} passwords")
print(f"Saved to: passwords.txt")
print(f"Time elapsed: {end_time - start_time:.2f} seconds")