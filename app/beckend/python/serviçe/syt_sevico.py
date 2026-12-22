import psutil
class monitor_sistema_operacional:
    sistema_operacional = psutil.users()
    versao_sistema_operacional = psutil.version_info
    tempo_de_atividade_sistema_operacional = psutil.boot_time()
