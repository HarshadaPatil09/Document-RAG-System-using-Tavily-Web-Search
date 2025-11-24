from typing import Annotated
from fastapi import Depends
from src.repository.chat_history import ChatHistoryRepository
from src.utils.response import ResponseMessages

class ChatHistoryService:
    def __init__(self, chat_history_repo: Annotated[ChatHistoryRepository, Depends(ChatHistoryRepository)]):
        self.chat_history_repo = chat_history_repo

    def add_user_prompt(self, user_prompt: str, session_id: str):
        if self.chat_history_repo.add_user_prompt(user_prompt, session_id):
            return ResponseMessages.USER_PROMPT_ADDED_SUCCESSFULLY
        return None

    def add_llm_response(self, llm_response: str, session_id: str):
        if self.chat_history_repo.add_llm_response(llm_response, session_id):
            return ResponseMessages.LLM_RESPONSE_ADDED_SUCCESSFULLY
        return None

    def add_web_response(self, web_response: str, session_id: str):
        if self.chat_history_repo.add_web_response(web_response, session_id):
            return ResponseMessages.WEB_RESPONSE_ADDED_SUCCESSFULLY
        return None

    def get_chat_history(self, session_id: str):
        return self.chat_history_repo.get_chat_history(session_id)
