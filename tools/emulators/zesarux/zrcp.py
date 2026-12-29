import socket,subprocess,time,os,re
_EXE=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','external','ZEsarUX','zesarux.exe'))
import shutil
ZB=os.environ.get("ZESARUX_BIN") or (_EXE if os.name=='nt' else shutil.which('zesarux') or _EXE)   # Windows: the exe of external/ZEsarUX; elsewhere set ZESARUX_BIN to your build
TIMEOUT=float(os.environ.get('ZRCP_TIMEOUT','120'))   # seconds to wait for an answer (the Windows exe can be slow)
class Z:
    def __init__(s,args=(),port=10000,vo='null'):
        s.p=subprocess.Popen([ZB,'--noconfigfile',*(['--vo',vo] if vo else []),'--ao','null','--machine','ZX80','--enable-remoteprotocol','--remoteprotocol-port',str(port),*args],
            cwd=os.path.dirname(ZB),stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        for _ in range(100):
            try: s.s=socket.create_connection(('127.0.0.1',port),timeout=TIMEOUT); break
            except OSError: time.sleep(0.1)
        s.f=s.s.makefile('rwb',buffering=0); s.read_until()
    def read_until(s,end=b'command> '):
        b=b''
        while True:
            m=re.search(rb'command(@cpu-step)?> $',b)
            if m: return b[:m.start()].decode(errors='replace')
            c=s.s.recv(65536)
            if not c: return b.decode(errors='replace')
            b+=c
    def cmd(s,c):
        s.s.sendall((c+'\n').encode()); return s.read_until()
    def close(s):
        try: s.s.sendall(b'exit-emulator\n')
        except Exception: pass
        try: return s.p.wait(20)
        except Exception: s.p.kill(); return -9
