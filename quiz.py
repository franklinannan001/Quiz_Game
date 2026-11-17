from csv import DictReader
import sys
import random
import re
from pathlib import Path


def main():
    print("\n=~=~=~=~=~TRIVIA QUIZ APP~=~=~=~=~=")
    print("What topic do you want to explore?")
    while True:
        try:
            topic = get_topic()
        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            sys.exit("\nSee you again soon")
        else:
            break

    print("\nWhat's your preference?")
    while True:
        try:
            preference = get_preference()
        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            sys.exit("\nSee you again soon")
        else:
            break

    print("\nHow many questions do you want? [Max:100]")
    while True:
        try:
            number = get_number()
        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            sys.exit("\nSee you again soon")
        else:
            break

    score = 0
    for n in range(number):
        if preference == "multiple_choice":
            try:
                quiz = multiple_choice(topic, preference)
            except FileNotFoundError:
                sys.exit("Please try again later")
            except ValueError as e:
                print(f"Error: {e}")
            except KeyboardInterrupt:
                sys.exit("\nSee you again soon")
            else:
                if quiz is not False:
                    score += 1
                else:
                    score = score

        elif preference == "true_false":
            try:
                quiz = true_false(topic, preference)
            except FileNotFoundError:
                sys.exit("Please try again later")
            except ValueError as e:
                print(f"Error: {e}")
            except KeyboardInterrupt:
                sys.exit("\nSee you again soon")
            else:
                if quiz is not False:
                    score += 1
                else:
                    score = score

        elif preference == "fill_in_the_blank":
            try:
                quiz = fill_in_the_blank(topic, preference)
            except FileNotFoundError:
                sys.exit("Please try again later")
            except KeyboardInterrupt:
                sys.exit("\nSee you again soon")
            else:
                if quiz is not False:
                    score += 1
                else:
                    score = score

        elif preference == "matching":
            try:
                quiz = matching(topic, preference)
            except FileNotFoundError:
                sys.exit("Please try again later")
            except KeyboardInterrupt:
                sys.exit("\nSee you again soon")
            else:
                if quiz is not False:
                    score += 1
                else:
                    score = score

        elif preference == "yes_no":
            try:
                quiz = yes_no(topic, preference)
            except FileNotFoundError:
                sys.exit("Please try again later")
            except ValueError as e:
                print(f"Error: {e}")
            except KeyboardInterrupt:
                sys.exit("\nSee you again soon")
            else:
                if quiz is not False:
                    score += 1
                else:
                    score = score

    print(f"Score: {score}/{number}")
    print(f"Remarks: {get_result(score, number)}")


def get_result(score, total):
    percentage = round(score / total * 100)
    if percentage == 100:
        return "Excellent work"
    elif 80 <= percentage < 100:
        return "Amazing work"
    elif 60 <= percentage < 80:
        return "Good work"
    elif 50 <= percentage < 60:
        return "Nice try"
    else:
        return "You can do better"


def get_number():
    try:
        n = int(input("Number: ").strip())
    except ValueError:
        raise ValueError("Please insert a number")

    if 0 < n <= 100:
        return n
    else:
        raise ValueError("Number not in range")


def get_preference():
    preferences = (
        "Multiple_Choice",
        "True/False",
        "Fill_In_The_Blank",
        "Matching",
        "Yes/No",
    )

    n = 0
    for preference in preferences:
        n += 1
        print(f"    {n}. {preference}")

    try:
        p = int(input("Preference: ").strip())
    except ValueError:
        raise ValueError("Please insert a number")

    if 0 < p <= 5:
        return preferences[p - 1].lower().replace("/", "_")
    else:
        raise ValueError("Number not in range")


def get_topic():
    topics = (
        "General_Knowledge",
        "History",
        "Geography",
        "Science",
        "Sports",
        "Music",
        "Movies",
        "Television",
        "Literature",
        "Art",
        "Food_and_Drink",
        "Animals",
        "Technology",
        "Politics",
        "Religion",
        "Mythology",
        "Pop_Culture",
        "Business",
        "Celebrities",
        "Comics_and_Anime",
        "Video_Games",
        "Cars",
        "Fashion",
        "Health_and_Body",
        "Crime_and_Law",
        "Space",
        "Nature",
        "Inventors_and_Inventions",
        "Holidays",
        "Children",
    )

    n = 0
    for topic in topics:
        n += 1
        print(f"    {n}. {topic}")

    try:
        t = int(input("Topic: ").strip())
    except ValueError:
        raise ValueError("Please insert a number")

    if 0 < t <= 30:
        return topics[t - 1].lower()
    else:
        raise ValueError("Number not in range")


def file_route(a, b):
    BASE_DIR = Path(__file__).resolve().parent
    DATA_DIR = BASE_DIR/f"{b}"
    return DATA_DIR/f"{a}_{b}.csv"


def multiple_choice(a, b):
    with open(file_route(a, b), "r") as file:
        lines = []
        for l in DictReader(file):
            lines.append(l)
        line = random.choice(lines)
        print(line["Question"])
        print(
            f"A. {line["Option A"]}    B. {line["Option B"]}    C. {line["Option C"]}   D. {line["Option D"]}"
        )
        answer = input("Answer: ").upper().strip()
        if re.search(r"^[A-D]$", answer):
            if answer == line["Correct Answer"]:
                return True
            else:
                return False
        else:
            raise ValueError("Please insert a letter")


def true_false(a, b):
    with open(file_route(a, b), "r") as file:
        lines = []
        for l in DictReader(file):
            lines.append(l)
        line = random.choice(lines)
        print(line["Question"])
        answer = input("True/False: ").lower().strip()
        if re.search(r"^(?:true|false)$", answer):
            if answer == line["Correct Answer"]:
                return True
            else:
                return False
        else:
            raise ValueError("Please insert true/false")


def fill_in_the_blank(a, b):
    with open(file_route(a, b), "r") as file:
        lines = []
        for l in DictReader(file):
            lines.append(l)
        line = random.choice(lines)
        print(line["Question"])
        answer = input("Blank: ").lower().strip()
        if answer == line["Correct Answer"]:
            return True
        else:
            return False


def matching(a, b):
    with open(file_route(a, b), "r") as file:
        lines = []
        for l in DictReader(file):
            lines.append(l)
        line = random.choice(lines)
        print(line["Question"])
        answer1 = input("Match 1: ").lower().strip()
        answer2 = input("Match 2: ").lower().strip()
        if answer1 == line["Correct Answer 1"] and answer2 == line["Correct Answer 2"]:
            return True
        else:
            return False


def yes_no(a, b):
    with open(file_route(a, b), "r") as file:
        lines = []
        for l in DictReader(file):
            lines.append(l)
        line = random.choice(lines)
        print(line["Question"])
        answer = input("Yes/No: ").lower().strip()
        if re.search(r"^(?:yes|no)$", answer):
            if answer == line["Correct Answer"]:
                return True
            else:
                return False
        else:
            raise ValueError("Please insert yes/no")


if __name__ == "__main__":
    main()
