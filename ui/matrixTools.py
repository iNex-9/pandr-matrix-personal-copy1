import os
import signal
import subprocess
import sys
import threading
import time

from utils.error_logging import configure_error_logging

logger = configure_error_logging(__name__)

matrixCommand = [sys.executable, '-m', 'matrix.matrixControl']
if os.geteuid() != 0:
    matrixCommand = ['sudo', '-H', *matrixCommand]

matrixProc = subprocess.Popen(matrixCommand,
                              stdin=subprocess.PIPE,
                              text=True,
                              bufsize=1)
_shutdown_requested = False


def _watch_matrix_process():
    while matrixProc.poll() is None:
        time.sleep(0.25)
    if not _shutdown_requested:
        logger.error(
            "Matrix worker exited unexpectedly with status %s",
            matrixProc.returncode,
        )


threading.Thread(target=_watch_matrix_process, daemon=True).start()

def controlMatrix(args):
    global matrixProc

    if matrixProc.poll() is not None:
        raise RuntimeError(f"Matrix process exited with status {matrixProc.returncode}.")
    if matrixProc.stdin is None:
        raise RuntimeError("Matrix process input is unavailable.")
    matrixProc.stdin.write(args + '\n')


def quitMatrix():
    global _shutdown_requested
    _shutdown_requested = True
    matrixProc.send_signal(signal.SIGINT) # This is extremely poor practice, and should be fixed

def dispClock():
    controlMatrix('clock')
