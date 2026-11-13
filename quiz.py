from csv import DictReader

def main():
    print("\n=~=~=~=~=~TRIVIA QUIZ APP~=~=~=~=~=")
    print("What topic do you want to cover?")
    topics = ("General_Knowledge", "History", "Geography", "Science", "Sports", "Music", "Movies", 
              "Television", "Literature", "Art", "Food and Drink", "Animals", "Technology", "Politics", 
              "Religion", "Mythology", "Pop Culture", "Business", "Celebrities", "Comics and Anime", 
              "Video Games", "Cars", "Fashion", "Health and Body", "Crime and Law", "Space", "Nature", 
              "Inventors and Inventions", "Holidays", "Children")
    
    n = 0
    for topic in topics:
        n+=1
        print(f"    {n} {topic}")

    t = int(input("Topic: "))

    print("\nWhat's your preference?")
    preferences = ("Multiple_Choice", "True/False", "Fill In The Blank", "Matching", 
                   "Yes/No")

    no = 0
    for preference in preferences:
        no+=1
        print(f"    {no} {preference}")

    p = int(input("Preference: "))

    with open(f"{topics[t-1]}_{preferences[p-1]}", "r") as file:
        for line in DictReader(file):
            print(line["Question"])
            print(f"A. {line["Option A"]}    B. {line["Option B"]}    C. {line["Option C"]}   D. {line["Option D"]}")
            answer = input("Answer: ")
            if answer == line["Correct Answer"]:
                print("Correct")
            else:
                print("Incorrect")


if __name__ == "__main__":
    main()