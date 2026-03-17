
import random

import streamlit as st

# ------------------------------
# Quiz data
# ------------------------------
QUIZ_QUESTIONS = [
    {
        "question": "Which of the following is the main reason Python dominates AI/ML and GenAI work?",
        "options": [
            "It is the fastest compiled language for numerical computing",
            "It has a huge ecosystem of AI/ML and data libraries like NumPy, pandas, and PyTorch",
            "It can only be used inside Jupyter Notebooks",
            "It automatically writes production code from natural language",
        ],
        "answer": "It has a huge ecosystem of AI/ML and data libraries like NumPy, pandas, and PyTorch",
    },
    {
        "question": "In a Jupyter Notebook, what is a *cell*?",
        "options": [
            "A separate Python installation",
            "A single executable unit that can contain code or Markdown text",
            "A file that stores Python packages",
            "A special function for connecting to GenAI APIs",
        ],
        "answer": "A single executable unit that can contain code or Markdown text",
    },
    {
        "question": "Which line correctly creates a string variable in Python?",
        "options": [
            "project_name := Customer Support GenAI Pilot",
            "string project_name = 'Customer Support GenAI Pilot'",
            "project_name = 'Customer Support GenAI Pilot'",
            "let project_name = 'Customer Support GenAI Pilot'",
        ],
        "answer": "project_name = 'Customer Support GenAI Pilot'",
    },
    {
        "question": "What is the result of the expression 25 / 5 in Python 3?",
        "options": [
            "5",
            "5.0",
            "'5'",
            "An error, because both operands are integers",
        ],
        "answer": "5.0",
    },
    {
        "question": "Which statement best describes an if/elif/else block?",
        "options": [
            "It is used only for looping over lists",
            "It chooses exactly one of several possible code paths based on conditions",
            "It defines a reusable piece of code with a name",
            "It is the only way to import libraries in Python",
        ],
        "answer": "It chooses exactly one of several possible code paths based on conditions",
    },
    {
        "question": "Which loop would you typically use to iterate over a list of GenAI use cases?",
        "options": ["if loop", "switch loop", "for loop", "case loop"],
        "answer": "for loop",
    },
    {
        "question": "What is the main advantage of putting repeated logic into a function?",
        "options": [
            "It makes the code run significantly faster in all cases",
            "It reduces code duplication and makes the intent easier to understand",
            "It prevents syntax errors from occurring",
            "It automatically deploys the code to production environments",
        ],
        "answer": "It reduces code duplication and makes the intent easier to understand",
    },
    {
        "question": "Which data structure is best for representing a JSON-style GenAI request body in Python?",
        "options": ["list", "tuple", "set", "dictionary"],
        "answer": "dictionary",
    },
    {
        "question": "Consider the code: `message = '  Hello  '.strip().lower()`. What is the final value of `message`?",
        "options": ["'  hello  '", "'HELLO'", "'hello'", "'Hello'"],
        "answer": "'hello'",
    },
    {
        "question": "Why are virtual environments (venv) useful in Python projects?",
        "options": [
            "They automatically generate Jupyter Notebooks from code",
            "They allow each project to have its own isolated set of package versions",
            "They make Python code run on mobile phones without changes",
            "They are required to use if/else and loops",
        ],
        "answer": "They allow each project to have its own isolated set of package versions",
    },
]


def init_state():
    if "shuffled_questions" not in st.session_state:
        # Shuffle question order and options once per session
        questions = QUIZ_QUESTIONS.copy()
        random.shuffle(questions)
        for q in questions:
            opts = q["options"][:]
            random.shuffle(opts)
            q["shuffled_options"] = opts
        st.session_state.shuffled_questions = questions
        st.session_state.current_index = 0
        st.session_state.selected_answers = {}
        st.session_state.show_results = False


def show_question(idx: int):
    questions = st.session_state.shuffled_questions
    question = questions[idx]

    st.markdown(f"### Question {idx + 1} of {len(questions)}")
    st.write(question["question"])

    key = f"q_{idx}_answer"
    options = question["shuffled_options"]
    default = st.session_state.selected_answers.get(idx)

    answer = st.radio("Choose one option:", options, index=options.index(default) if default in options else None, key=key)
    st.session_state.selected_answers[idx] = answer

    cols = st.columns(3)
    if cols[0].button("Previous", disabled=idx == 0):
        st.session_state.current_index = max(0, idx - 1)
    if cols[1].button("Next", disabled=idx == len(questions) - 1):
        st.session_state.current_index = min(len(questions) - 1, idx + 1)
    if cols[2].button("Finish Quiz"):
        st.session_state.show_results = True


def show_results():
    questions = st.session_state.shuffled_questions
    selected = st.session_state.selected_answers

    score = 0
    for i, q in enumerate(questions):
        user_answer = selected.get(i)
        if user_answer == q["answer"]:
            score += 1

    st.markdown("## Results")
    st.write(f"You scored **{score} / {len(questions)}**.")

    with st.expander("Review questions and answers"):
        for i, q in enumerate(questions):
            st.markdown(f"**Q{i + 1}. {q['question']}**")
            st.write("Your answer:", selected.get(i, "(no answer)"))
            st.write("Correct answer:", q["answer"])
            st.markdown("---")

    if st.button("Restart quiz"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        init_state()


def main():
    st.set_page_config(page_title="Python Basics Quiz", page_icon="🧠", layout="centered")
    st.title("Python Basics — Module 1 Quiz")
    st.write("This quiz covers core Python concepts used in GenAI and AI/ML projects.")

    init_state()

    if st.session_state.show_results:
        show_results()
    else:
        show_question(st.session_state.current_index)


if __name__ == "__main__":
    main()
