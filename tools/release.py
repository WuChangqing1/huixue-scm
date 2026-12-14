import argparse, hashlib, json, shutil, subprocess, sys, tempfile, time, zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "artifacts"
RUN = ROOT / ".runtime"

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def manifest(tag):
    if not __import__("re").fullmatch(r"v\d+\.\d+\.\d+", tag):
        raise ValueError("invalid release tag")
    z = ART / f"huixue-{tag}.zip"
    m = ART / f"huixue-{tag}.json"
    return z, m

def build(tag):
    z, m = manifest(tag); ART.mkdir(exist_ok=True)
    commit = git("rev-parse", f"refs/tags/{tag}^{{commit}}")
    if z.exists() or m.exists():
        verify(tag); print("Existing immutable artifact verified"); return
    with tempfile.TemporaryDirectory() as td:
        temp = Path(td) / "artifact.zip"
        subprocess.run(["git", "archive", "--format=zip", "-o", str(temp), commit], cwd=ROOT, check=True)
        with zipfile.ZipFile(temp) as package:
            package.extractall(Path(td) / "source")
        source = Path(td) / "source"
        subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], cwd=source, check=True)
        subprocess.run([sys.executable, "tools/smoke.py", tag[1:]], cwd=source, check=True)
        shutil.copy2(temp, z)
    data = {"tag":tag, "commit":commit, "artifact":z.name, "sha256":sha(z), "built_at":datetime.now(timezone.utc).isoformat(), "requirements": ["REQ-001"] if tag.startswith("v1.") else ["REQ-001","REQ-002","REQ-003","REQ-004","REQ-005"], "change_requests":["CR-001"] if tag == "v2.0.1" else []}
    m.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(m.read_text(encoding="utf-8"))

def verify(tag):
    z, m = manifest(tag); data = json.loads(m.read_text(encoding="utf-8"))
    if data["tag"] != tag or data["artifact"] != z.name or data["sha256"] != sha(z) or data["commit"] != git("rev-parse", f"refs/tags/{tag}^{{commit}}"):
        raise RuntimeError("artifact integrity or tag mismatch")
    # Verify archive content against the locally trusted Git tag, not merely the editable manifest.
    with tempfile.TemporaryDirectory() as td:
        expected = Path(td) / "expected.zip"
        subprocess.run(["git", "archive", "--format=zip", "-o", str(expected), data["commit"]], cwd=ROOT, check=True)
        with zipfile.ZipFile(expected) as a, zipfile.ZipFile(z) as b:
            if sorted(a.namelist()) != sorted(b.namelist()) or any(a.read(n) != b.read(n) for n in a.namelist()):
                raise RuntimeError("archive contents differ from Git tag")
    print(f"VERIFY PASS {tag} {data['sha256']}")
    return z, data

def deploy(tag, env, rollback=False):
    start = time.monotonic(); z, data = verify(tag)
    RUN.mkdir(exist_ok=True)
    pointer = RUN / f"{env}.json"
    previous = json.loads(pointer.read_text(encoding="utf-8")) if pointer.exists() else None
    if env == "prod" and not rollback:
        tested = json.loads((RUN / "test.json").read_text(encoding="utf-8"))
        if tested["sha256"] != data["sha256"] or tested["tag"] != tag:
            raise RuntimeError("production must use the tested artifact")
    if rollback and (not previous or previous.get("previous_tag") != tag):
        raise RuntimeError("rollback target must be the previous deployed tag")
    folder = RUN / env / "releases"
    folder.mkdir(parents=True, exist_ok=True)
    src = Path(tempfile.mkdtemp(prefix=tag + "-", dir=folder))
    try:
        with zipfile.ZipFile(z) as archive:
            archive.extractall(src)
        subprocess.run([sys.executable, "tools/smoke.py", tag[1:]], cwd=src, check=True)
    except Exception:
        shutil.rmtree(src)
        raise
    # Atomically switch the simulated environment to the actual extracted release directory.
    result = {"directory":src.relative_to(RUN).as_posix(),"environment":env,"tag":tag,"sha256":data["sha256"],"commit":data["commit"],"previous_tag":previous["tag"] if previous else None,"action":"rollback" if rollback else "deploy","elapsed_seconds":round(time.monotonic()-start,3),"timestamp":datetime.now(timezone.utc).isoformat()}
    temp = pointer.with_suffix(".tmp"); temp.write_text(json.dumps(result, indent=2), encoding="utf-8"); temp.replace(pointer)
    with (RUN / "audit.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(result) + "\n")
    print(json.dumps(result, indent=2))
    if rollback:
        print("ROLLBACK SLA PASS" if result["elapsed_seconds"] <= 1800 else "ROLLBACK SLA FAIL")

def serve(env, port):
    active = json.loads((RUN / f"{env}.json").read_text(encoding="utf-8"))
    z, data = verify(active["tag"])
    if active["sha256"] != data["sha256"]:
        raise RuntimeError("deployment pointer mismatch")
    src = RUN / active["directory"]
    with zipfile.ZipFile(z) as archive:
        for entry in archive.infolist():
            if not entry.is_dir() and (src / entry.filename).read_bytes() != archive.read(entry):
                raise RuntimeError("deployed file differs from artifact")
    print(f"ACTIVE {env} {active['tag']} {src}", flush=True)
    subprocess.run([sys.executable, "app.py", "--port", str(port)], cwd=src, check=True)

def backup(destination):
    target = Path(destination).resolve()
    if target == ROOT or ROOT in target.parents:
        raise ValueError("backup location must be outside the repository")
    target.mkdir(parents=True, exist_ok=False)
    subprocess.run(["git", "bundle", "create", str(target / "huixue.bundle"), "--all"], cwd=ROOT, check=True)
    subprocess.run(["git", "bundle", "verify", str(target / "huixue.bundle")], cwd=ROOT, check=True)
    if ART.exists(): shutil.copytree(ART, target / "artifacts")
    if RUN.exists(): shutil.copytree(RUN, target / "runtime-records")
    print(f"BACKUP PASS {target}")

if __name__ == "__main__":
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("build", "verify", "rollback"):
        sub.add_parser(name).add_argument("tag")
    d = sub.add_parser("deploy"); d.add_argument("tag"); d.add_argument("env", choices=["test", "prod"])
    sub.add_parser("backup").add_argument("destination")
    serve_parser = sub.add_parser("serve"); serve_parser.add_argument("env", choices=["test", "prod"]); serve_parser.add_argument("--port", type=int, default=8000)
    a = p.parse_args()
    if a.cmd == "build": build(a.tag)
    elif a.cmd == "verify": verify(a.tag)
    elif a.cmd == "deploy": deploy(a.tag,a.env)
    elif a.cmd == "rollback": deploy(a.tag,"prod",True)
    elif a.cmd == "serve": serve(a.env,a.port)
    else: backup(a.destination)
