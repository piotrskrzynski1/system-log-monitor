from pathlib import Path


class LogParser:
    def __init__(self, file_path: str) -> None:
        self.file_path = Path(file_path)

    def parse(self) -> dict:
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