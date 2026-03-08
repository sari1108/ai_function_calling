# tools_module.py

tools_tasks = [
    {
        "type": "function",
        "function": {
            "name": "add_task",
            "description": "Add a new task to the system",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "The title of the task"},
                    "description": {"type": "string", "description": "Detailed description"},
                    "type": {"type": "string", "description": "Category (work, personal, etc.)"},
                    "start_date": {"type": "string", "description": "YYYY-MM-DD"},
                    "end_date": {"type": "string", "description": "YYYY-MM-DD"}
                },
                "required": ["title", "description", "type", "start_date", "end_date"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_tasks",
            "description": "Get tasks with filters",
            "parameters": {
                "type": "object",
                "properties": {
                    "status": {"type": "string"},
                    "type": {"type": "string"}
                }
            }
        }
    }
]