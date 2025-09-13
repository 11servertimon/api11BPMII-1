# policiais/handlers.py
import logging
from policiais.models import LogEntry  # Certifique-se de que LogEntry está corretamente importado

class DatabaseHandler(logging.Handler):
    def emit(self, record):
        log_entry = LogEntry(
            level=record.levelname,
            message=self.format(record),
            user=getattr(record, 'user', None),
        )
        log_entry.save()
