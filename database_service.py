# database_service.py
tasks = []
next_id = 1

def get_tasks(status=None, type=None):
    result = tasks
    if status:
        result = [t for t in result if t["status"] == status]
    if type:
        result = [t for t in result if t["type"] == type]
    return result

def add_task(title, description, type, start_date, end_date):
    global next_id
    task = {
        "id": next_id,
        "title": title,
        "description": description,
        "type": type,
        "start_date": start_date,
        "end_date": end_date,
        "status": "pending"
    }
    tasks.append(task)
    next_id += 1
    return task

def update_task(id, **kwargs):
    for task in tasks:
        if task["id"] == id:
            task.update(kwargs)
            return task
    return None

def delete_task(id):
    global tasks
    tasks = [t for t in tasks if t["id"] != id]
    return True