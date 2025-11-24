import json
from difflib import get_close_matches


# Load the knowledge base JSON file
def load_knowledge_base(file_path: str) -> dict:
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data


# Save the updated knowledge base
def save_knowledge_base(file_path: str, data: dict):
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=2)


# Find the closest matching question
def find_best_match(user_question: str, questions: list[str]) -> str | None:
    matches = get_close_matches(user_question, questions, n=1, cutoff=0.6)
    return matches[0] if matches else None


# Get answer for a matched question
def get_answer_for_question(question: str, knowledge_base: dict) -> str | None:
    for q in knowledge_base["questions"]:
        if q["question"] == question:
            return q["answer"]
    return None


def chat_bot():
    knowledge_base = load_knowledge_base("knowledge_base.json")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "quit":
            break

        # List of all stored questions
        question_list = [q["question"] for q in knowledge_base["questions"]]

        best_match = find_best_match(user_input, question_list)

        if best_match:
            answer = get_answer_for_question(best_match, knowledge_base)
            print(f"Bot: {answer}")
        else:
            print("Bot: I don't know the answer. Can you teach me?")
            new_answer = input('Type the answer or "skip" to skip: ')

            if new_answer.lower() != "skip":
                knowledge_base["questions"].append(
                    {"question": user_input, "answer": new_answer}
                )
                save_knowledge_base("knowledge_base.json", knowledge_base)
                print("Bot: Thank you! I learned a new response!")


if __name__ == "__main__":
    chat_bot()
