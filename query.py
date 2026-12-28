import subprocess,json,os
from pathlib import Path
root=Path(__file__).resolve().parent
home=root/'.sandbox-home'
evidence=root/'evidence'
conf=home/'.knolo/box/knolo-mcp-shared.json'
env={'PATH':os.environ['PATH'],'HOME':str(home)}
cli=['node',str(root/'node_modules/@knolo/cli/bin/knolo.mjs')]
p=subprocess.Popen(['node', str(root/'node_modules/@knolo/mcp/bin/knolo-mcp.mjs'),'--config',str(conf)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=env)
def msg(d):
    p.stdin.write(json.dumps(d)+'\n');p.stdin.flush()
def ask(method,params={},id=1):
    msg({'jsonrpc':'2.0','id':id,'method':method,'params':params})
    while True:
        line=p.stdout.readline()
        if not line: raise RuntimeError(p.stderr.read())
        r=json.loads(line)
        if r.get('id')==id:
            if 'error' in r or r['result'].get('isError'):raise RuntimeError(r)
            return r['result']
try:
    ask('initialize',{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'retry-ledger','version':'1.0'}},1)
    msg({'jsonrpc':'2.0','method':'notifications/initialized'})
    for i,(query,slug) in enumerate([('retry reuse','retry-reuse'),('payload conflict','payload-conflict'),('unknown outcome','unknown-outcome'),('settlement evidence','settlement-evidence')],3):
        result=ask('tools/call',{'name':'knolo_search','arguments':{'query':query,'limit':1}},i)['structuredContent']
        hit=result['hits'][0]
        assert f'skills/{slug}/SKILL.md' in hit['excerpt'] and hit['match']=='all'
        bundle=evidence/f'{slug}.receipt.json'
        if bundle.exists():bundle.unlink()
        subprocess.run(cli+['receipt','export',hit['receiptId'],'--config',str(conf),'--out',str(bundle),'--redact'],env=env,check=True,capture_output=True)
        for operation in ['verify','cite']:
            output=subprocess.run(cli+['receipt',operation,str(bundle),'--pack',str(evidence/'skills.v5')],env=env,check=True,capture_output=True,text=True)
            data=json.loads(output.stdout)
            assert data['ok'] if operation=='verify' else data['version']=='knolo-verified-answer-v1'
            (evidence/f'{slug}.{operation}.json').write_text(output.stdout)
        print(f'{query}: verified and cited: {hit["receiptId"]}')
finally:
    p.terminate();p.wait(timeout=5)
