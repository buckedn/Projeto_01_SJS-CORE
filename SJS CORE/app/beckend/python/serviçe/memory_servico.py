import psutil
class monitor_memoriaram:
    interval = 0
    MEM_MON = psutil.virtual_memory()
    memoria_total = psutil.virtual_memory().total
    rounded_memoria_total = round(memoria_total / (1024 ** 3),2)
    print(f"uso da memoria ram {MEM_MON.percent}%")
    print(f"memoria ram {rounded_memoria_total} GB")
    if MEM_MON.percent >= 80:
        print("memoria ram acima de 80%")