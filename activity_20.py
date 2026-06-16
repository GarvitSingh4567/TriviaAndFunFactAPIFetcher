import requests
import random
import html
import time

# Education-focused categories (General Knowledge, Science, History, etc.)
EDUCATION_CATEGORY_ID = 19  # General Knowledge category (most educational)
API_URL = f"https://opentdb.com/api.php?amount=10&category={EDUCATION_CATEGORY_ID}&type=multiple"

def get_education_questions():
    response = requests.get(API_URL)
    if response.status_code == 200:
        data = response.json()
        if data['response_code'] == 0 and data['results']:
            return data['results']
    return None

def run_quiz():
    questions = get_education_questions()
    if not questions:
        print("Failed to fetch educational questions")
        return

    score = 0
    print("Welcome to the Education Quiz!\n")
   
    for i, q in enumerate(questions, 1):
        # Decode HTML entities and prepare options
        question = html.unescape(q['question'])
        correct = html.unescape(q['correct_answer'])
        options = [html.unescape(opt) for opt in q['incorrect_answers']] + [correct]
        random.shuffle(options)

        print(f"Q{i}: {question}")
        for idx, option in enumerate(options, 1):
            print(f"  {idx}. {option}")

        while True:
            try:
                answer = int(input("Your answer (1-4): "))
                if 1 <= answer <= 4:
                    break
            except ValueError:
                print("Invalid input! Please enter a number between 1 and 4.")

        if options[answer - 1] == correct:
            print("✓ Correct!\n")
            time.sleep(2)
            score += 1

        else:
            print(f"✗ Wrong! Correct answer: {correct}\n")
            time.sleep(2)

    print(f"Final Score: {score}/{len(questions)}")
    print(f"Percentage: {score / len(questions) * 100:.2f}%")

if __name__ == "__main__":
    run_quiz()