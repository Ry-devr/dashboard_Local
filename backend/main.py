from fastapi import FastAPI
import psutil

app = FastAPI()

"""Reformular isso ainda"""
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
    return{
            "disco": psutil.disk_usage("/").percent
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




