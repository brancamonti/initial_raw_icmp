import subprocess
import time

def ping_host(host: str, timeout: int = 1):
    try:
        start = time.time()

        result = subprocess.run(
            ["ping", "-n", "1", "-w", str(timeout * 1000), host],
            capture_output=True,
            text=True
        )

        end = time.time()

        success = result.returncode == 0
        latency = (end - start) * 1000 # ms

        return {
            "success": success,
            "latency_ms": round(latency, 2)
        }
    
except Exception as e:
    return {
        "success": False,
        "error": str(e)
    }