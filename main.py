import time
import ui
from typing import Dict, List

class question():

    def __init__(
            self,
            question: str,
            answer: str,
            options: List,
    ) -> None:
        self.question = question
        self.answer = answer
        self.options = options
        self.data = {}
        
example_question = question(
        question="ex_question",
        answer="ex_answer",
        options=[
                "option1",
                "option2",
                "option3",
                "option4",
        ]
)


ui.display_question(example_question)





