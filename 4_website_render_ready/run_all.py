from pathlib import Path
import subprocess, sys, time, urllib.request, webbrowser

ROOT=Path(__file__).resolve().parent
ORIGINAL='--voila' in sys.argv
NO_BROWSER='--no-browser' in sys.argv
apps=[('da1_clt_video_web','main:app',8001),('da2_student_score_dashboard','main:app',8002),('da3_linear_regression_practice','local_web:app',8003),('da4_csv_mini_dashboard','local_web:app',8004)]
processes=[]
try:
    subprocess.run([sys.executable,'train_model.py'],cwd=ROOT/apps[2][0],check=True)
    for d,module,port in apps:
        if ORIGINAL and port>=8003:
            args=[sys.executable,'-m','voila','app.ipynb' if port==8003 else 'dashboard.ipynb','--no-browser',f'--port={port}','--Voila.ip=127.0.0.1']
        else:
            args=[sys.executable,'-m','uvicorn',module,'--host','127.0.0.1','--port',str(port)]
        p=subprocess.Popen(args,cwd=ROOT/d); processes.append(p)
    pending={p:port for p,(_,_,port) in zip(processes,apps)}
    for _ in range(120):
        for p,port in list(pending.items()):
            if p.poll() is not None: raise RuntimeError(f'DA{port-8000} dung dot ngot; xem log tren man hinh.')
            try:
                path='/health' if port<=8002 else '/'
                with urllib.request.urlopen(f'http://127.0.0.1:{port}{path}',timeout=2) as response:
                    if response.status!=200:continue
                del pending[p]
                print(f'DA{port-8000}: http://127.0.0.1:{port}/',flush=True)
                if not NO_BROWSER: webbrowser.open(f'http://127.0.0.1:{port}/')
            except (OSError,TimeoutError):pass
        if not pending:break
        time.sleep(.5)
    if pending: raise RuntimeError('Khong the khoi dong day du. Xem log tren man hinh.')
    print('4 website dang chay. Nhan Ctrl+C de dung.',flush=True)
    while all(p.poll() is None for p in processes):time.sleep(1)
except KeyboardInterrupt:pass
finally:
    for p in processes:
        if p.poll() is None:p.terminate()
    for p in processes:
        try:p.wait(timeout=5)
        except subprocess.TimeoutExpired:p.kill()
