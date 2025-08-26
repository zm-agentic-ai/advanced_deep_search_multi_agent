import os

def load_or_create_user_file(email: str, username: str) -> str:
    safe_email = email.replace("@", "_at_").replace(".", "_dot_")
    file_path = f"user_history_{safe_email}.txt"
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(f"User: {username} | Email: {email}\n")
            f.write("Prompt History:\n")
    return file_path

def save_prompt_to_history(file_path: str, prompt: str):
    with open(file_path, "a", encoding="utf-8") as f:
        f.write(f"- {prompt}\n")

def view_history(file_path: str):
    with open(file_path, "r", encoding="utf-8") as f:
        print(f.read())
