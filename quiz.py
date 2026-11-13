def main():
    print("\n=~=~=~=~=~TRIVIA QUIZ APP~=~=~=~=~=")
    print("What topic do you want to cover?")
    topics = ("General Knowledge", "History", "Geography", "Science", "Sports", "Music", "Movies", 
              "Television", "Literature", "Art", "Food and Drink", "Animals", "Technology", "Politics", 
              "Religion", "Mythology", "Pop Culture", "Business", "Celebrities", "Comics and Anime", 
              "Video Games", "Cars", "Fashion", "Health and Body", "Crime and Law", "Space", "Nature", 
              "Inventors and Inventions", "Holidays", "Children")
    
    n = 0
    for topic in topics:
        n+=1
        print(f"    {n} {topic}")

    t = input("Topic: ")

    print("\nWhat's your preference?")
    preferences = ("Multiple Choice", "True/False", "Fill In The Blank", "Matching", "Yes/No", "Single Choice")

    no = 0
    for preference in preferences:
        no+=1
        print(f"    {no} {preference}")

    p = input("Number: ")


if __name__ == "__main__":
    main()