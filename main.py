import json
from SystemMonitor import SystemMonitor
from Parsers.LogParser import LogParser
from Writers.ReportWriter import ReportWriter

def main() -> None:
    monitor = SystemMonitor(cpu_threshold=80.0, diskfree_threshold=15.0)
    parser = LogParser()

    report_writer = ReportWriter(monitor,parser)
    report_writer.write_report(save_results=True)


if __name__ == "__main__":
    main()