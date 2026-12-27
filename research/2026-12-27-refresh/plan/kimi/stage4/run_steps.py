import subprocess, pathlib
HR="/Users/shafqat/projects/valuerank-ember11/e3-anthropic/hr-venv/bin/hyperresearch"
VAULT=pathlib.Path(__file__).resolve().parent/"hr-vault"; TAG="plan-allowance-kimi-eb57d3"
for st in ["1","2","3","4","5","6","7","8","9","10","11","12","13","14","14.5","15","16"]:
    r=subprocess.run([HR,"run","step",TAG,st,"--status","done"],cwd=str(VAULT),capture_output=True,text=True,timeout=120)
    print(st, r.returncode, (r.stdout+r.stderr).strip()[:200])
