from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Delivery:
    delivery_id: str
    destination: str
    priority: str
    deadline: str = ""
    status: str = "Pending"

    def __post_init__(self):
        self.delivery_id = self.delivery_id.strip().upper()
        self.destination = self.destination.strip().upper()
        self.priority = self.priority.strip().capitalize()
        self.status = self.status.strip().capitalize()
        if not self.delivery_id or not self.destination:
            raise ValueError("Delivery ID and destination are required.")
        if self.priority not in {"High", "Medium", "Low"}:
            raise ValueError("Priority must be High, Medium, or Low.")
        if self.deadline:
            try:
                datetime.strptime(self.deadline, "%Y-%m-%d %H:%M")
            except ValueError as exc:
                raise ValueError("Deadline must use YYYY-MM-DD HH:MM format.") from exc

    def to_dict(self):
        return asdict(self)
