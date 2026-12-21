import psutil
class disk:
    disk_partition = psutil.disk_partitions()
    disk_uso = psutil.disk_usage('/')
    espaco_total = psutil.disk_usage('/').total
    rounded_espaco_total = round(espaco_total / (1024 ** 3))
    print(f"partições do disco {disk_partition}")   
    print(f"uso do disco {disk_uso.percent}%")
    print(f"total do disco {rounded_espaco_total} GB")
    
