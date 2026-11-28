# Trivia Quiz App

A terminal-based trivia quiz application built with Python. Users can customize their quiz experience by selecting from 30 distinct topics, 4 question formats, and up to 50 questions per session.

## Features

* **30 Diverse Topics:** Choose from categories including General Knowledge, History, Science, Pop Culture, Video Games, Space, and more.
* **4 Question Formats:**
  * Multiple Choice (`A`, `B`, `C`, `D`)
  * True / False
  * Fill in the Blank
  * Yes / No
* **Customizable Length:** Play anywhere from 1 to 50 questions per round.
* **Input Validation & Error Handling:** Gracefully handles invalid menu selections, out-of-range numbers, missing files, and keyboard interrupts (`Ctrl+C`).
* **Instant Grading:** Calculates your final score and provides performance feedback at the end of each quiz.

## Prerequisites

* **Python 3.6+** (uses `pathlib` and f-strings; relies solely on Python's built-in standard library—no external dependencies required).

## Project Structure

The script dynamically resolves CSV data files relative to its own directory. Ensure your directory structure matches the expected layout:

```text
trivia-quiz-app/
├── quiz.py                      # Main application script
├── multiple_choice/
│   └── <topic>_multiple_choice.csv
├── true_false/
│   └── <topic>_true_false.csv
├── fill_in_the_blank/
│   └── <topic>_fill_in_the_blank.csv
└── yes_no/
    └── <topic>_yes_no.csv
```
*(Note: `<topic>` must be lowercase, e.g., `general_knowledge_multiple_choice.csv` or `video_games_true_false.csv`.)*

### CSV Format Requirements

* **Multiple Choice CSVs** must include headers:
  `Question,Option A,Option B,Option C,Option D,Correct Answer` *(where `Correct Answer` is `A`, `B`, `C`, or `D`)*
* **True/False, Fill in the Blank, and Yes/No CSVs** must include headers:
  `Question,Correct Answer` *(where `Correct Answer` is lowercase, e.g., `true`, `false`, `yes`, `no`, or the expected word/phrase)*

## Usage

1. Clone the repository:
   ```bash
   git clone https://github.com
   cd trivia-quiz-app
   ```

2. Run the application:
   ```bash
   python quiz.py
   ```

3. Follow the on-screen prompts to select your **topic**, **question preference**, and **number of questions**.

## Example Gameplay

```text
=~=~=~=~=~TRIVIA QUIZ APP~=~=~=~=~=
What topic do you want to explore?
    1. General_Knowledge
    2. History
    ...
Topic: 4

What's your preference?
    1. Multiple_Choice
    2. True/False
    3. Fill_In_The_Blank
    4. Yes/No
Preference: 1

How many questions do you want? [Max:50]
Number: 5

What is the chemical symbol for gold?
A. Ag    B. Au    C. Pb   D. Fe
Answer: B

...

Score: 4/5
Remarks: Amazing work
```
