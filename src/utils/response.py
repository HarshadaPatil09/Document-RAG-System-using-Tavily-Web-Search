from typing import Any

def generate_response(status_code: int = None, data: Any = None, error: Any = None):
    return {"status_code": status_code, "data": data, "error": error}

class HttpConstants:
    HTTP_400_REQUEST = "Bad Request"
    HTTP_404_USER = "User Not Found"
    HTTP_404_CHAT = "Session Not Found"
    HTTP_401_RESPONSE = "Invalid Credentials"
    HTTP_403_RESPONSE = "Access Forbidden"
    HTTP_409_USER = "User Already Exists"
    HTTP_500_RESPONSE = "An Error has Occured"

class ResponseMessages:
    USER_ADDED_SUCCESS_MESSAGE = "User Added Successfully"
    DOCUMENT_ADDED_SUCCESS_MESSAGE = "Document Added Successfully"
    EMBEDDING_DONE_SUCCESSFULLY = "Embedding Done Successfully"
    USER_PROMPT_ADDED_SUCCESSFULLY = "User Prompt Added Successfully"
    LLM_RESPONSE_ADDED_SUCCESSFULLY = "LLM Response Added Successfully"
    WEB_RESPONSE_ADDED_SUCCESSFULLY = "WEB Response Added Successfully"
