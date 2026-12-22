import psutil

class monitor_internet:
    internet = psutil.net_if_stats()
    internet_speed = psutil.net_io_counters()
    internet_speed_per_interface = psutil.net_io_counters(pernic=True)
    internet_connections = psutil.net_connections()
    internet_interfaces = psutil.net_if_addrs()
    internet_status = psutil.net_if_stats()
    conexoes_ativas = psutil.net_connections(kind='inet')
    ip_address = psutil.net_if_addrs()
    ipv4_address = psutil.net_if_addrs()
    ipv6_address = psutil.net_if_addrs()
    