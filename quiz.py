from csv import DictReader

def main():
    print("\n=~=~=~=~=~TRIVIA QUIZ APP~=~=~=~=~=")
    print("What topic do you want to cover?")
    topics = ("General_Knowledge", "History", "Geography", "Science", "Sports", "Music", "Movies", 
              "Television", "Literature", "Art", "Food_and_Drink", "Animals", "Technology", "Politics", 
              "Religion", "Mythology", "Pop_Culture", "Business", "Celebrities", "Comics_and_Anime", 
              "Video_Games", "Cars", "Fashion", "Health_and_Body", "Crime_and_Law", "Space", "Nature", 
              "Inventors_and_Inventions", "Holidays", "Children")
    
    n = 0
    for topic in topics:
        n+=1
        print(f"    {n}. {topic}")
    try:
        t = int(input("Topic: ").strip())
    except ValueError:
        raise ValueError("Incorrect input")

    print("\nWhat's your preference?")
    preferences = ("Multiple_Choice", "True/False", "Fill_In_The_Blank", "Matching", 
                   "Yes/No")

    no = 0
    for preference in preferences:
        no+=1
        print(f"    {no}. {preference}")

    try:
        p = int(input("Preference: ").strip())
    except ValueError:
        raise ValueError("Invalid input")

    if preferences[p-1] == "Multiple_Choice":
        multiple_choice(topics[t-1], preferences[p-1])
    elif preferences[p-1] == "True/False":
        true_false(topics[t-1], preferences[p-1])
    elif preferences[p-1] == "Fill_In_The_Blank":
        fill_in_the_blank(topics[t-1], preferences[p-1])
    elif preferences[p-1] == "Matching":
        matching(topics[t-1], preferences[p-1])
    elif preferences[p-1] == "Yes/No":
        yes_no(topics[t-1], preferences[p-1])


def multiple_choice(a, b):
    with open(f"{a}_{b}", "r") as file:
        for line in DictReader(file):
            print(line["Question"])
            print(f"A. {line["Option A"]}    B. {line["Option B"]}    C. {line["Option C"]}   D. {line["Option D"]}")
            answer = input("Answer: ").upper().strip()
            if answer == line["Correct Answer"]:
                print("Correct")
            else:
                print("Incorrect")


def true_false(a, b):
    ...


def fill_in_the_blank(a, b):
    ...


def matching(a, b):
    ...


def yes_no(a, b):
    ...


if __name__ == "__main__":
    main()