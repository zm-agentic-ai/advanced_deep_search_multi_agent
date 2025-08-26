from dataclasses import dataclass

@dataclass
class UserContext:
    username: str
    email: str
    history_file: str
