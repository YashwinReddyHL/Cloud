from fastapi import APIRouter
import psutil
import platform

STORAGE_PATH ="storage"

router=APIRouter()


@router.get("/internal/system")
# def system_details():
#     memory=psutil.virtual_memory()
#     return{
#         "system":{
#         "Hostname":platform.node(),
#         "Operating System":platform.system(),
#         "Architecture":platform.machine()
#     },

#     "cpu":{
#         "CPU usage":psutil.cpu_percent(interval=5),
#         "Logical cores":psutil.cpu_count(logical=True),
#         "Physical cores":psutil.cpu_count(logical=False),
#         "Processor name":platform.processor()
#     },

#     "ram":{
#         "Total Memory":memory.total/(1024**3),
#         "Memory Used":memory.used,
#         "Memory Avaliable":memory.available,
#         "Usage":memory.percent
#     }
#         }
def system_details_v1():
    memory=psutil.virtual_memory()
    storage=psutil.disk_usage(STORAGE_PATH)

    return{
    "System Info": {
        "Hostname": platform.node()
    },
    "cpu": {
        "usage_percent": psutil.cpu_percent(interval=1)
    },
    "ram": {
        "total_gb": memory.total/(1024**3),
        "usage_percent": memory.percent
    },
    "storage": {
        "total_gb": storage.total/(1024**3),
        "available_gb": storage.free/(1024**3)
    }
}