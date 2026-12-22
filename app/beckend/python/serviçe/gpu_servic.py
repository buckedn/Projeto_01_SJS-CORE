import psutil
class monitor_gpu:
    gpu = psutil.sensors_temperatures()
    gpu_temp = psutil.sensors_temperatures()['amdgpu'][0].current
    gpu_temp_max = psutil.sensors_temperatures()['amdgpu'][0].high
    gpu_temp_critica = psutil.sensors_temperatures()['amdgpu'][0].critical
    memoria_gpu = psutil.virtual_memory()
    espaco_total_gpu = psutil.virtual_memory().total
    versao_gpu = psutil.version_info
    tempo_de_atividade_gpu = psutil.boot_time()
    tem_gpu = psutil.sensors_temperatures().get('amdgpu') is not None