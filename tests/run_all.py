"""Run every current test and print one line per test.
   python3 tests/run_all.py          (all)
   python3 tests/run_all.py t68 t72  (some)"""
import subprocess, sys, re, time, os, socket
HERE = '/home/claude'
DEV = ['t53', 't55', 't56', 't57', 't58', 't59b', 't59i', 't60', 't61', 't62', 't64', 't66', 't67', 't68', 't70', 't71', 't73', 't75', 't76', 't78', 't79', 't81', 't83', 't85', 't86', 't87', 't88', 't89']
WEB = ['t72', 't80', 't82', 't84']
def up(port, d):
    s = socket.socket()
    try: s.connect(('127.0.0.1', port)); s.close(); return
    except OSError: pass
    subprocess.Popen(['python3', '-m', 'http.server', str(port)], cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
up(8765, HERE + '/gecko-house'); up(8766, HERE + '/gh-gecko')
want = sys.argv[1:] or DEV + WEB
bad = 0
for t in want:
    f = f'{HERE}/{t}.py'
    if not os.path.exists(f): print(f'{t:6} MISSING'); bad += 1; continue
    t0 = time.time()
    try:
        pr = subprocess.run(['python3', f], capture_output=True, text=True, timeout=400)
        out, err, rc = pr.stdout + pr.stderr, '', pr.returncode
    except subprocess.TimeoutExpired:
        out, err, rc = '', 'TIMEOUT', 1
    errs = re.findall(r'\berrs (\[.*?\])', out)
    bads = re.findall(r'\bbad (\[.*?\])', out)
    res = re.search(r'RESULT (\d+) / (\d+)', out)
    fails = re.findall(r'^FAIL .*', out, re.M)
    ok = rc == 0 and not err and 'Traceback' not in out and not fails and all(e == '[]' for e in errs + bads) and not (res and res.group(1) != res.group(2))
    note = (f'{res.group(1)}/{res.group(2)}' if res else ('errs ' + errs[-1][:60] if errs else 'screenshots only')) + (' ' + err if err else '') + (' Traceback' if 'Traceback' in out else '') + (' ' + fails[0][:60] if fails else '')
    bad += not ok
    print(f'{t:6} {"PASS" if ok else "FAIL"}  {time.time()-t0:5.1f}s  {note}')
print('ALL PASS' if not bad else f'{bad} FAILED')
