import os
import httpx
import logging
import json
from dotenv import load_dotenv
from tools_modules import tools_tasks
import database_service as db

load_dotenv()
logger = logging.getLogger(__name__)

# שליפת המפתח מתוך ה-.env (שכבר עדכנת!)
api_key = os.getenv('OPENAI_KEY')
url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}


async def openai_chat_completion(message: str):
    messages = [{"role": "user", "content": message}]

    async with httpx.AsyncClient() as client:
        try:
            # בקשה ראשונה ל-Groq כדי שיחליט על פונקציה
            response = await client.post(url, headers=headers, json={
                "model": "llama-3.3-70b-versatile",
                "messages": messages,
                "tools": tools_tasks,
                "tool_choice": "auto"
            }, timeout=30.0)

            response.raise_for_status()
            completion = response.json()
            bot_msg = completion['choices'][0]['message']

            if bot_msg.get('tool_calls'):
                messages.append(bot_msg)
                for tool_call in bot_msg['tool_calls']:
                    args = json.loads(tool_call['function']['arguments'])
                    func_name = tool_call['function']['name']

                    # הפעלת הפונקציה המתאימה
                    if func_name == "get_tasks":
                        result = db.get_tasks(**args)
                    elif func_name == "add_task":
                        result = db.add_task(**args)
                    elif func_name == "update_task":
                        result = db.update_task(**args)
                    elif func_name == "delete_task":
                        result = db.delete_task(**args)
                    else:
                        result = "Function not found"

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call['id'],
                        "name": func_name,
                        "content": json.dumps(result)
                    })

                # בקשה שנייה לקבלת תשובה אנושית
                response2 = await client.post(url, headers=headers, json={
                    "model": "llama-3.3-70b-versatile",
                    "messages": messages
                })
                return response2.json()['choices'][0]['message']['content']

            return bot_msg['content']
        except Exception as e:
            logger.error(f"Error: {e}")
            return f"אופס, קרתה שגיאה: {e}"