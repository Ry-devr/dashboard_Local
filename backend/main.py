from fastapi import FastAPI
import psutil

app = FastAPI()

"""Status do Sistema"""
@app.get("/cpu")
def cpu():
    with open("/proc/cpuinfo") as f:  # Funciona so no linucão
        for linha in f:
            if linha.startswith("model name"):  
                nomeCpu = linha.split(":")[1].strip()
                break
    return {
        "nome": nomeCpu,
        "porcentagem": psutil.cpu_percent(interval=1),
        "frequecia": psutil.cpu_freq().current
    }

@app.get("/disco")
def disco():
    discos = []
    particaos = [] 
    for disk in psutil.disk_partitions():
        discos.append(disk.device)
        particaos.append(disk.mountpoint)

    usage = psutil.disk_usage("/")
    return{
        "dispositivos": discos,
        "particao": particaos,
        "total": usage.total / 1024**3,
        "livre": usage.free / 1024**3,
        "usado": usage.used / 1024**3  
    }
@app.get("/ram")
def ram():
    return{
        "Ram": psutil.virtual_memory().percent,
    }

@app.get("/rede")
def listar_portas_pc():
    connect = psutil.net_connections(kind="inet")
    myports = [conn.laddr.port for conn in connect if conn.status == psutil.CONN_LISTEN]
    myports = list(set(myports))
    myports.sort()
    return {"portas": myports}




