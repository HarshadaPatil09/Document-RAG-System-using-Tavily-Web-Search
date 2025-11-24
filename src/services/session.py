from typing import Annotated
from fastapi import Depends, status, HTTPException
from src.repository.session import SessionRepository
from src.utils.response import HttpConstants
from src.utils.groq_client import chat_completion
from src.services.chat_history import ChatHistoryService
from src.services.embedding import EmbeddingService
from src.config.settings import settings
from src.utils.prompts.rag import rag_prompt
from src.utils.tavily import TavilyUtil

class SessionService:
    def __init__(self, session_repo: Annotated[SessionRepository, Depends(SessionRepository)]):
        self.session_repo = session_repo

    def create_session(self, file_name: str, user_id: str):
        return self.session_repo.create_session(file_name, user_id)

    def get_chats(self, user_id: str):
        chats = self.session_repo.get_sessions(user_id)
        if not chats:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=HttpConstants.HTTP_404_CHAT)
        chat_list = []
        for chat in chats:
            chat_list.append({"id": str(chat.id), "name": chat.name, "created_at": chat.created_at})
        return chat_list

    def invoke_llm_simple(self, messages: list):
        resp = chat_completion(
            messages,
            temperature=settings.GROQ_TEMPERATURE,
            max_tokens=settings.GROQ_MAX_TOKENS
        )

        try:
            return resp["choices"][0]["message"]["content"]
        except Exception:
            return str(resp)

    def chat(self, query: str, session_id: str, chat_history_service: ChatHistoryService, embedding_service: EmbeddingService):
        chat_history_service.add_user_prompt(query, session_id)
        list_of_chunks = embedding_service.fetch_context(query)
        if list_of_chunks:
            context_text = "\n\n".join(list_of_chunks)
            system_msg = rag_prompt.format(context=context_text)
            messages = [
                {"role": "system", "content": system_msg},
                {"role": "user", "content": query}
            ]
            response_text = self.invoke_llm_simple(messages)
            chat_history_service.add_llm_response(response_text, session_id)
            return response_text        
        web_search_response = TavilyUtil.web_search(query)
        data = TavilyUtil.response_parser(web_search_response)
        chat_history_service.add_web_response(data, session_id)
        return data
