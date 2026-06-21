from datetime import datetime

from dataclasses import dataclass, field


@dataclass
class JournalEntry:
    entry_text: str
    entry_id: int | None = None
    timestamp: datetime = field(default_factory=datetime.now)


    def __str__(self) -> str:
        return f"[{self.entry_id}] {self.entry_text} : {self.timestamp}"
