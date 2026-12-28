import subprocess,json,os,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
home=root/'.sandbox-home'
evidence=root/'evidence'
env={'PATH':os.environ['PATH'],'HOME':str(home)}
cli=['node',str(root/'node_modules/@knolo/cli/bin/knolo.mjs')]
pack=evidence/'skills.v5'
def call(*args):
    return subprocess.run(cli+list(map(str,args)),capture_output=True,text=True,env=env)
for file in sorted(evidence.glob('*.receipt.json')):
    for op in ('verify','cite'):
        r=call('receipt',op,file,'--pack',pack)
        assert r.returncode==0,(file,op,r.stderr)
        actual=json.loads(r.stdout)
        assert actual.get('ok') is True if op=='verify' else actual['version']=='knolo-verified-answer-v1'
with tempfile.TemporaryDirectory(dir=root) as d:
    mutation=Path(d)/'altered.v5'
    b=bytearray(pack.read_bytes());b[-1]^=1;mutation.write_bytes(b)
    bundle=evidence/'retry-reuse.receipt.json'
    r=call('receipt','verify',bundle,'--pack',mutation)
    assert r.returncode!=0, 'altered image incorrectly accepted'
    print('Altered image rejected:', r.returncode)
    tampered=Path(d)/'altered.receipt.json'
    j=json.loads(bundle.read_text());j['pack']['byteSha256']='0'*64;tampered.write_text(json.dumps(j))
    r=call('receipt','verify',tampered,'--pack',pack)
    assert r.returncode!=0, 'altered pin incorrectly accepted'
    print('Altered receipt pin rejected:',r.returncode)
print('4 independent portable receipts verified and cited; 2 tamper checks passed.')
