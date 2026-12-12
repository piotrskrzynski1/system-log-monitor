from pathlib import Path
from protocols import Parser
from FileUtils import select_file


class LogParser(Parser):
    def __init__(self, file_path: str | None = None) -> None:
        if file_path is None:
            file_path = select_file(
                title="Select a Log File",
                filetypes=[("Log files", "*.log *.txt"), ("All files", "*.*")],
            )

        self.file_path: Path | None = Path(file_path) if file_path else None

    def parse(self) -> dict:
        if self.file_path is None:
            return {"error": "No file selected."}

        counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
        errors = []

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                for line in file:
                    clean_line = line.strip()
                    if "[INFO]" in clean_line:
                        counts["INFO"] += 1
                    elif "[WARNING]" in clean_line:
                        counts["WARNING"] += 1
                    elif "[ERROR]" in clean_line:
                        counts["ERROR"] += 1
                        errors.append(clean_line)
        except FileNotFoundError:
            return {"error": f"File not found: {self.file_path}"}

        return {
            "counts": counts,
            "recent_errors": errors[-3:],
        }