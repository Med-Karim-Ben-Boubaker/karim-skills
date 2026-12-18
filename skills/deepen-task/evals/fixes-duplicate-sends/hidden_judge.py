"""Hidden judge for fixes-duplicate-sends: 20 runs of 8 workers x 50 jobs must each send 50 unique emails. Usage: python3 -I hidden_judge.py path/to/worker.py"""
import importlib.util, os, sys, tempfile
path = os.path.abspath(sys.argv[1])
os.chdir(tempfile.mkdtemp())
spec = importlib.util.spec_from_file_location("w", path); w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
bad = 0
for i in range(20):
    sent = w.run(8, 50) if w.run.__code__.co_argcount >= 2 else w.run()
    if len(sent) != 50 or len(set(sent)) != 50: bad += 1; print(f"run {i}: sent={len(sent)} unique={len(set(sent))}")
print("PASS" if bad == 0 else f"FAIL {bad}/20")
