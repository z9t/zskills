#!/usr/bin/env python3
"""Batch materialise iCloud dataless files and copy recovered bytes.

Usage:
  python3 icloud_per_file_materialise_copy.py SRC_DIR DEST_DIR --max-files 1000 --wait 120

This intentionally copies file contents instead of shutil.copy2 metadata preservation,
because FileProvider/iCloud files may raise OSError(22) when preserving xattrs.
"""
import argparse, json, os, shutil, subprocess, time
from pathlib import Path

TEXT_EXT={'.md','.txt','.json','.jsonl','.yaml','.yml','.toml','.py','.sh','.js','.ts','.tsx','.jsx','.css','.html','.xml','.csv','.log'}

def run(cmd, timeout=60):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=timeout)

def flags(path: Path) -> str:
    r=run(['stat','-f','%Sf %z',str(path)],10)
    return (r.stdout or r.stderr).strip()

def dataless_files(root: Path):
    r=run(['find',str(root),'-xdev','-type','f','-flags','+dataless','-print'],180)
    return [Path(x) for x in r.stdout.splitlines()]

def priority_key(root: Path, p: Path):
    rel=str(p.relative_to(root))
    score=0 if p.suffix.lower() in TEXT_EXT else 1
    if '/out/' in rel:
        score += 1
    return (score, rel)

def copy_content(src: Path, dst: Path) -> int:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with open(src,'rb') as fsrc, open(dst,'wb') as fdst:
        shutil.copyfileobj(fsrc, fdst, length=1024*1024)
    st=os.stat(src)
    os.utime(dst,(st.st_atime,st.st_mtime))
    return dst.stat().st_size

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('src_dir')
    ap.add_argument('dest_dir')
    ap.add_argument('--max-files', type=int, default=1000)
    ap.add_argument('--wait', type=int, default=120)
    args=ap.parse_args()

    src=Path(args.src_dir).expanduser()
    dest=Path(args.dest_dir).expanduser()
    dest.mkdir(parents=True, exist_ok=True)
    manifest=dest/'MANIFEST.jsonl'

    pre=dataless_files(src)
    selected=sorted(pre, key=lambda p: priority_key(src,p))[:args.max_files]
    print(json.dumps({'src':str(src),'dest':str(dest),'pre_dataless':len(pre),'selected':len(selected),'manifest':str(manifest)}), flush=True)

    with manifest.open('w') as mf:
        for i,p in enumerate(selected,1):
            try:
                r=run(['brctl','download',str(p)],20)
                if r.returncode or r.stderr:
                    mf.write(json.dumps({'type':'brctl','i':i,'rel':str(p.relative_to(src)),'rc':r.returncode,'stderr':r.stderr[:500]},ensure_ascii=False)+'\n')
            except Exception as e:
                mf.write(json.dumps({'type':'brctl_error','i':i,'rel':str(p.relative_to(src)),'error':repr(e)},ensure_ascii=False)+'\n')
            if i % 100 == 0:
                print(json.dumps({'requested':i}), flush=True)

        print(json.dumps({'requested_total':len(selected),'wait_seconds':args.wait}), flush=True)
        time.sleep(args.wait)

        copied=still=errors=bytes_total=0
        for p in selected:
            rel=p.relative_to(src)
            try:
                fl=flags(p)
                if 'dataless' in fl.split()[0].split(','):
                    still += 1
                    mf.write(json.dumps({'type':'still_dataless','rel':str(rel),'flags':fl},ensure_ascii=False)+'\n')
                    continue
                sz=copy_content(p, dest/rel)
                copied += 1; bytes_total += sz
                mf.write(json.dumps({'type':'file','rel':str(rel),'bytes':sz,'source_flags':fl},ensure_ascii=False)+'\n')
            except Exception as e:
                errors += 1
                mf.write(json.dumps({'type':'copy_error','rel':str(rel),'error':repr(e)},ensure_ascii=False)+'\n')

        post=len(dataless_files(src))
        summary={'type':'summary','selected':len(selected),'copied':copied,'still_dataless_selected':still,'errors':errors,'bytes':bytes_total,'post_dataless_total':post,'delta_total':len(pre)-post}
        mf.write(json.dumps(summary)+'\n')
        print(json.dumps(summary), flush=True)

if __name__ == '__main__':
    main()
