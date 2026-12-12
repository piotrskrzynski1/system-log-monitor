import json
from protocols import Parser
from SystemMonitor import SystemMonitor
from FileUtils import select_file


class ReportWriter:
    def __init__(self, monitor: SystemMonitor, parser: Parser) -> None:
        self.monitor = monitor
        self.parser = parser

    def write_report(self, save_results: bool = False) -> None:
        report = {
            "cpu": self.monitor.get_cpu_stats(),
            "ram": self.monitor.get_ram_stats(),
            "disks": self.monitor.get_all_disk_stats(),
            "alerts": self.monitor.check_alerts(),
            "logs": self.parser.parse(),
        }


        if save_results:
            selected_path = select_file(
                title="Save Health Report",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
                save_mode=True,
                default_extension=".json",
                initial_file="health_report.json",
            )

            if selected_path:
                with open(selected_path, "w", encoding="utf-8") as f:
                    json.dump(report, f, indent=4)
        else:
            print("SYSTEM & LOG HEALTH REPORT")
            print(json.dumps(report, indent=4))