from src.utils.groq_client import groq_chat_completion
from src.config.settings import settings
from src.utils.prompts.summary import summary_prompt

class SummaryUtil:
    @staticmethod
    def generate_summary(text: str):
        messages = [
            {"role": "system", "content": summary_prompt},
            {"role": "user", "content": text}
        ]
        resp = groq_chat_completion(messages, temperature=settings.GROQ_TEMPERATURE, max_tokens=1024)
        try:
            return resp["choices"][0]["message"]["content"]
        except Exception:
            return str(resp)
