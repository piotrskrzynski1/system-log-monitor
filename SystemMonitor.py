import psutil
import re

class SystemMonitor:

    def __init__(self, cpu_threshold: float, diskfree_threshold: float) -> None:
        # TODO make use of this
        self.cpu_threshold = cpu_threshold
        # TODO make use of this
        self.diskfree_threshold = diskfree_threshold

    @staticmethod
    def get_cpu_stats() -> dict:
        freq = round(psutil.cpu_freq().max/1000,2)
        cpu_count = psutil.cpu_count(logical=False)
        live_usage = psutil.cpu_percent(interval=None)
        return {
            "CPU_Freq": freq,
            "CPU_Count": cpu_count,
            "CPU_Live": live_usage
        }
    @staticmethod
    def get_ram_stats() -> dict:
        RAM = psutil.virtual_memory()
        available = RAM.available / (1024 ** 3)
        total = RAM.total / (1024 ** 3)

        return {
            "Available": round(available,2),
            "Total": round(total,2)
        }
    
    @staticmethod
    def get_all_disk_stats() -> list[dict]:
        disks = psutil.disk_partitions(all=True)
        lista = []
        for disk in disks:
            free = psutil.disk_usage(disk.mountpoint).free / (1024 ** 3)
            total = psutil.disk_usage(disk.mountpoint).total / (1024 ** 3)
            name = re.sub(r"[:/\\]","",disk.device)
            lista.append({
                "Name": name,
                "Free": round(free,2),
                "Free_Percent": round((free / total) * 100, 2),
                "Total": round(total,2)
            })
        return lista
    
    def check_alerts(self) -> list[str]:
        alerts = []
        cpu = self.get_cpu_stats()
        if cpu["CPU_Live"] > self.cpu_threshold:
            alerts.append(f"[ALERT] CPU usage high: {cpu['CPU_Live']}% (limit: {self.cpu_threshold}%)")

        for disk in self.get_all_disk_stats():
            if disk["Free_Percent"] < self.diskfree_threshold:
                alerts.append(f"[ALERT] Disk {disk['Name']} low space: {disk['Free_Percent']}% free")

        return alerts