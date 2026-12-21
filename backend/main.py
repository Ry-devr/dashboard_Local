from fastapi import FastAPI
import psutil

app = FastAPI()

"""Reformular isso ainda"""
@app.get("/status")

def status():
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "Ram": psutil.virtual_memory().percent,
        "disco": psutil.disk_usage("/").percent
    }
"""E isso tbm"""
@app.get("/rede")
def listar_portas_pc():
    connect = psutil.net_connections(kind="inet")
    myports = [conn.laddr.port for conn in connect if conn.status == psutil.CONN_LISTEN]
    myports = list(set(myports))
    myports.sort()
    return {"portas": myports}




