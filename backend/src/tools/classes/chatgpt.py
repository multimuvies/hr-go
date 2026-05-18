import aiohttp
from typing import List, Dict, Any

from ...settings import Config

class ChatGPTSession:
    def __init__(self, api_key: str, proxy_username: str, proxy_pass: str, proxy_endpoint: str):
        self.api_key = api_key
        self.proxy = f"http://{proxy_username}:{proxy_pass}@{proxy_endpoint}"
    
    async def _post_request(self, url: str, json_data: Dict[str, Any]) -> Dict[str, Any]:
        async with aiohttp.ClientSession(headers={
                    "Content-Type": "application/json", 
                    "Authorization": f"Bearer {self.api_key}"
                }) as session: 
            async with session.post(url, json=json_data, proxy=self.proxy) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    error_message = await response.text()
                    raise Exception(f"Ошибка API: {response.status} - {error_message}")

    def _add_prompts(
            self, messages: List[Dict[str, Any]],
            server_prompt: str,
            user_prompt: str,
        ) -> List[Dict[str, Any]]:
        prompts = {"server_prompt": f"{server_prompt}", "user_prompt": f"{user_prompt}"}
        pre_prompt = {"role": "system", "content": str(prompts)}
        return [pre_prompt] + messages
    
    async def chat_gpt_session_text(
            self, messages: List[Dict[str, Any]], 
            server_prompt: str, 
            user_prompt: str, 
        ) -> Dict[str, Any]:
        """Отправляет текстовый запрос к chatGPT"""
        url = "https://api.openai.com/v1/chat/completions"
        full_messages = self._add_prompts(messages, server_prompt, user_prompt)
        json_data = {
            "model": "gpt-4o",
            "messages": full_messages
        }
        return await self._post_request(url, json_data) 
        

chat_gpt_session = ChatGPTSession(
    api_key=Config.OPENAI_API_KEY,
    proxy_username=Config.PROXY_USERNAME,
    proxy_pass=Config.PROXY_PASS,
    proxy_endpoint=Config.PROXY_ENDPOINT
)


################################### ТЕСТОВАЯ ЧАСТЬ ###################################

# class ChatGPTSessionTest: 
#     def _add_prompts(
#             self, messages: list[dict[str, any]],
#             server_prompt: str,
#             user_prompt: str,
#         ) -> list[dict[str, any]]:
#         promts = {"server prompt": f"{server_prompt}", "user_prompt": f"{user_prompt}"}
#         pre_prompt = {"role": "system", "content": promts}
#         return [pre_prompt] + messages
    
#     def chat_gpt_session_text(
#             self, messages: list[dict[str, any]], 
#             server_prompt: str, 
#             user_prompt: str, 
#         ) -> dict[str, any]:
#         url = "https://api.openai.com/v1/chat/completions"
#         full_messages = self._add_prompts(messages, server_prompt, user_prompt)
#         json_data = {
#             "model": "gpt-4o",
#             "messages": full_messages
#         }
#         return json_data
    
#     def extract_text_from_pdf(self, file_path: str) -> str:
#         """Извлекает текст из PDF."""
#         doc = fitz.open(file_path)
#         text = ""
#         for page in doc:
#             text += page.get_text()
#         return text

#     def extract_text_from_docx(self, file_path: str) -> str:
#         """Извлекает текст из DOCX."""
#         doc = docx.Document(file_path)
#         return "\n".join(paragraph.text for paragraph in doc.paragraphs)
    
# chat = ChatGPTSessionTest()
# res = chat.chat_gpt_session_text([{"role": "user", "content": "CHTO такое арабы"}], "Server PROMPT", "User PROMPT")# пользовательский промп
# print(res)