"""Stage code as the Kaggle dataset `pivot-code` and push a kernel for one phase.
Usage: python kaggle/push.py logprob|cot   (needs KAGGLE_USERNAME and KAGGLE_API_TOKEN in the environment)"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
phase = sys.argv[1]
extra = sys.argv[2] if len(sys.argv) > 2 else ''
user = os.environ["KAGGLE_USERNAME"]
tag = os.environ.get("KTAG", "")
stage = root / "kaggle" / "_stage"
code = stage / "code"
kern = root / "kaggle" / f"_kernel_{phase}"
for d in (stage, kern):
    shutil.rmtree(d, ignore_errors=True)
code.mkdir(parents=True)
kern.mkdir(parents=True)
for f in ("config.yaml", "kaggle_run.py"):
    shutil.copy(root / f, code / f)
shutil.copytree(root / "pivot", code / "pivot", ignore=shutil.ignore_patterns("__pycache__"))
json.dump({"title": "pivot-code", "id": f"{user}/pivot-code", "licenses": [{"name": "CC0-1.0"}]},
          open(code / "dataset-metadata.json", "w"))
py = [sys.executable, "-m", "kaggle"]
r = subprocess.run(py + ["datasets", "version", "-p", str(code), "-m", f"code for {phase}", "--dir-mode", "zip"],
                   capture_output=True, text=True)
if r.returncode != 0 or "error" in (r.stdout + r.stderr).lower():
    r = subprocess.run(py + ["datasets", "create", "-p", str(code), "--dir-mode", "zip"], capture_output=True, text=True)
print((r.stdout + r.stderr).strip()[-400:])

cells = [
    "!nvidia-smi",
    "!pip install -q -U transformers accelerate bitsandbytes pyyaml scipy",
    "import os, shutil\nos.environ['HF_HOME']='/kaggle/tmp/hf'\ntry:\n    from kaggle_secrets import UserSecretsClient\n"
    "    os.environ['HF_TOKEN']=UserSecretsClient().get_secret('HF_TOKEN')\nexcept Exception:\n    pass\n"
    "import glob\nsrc=os.path.dirname(glob.glob('/kaggle/input/**/kaggle_run.py',recursive=True)[0])\n"
    "print('code at',src)\nshutil.copytree(src,'/kaggle/tmp/code',dirs_exist_ok=True)\n"
    "import zipfile\nif not os.path.isdir('/kaggle/tmp/code/pivot'):\n"
    "    zipfile.ZipFile('/kaggle/tmp/code/pivot.zip').extractall('/kaggle/tmp/code/pivot')\n"
    "print(os.listdir('/kaggle/tmp/code'))",
    f"!cd /kaggle/tmp/code && python kaggle_run.py --config config.yaml --out /kaggle/working/data --phase {phase} {extra}",
]
nb = {"cells": [{"cell_type": "code", "metadata": {}, "source": c, "outputs": [], "execution_count": None} for c in cells],
      "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}},
      "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open(kern / "pivot_run.ipynb", "w"), indent=1)
json.dump({"id": f"{user}/pivot-pilot-{phase}{tag}", "title": f"pivot pilot {phase}{tag}", "code_file": "pivot_run.ipynb",
           "language": "python", "kernel_type": "notebook", "is_private": True, "enable_gpu": True,
           "enable_internet": True, "dataset_sources": [f"{user}/pivot-code"], "competition_sources": [],
           "kernel_sources": [], "model_sources": []}, open(kern / "kernel-metadata.json", "w"))
r = subprocess.run(py + ["kernels", "push", "-p", str(kern), "--accelerator", "NvidiaTeslaT4"], capture_output=True, text=True)
print((r.stdout + r.stderr).strip()[-600:])
sys.exit(r.returncode)
