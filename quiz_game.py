def quiz_game():
    questions = [
        {
            "question": "What is the output of print(type([]))?",
            "options": ["A) <class 'list'>", "B) <class 'array'>",
                        "C) <class 'tuple'>", "D) <class 'dict'>"],
            "answer": "A",
            "explanation": "[] creates an empty list, so type() returns <class 'list'>."
        },
        
        {
            "question": "Which keyword defines a function in Python?",
            "options": ["A) function", "B) def", "C) fun", "D) define"],
            "answer": "B",
            "explanation": "Python uses 'def' to define functions."
        },
        
        {
            "question": "What does len('hello') return?",
            "options": ["A) 4", "B) 6", "C) 5", "D) Error"],
            "answer": "C",
            "explanation": "The string 'hello' has 5 characters."
        },
        
        {
            "question": "Which of these is a mutable data type?",
            "options": ["A) tuple", "B) string", "C) list", "D) int"],
            "answer": "C",
            "explanation": "Lists are mutable — you can add, remove, or change elements."
        },
        
        {
            "question": "What is 10 // 3 in Python?",
            "options": ["A) 3.33", "B) 4", "C) 3", "D) 1"],
            "answer": "C",
            "explanation": "// is floor division, returning the integer part of the result."
        }
        
    ]
    
    score = 0
    print("Python Quiz Game!")
    print(f"Answer {len(questions)} questions. Good luck!\n")
    
    for i, q in enumerate(questions, 1):
        print(f"Question {i}/{len(questions)}:")
        print(q["question"])
        for option in q["options"]:
            print(f"  {option}")
        
        answer = input("Your answer (A/B/C/D): ").upper().strip()
        
        if answer == q["answer"]:
            print(f"Correct! {q['explanation']}\n")
            score += 1
        else:
            print(f"Wrong. The answer is {q['answer']}. {q['explanation']}\n")
    
    percentage = (score / len(questions)) * 100
    print(f"Quiz Complete! Score: {score}/{len(questions)} ({percentage:.0f}%)")
    
    if percentage >= 80:
        print("Excellent! You know Python well!")
    elif percentage >= 60:
        print("Good job! Keep practicing.")
    else:
        print("Keep studying — you'll get there!")

quiz_game()
