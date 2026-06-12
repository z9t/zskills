#!/usr/bin/env bash
# Enumerate ~/Library/Mobile Documents app containers, run brctl download on each,
# and report dataless-count deltas. Intended for iCloud salvage assessment.
set -u
TS=$(date +%Y%m%d_%H%M%S)
OUT="/tmp/mobile_documents_appwide_pull_${TS}.txt"
ERR="/tmp/mobile_documents_appwide_pull_${TS}.err"
exec > >(tee "$OUT") 2> >(tee "$ERR" >&2)

echo "timestamp: $(date)"
echo "host: $(hostname)"
echo "user: $(whoami)"
echo "out: $OUT"
echo "err: $ERR"

python3 - <<'PY'
import os, subprocess, json, time
root=os.path.expanduser('~/Library/Mobile Documents')

def norm(x):
    if x is None:
        return ''
    if isinstance(x, bytes):
        return x.decode('utf-8', 'replace')
    return x

def run(cmd, timeout):
    try:
        p=subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=timeout)
        return p.returncode, norm(p.stdout), norm(p.stderr), False
    except subprocess.TimeoutExpired as e:
        return None, norm(e.stdout), norm(e.stderr), True

def dataless_count(path, timeout=12):
    rc,out,err,to=run(['find',path,'-xdev','-type','f','-flags','+dataless','-print'], timeout)
    return {'count':out.count('\n'), 'timeout':to, 'rc':rc, 'stderr_lines':err.count('\n')}

if not os.path.isdir(root):
    print(json.dumps({'error':'missing root','root':root}))
    raise SystemExit(0)

children=[os.path.join(root,n) for n in sorted(os.listdir(root)) if os.path.isdir(os.path.join(root,n))]
print(json.dumps({'root':root,'children':len(children)}), flush=True)

pre=[]
for p in children:
    r=dataless_count(p); r['name']=os.path.basename(p); pre.append(r)
print('PRE_TOP_DATALESS')
for r in sorted(pre, key=lambda x:x['count'], reverse=True)[:40]:
    print(json.dumps(r), flush=True)

print('BRCTL_CHILD_PULLS_START', time.ctime(), flush=True)
results=[]
for p in children:
    rc,out,err,to=run(['brctl','download',p], 25)
    results.append({'name':os.path.basename(p),'rc':rc,'timeout':to,'stdout_lines':out.count('\n'),'stderr_lines':err.count('\n'),'stderr_head':err[:500]})
print('BRCTL_RESULTS')
for r in results:
    print(json.dumps(r), flush=True)
print('BRCTL_CHILD_PULLS_END', time.ctime(), flush=True)

time.sleep(20)
post=[]
for p in children:
    r=dataless_count(p); r['name']=os.path.basename(p); post.append(r)
print('POST_TOP_DATALESS')
for r in sorted(post, key=lambda x:x['count'], reverse=True)[:40]:
    print(json.dumps(r), flush=True)

print('DELTA_TOP')
pre_map={r['name']:r['count'] for r in pre}
for r in sorted(post, key=lambda x: pre_map.get(x['name'],0)-x['count'], reverse=True)[:40]:
    print(json.dumps({'name':r['name'],'pre':pre_map.get(r['name'],0),'post':r['count'],'delta':pre_map.get(r['name'],0)-r['count'],'timeout':r['timeout']}), flush=True)

print('SUMMARY')
print(json.dumps({
    'brctl_results': len(results),
    'brctl_nonzero': sum(1 for x in results if x.get('rc') not in (0,None)),
    'brctl_timeouts': sum(1 for x in results if x.get('timeout')),
    'pre_dataless_sum_top40': sum(x.get('count',0) for x in pre),
    'post_dataless_sum_top40': sum(x.get('count',0) for x in post),
    'positive_delta_count': sum(1 for x in post if pre_map.get(x['name'],0)-x.get('count',0) > 0),
}, sort_keys=True), flush=True)
PY

echo 'recent iCloud materialisation/network signals:'
log show --last 12m --style compact --predicate 'process == "bird" OR process == "cloudd" OR process == "fileproviderd"' 2>/dev/null \
  | egrep -i 'Error Domain=NSURLErrorDomain Code=-1003|RetryableNetworkingError|MaterializationError|downloadCancelled|materializationFailed|download' \
  | tail -80 || true

echo "done: $(date)"
