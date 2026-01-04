import random

subjects = [
    "Sharukh Khan",
    "Prime Minister",
    "Group Of Monkeys",
    "An Auto Rikshaw Driver",       
    "A truck",       
    "Virat Kohli"
]

actions = [
    "launches missile at",
    "eats",
    "declares war on",
    "dances with",
    "celebrates",
    "cancels"
]

objects = [
    "in Mumbai Local Trains",
    "at Red Fort",
    "a plate of samosa",
    "inside parliament",
    "during IPL matches",
    "at Ganga Ghat",
    "at India Gate"
]

headlines = []

while True:
    user_custom = input("Dou You want to add Custom Subject(Yes/No): ").strip()
    if user_custom == "yes":
        subject = input("Enter The Subject:")
    elif user_custom == "no":
        subject = random.choice(subjects)
    else:
        print("Invalid input. Using random subject.")
        subject = random.choice(subjects)
    
    action = random.choice(actions)
    obj = random.choice(objects)

    headline = f"Breaking News: {subject} {action} {obj}"
    print("\n" + headline)
    headlines.append(headline)

    user_input = input("Do you want to generate more news? (yes/no): ").strip().lower()
    
    if user_input == "no":
        save = input("Do you want to save the headlines to a file? (yes/no): ").strip().lower()
        if save == "yes":
            filename = input("Enter the filename to save the headlines: ")
            with open(filename, "w") as f:
                f.write("\n".join(headlines))
            print(f"File '{filename}' created successfully!")
        break
    elif user_input == "yes":
        print("Generating...")
    else:
        print("Invalid input. Please choose 'yes' or 'no'.")

print("\nThanks for using the Fake Headline Generator!")
print("Have a good day!")