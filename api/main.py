from fastapi import FastAPI
import psutil

app = FastAPI()

@app.get("/cpu")
def cpu():
    with open("/proc/cpuinfo") as f:  # Funciona so no linucão
        for linha in f:
            if linha.startswith("model name"):  
                nomeCpu = linha.split(":")[1].strip()
                break
    
    temperatura_interna = psutil.sensors_temperatures().get("dell_ddv",[])
    tempe = None
    for t in temperatura_interna:
        if t.label == "Ambient":
            tempe = t.current
            break
    return {
        "nome": nomeCpu,
        "porcentagem": psutil.cpu_percent(interval=1),
        "frequencia": psutil.cpu_freq().current,
        "temperatura": tempe
    }  

@app.get("/disco")
def disco():
    particaos = [] 
    for disk in psutil.disk_partitions():
        particaos.append(disk.mountpoint)

    usage = psutil.disk_usage("/")
    return{
        "particao": particaos,
        "total": usage.total / 1024**3,
        "livre": usage.free / 1024**3,
        "usado": usage.used / 1024**3,
        "porcentagem": usage.percent
    }

@app.get("/ram")
def ram():
    mem = psutil.virtual_memory()
    return{
        "total": mem.total / 1024**3,
        "usado": mem.used / 1024**3,
        "porcentagem": mem.percent
    }

@app.get("/rede")
def listar_portas_pc():
    connect = psutil.net_connections(kind="inet")
    myports = [conn.laddr.port for conn in connect if conn.status == psutil.CONN_LISTEN]
    myports = list(set(myports))
    myports.sort()
    return {"portas": myports}




