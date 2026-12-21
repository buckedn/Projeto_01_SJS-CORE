import psutil
class monitor_cpu:
    cpu = psutil.cpu_percent(interval=1)
    core = psutil.cpu_count(logical=True)
    print(f"uso da cpu {cpu}%")
    print(f"número de núcleos {core}")
