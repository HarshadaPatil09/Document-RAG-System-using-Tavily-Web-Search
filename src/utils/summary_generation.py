from src.utils.groq_client import chat_completion
from src.utils.prompts.summary import summary_prompt


class SummaryUtil:
    @staticmethod
    def generate_summary(text: str):
        messages = [
            {"role": "system", "content": summary_prompt},
            {"role": "user", "content": text}
        ]

        resp = chat_completion(messages)

        try:
            return resp["choices"][0]["message"]["content"]
        except Exception:
            return str(resp)
