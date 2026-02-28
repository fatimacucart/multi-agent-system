import sys
import subprocess

def run_python(code: str, timeout_sec: int = 8):
    """
    Ejecuta Python en un subproceso, captura stdout/stderr y aplica timeout.
    """
    try:
        proc = subprocess.run(
            [sys.executable, "-c", code],
            capture_output=True,
            text=True,
            timeout=timeout_sec,
        )
        return {
            "status": "success" if proc.returncode == 0 else "error",
            "returncode": proc.returncode,
            "stdout": proc.stdout.strip(),
            "stderr": proc.stderr.strip(),
        }
    except subprocess.TimeoutExpired:
        return {"status": "error", "error": f"Timeout: {timeout_sec}s"}