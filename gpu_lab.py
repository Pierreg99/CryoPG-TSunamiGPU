#!/usr/bin/env python3
"""Non-invasive GPU catalog, diagnostics, app-profile transactions and benchmark reports."""
import argparse
import hashlib
import json
import math
import os
import platform
import re
import shutil
import statistics
import subprocess
import tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
MODES = {'eco': (30, .65), 'balanced': (60, .85), 'gaming': (90, .85), 'quality': (60, 1.0)}

def load_profiles():
    return [json.loads(p.read_text(encoding='utf-8')) for p in sorted((ROOT/'profiles').glob('*.json'))]

def select(device, gpu):
    matches = [p for p in load_profiles() if p['device'].casefold() == device.casefold() and p['gpu'].casefold() == gpu.casefold()]
    if len(matches) != 1:
        raise ValueError('No unique exact device/GPU match; no profile selected.')
    return matches[0]

def plan(device, gpu, mode):
    p = select(device, gpu)
    fps, scale = MODES[mode]
    return {'schema': 1, 'profile_id': p['id'], 'device':p['device'], 'gpu':p['gpu'], 'mode':mode,
            'target_fps': min(fps, max(p['suggested_app_fps_caps'])), 'render_scale':scale,
            'status':'UNTESTED_ON_DEVICE','scope':'app_preferences_only','driver':p['default_driver']}

def catalog():
    return json.loads((ROOT/'backends.json').read_text(encoding='utf-8'))

def probe(root=Path('/sys/class/drm')):
    cards=[]
    for path in sorted(root.glob('card[0-9]*')):
        if not re.fullmatch(r'card\d+',path.name): continue
        d=path/'device'; entry={'card':path.name}
        for k in ('vendor','device','subsystem_vendor','subsystem_device'):
            try: entry[k]=(d/k).read_text().strip()
            except OSError: pass
        try: entry['kernel_driver']=(d/'driver').resolve(strict=True).name
        except OSError: pass
        cards.append(entry)
    return {'os':platform.system(),'machine':platform.machine(),'drm_cards':cards,'status':'DETECTED' if cards else 'NOT_DETECTED', 'tools':{x:bool(shutil.which(x)) for x in ('vulkaninfo','adb','nvidia-smi','glxinfo')}}

def adb_probe(serial=None):
    exe=shutil.which('adb')
    if not exe: return {'status':'NOT_RUN','reason':'adb unavailable'}
    if serial and not re.fullmatch(r'[A-Za-z0-9_.:-]+',serial): raise ValueError('Invalid serial')
    base=[exe]+(['-s',serial] if serial else [])
    props={}
    for k in ('ro.product.model','ro.product.device','ro.build.version.release','ro.build.version.sdk','ro.soc.model','ro.hardware.egl','ro.hardware.vulkan'):
        try: r=subprocess.run(base+['shell','getprop',k],capture_output=True,text=True,timeout=10,check=True)
        except (OSError,subprocess.SubprocessError): return {'status':'NOT_RUN','reason':'ADB device unavailable or unauthorized'}
        props[k]=r.stdout.strip()
    return {'status':'OBSERVED_PROPERTIES','properties':props,'gpu_compatibility':'UNVERIFIED'}

def canonical(obj): return (json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
def sha(data): return hashlib.sha256(data).hexdigest()

def install(state, device, gpu, mode):
    # Exclusive directory ownership; no existing file or system driver is overwritten.
    data=canonical(plan(device,gpu,mode)); state=Path(state)
    state.mkdir(mode=0o700,parents=False,exist_ok=False)
    try:
        (state/'profile.json').write_bytes(data)
        (state/'receipt.json').write_bytes(canonical({'schema':1,'sha256':sha(data),'scope':'app_preferences_only'}))
    except BaseException:
        for name in ('profile.json','receipt.json'):
            (state/name).unlink(missing_ok=True)
        state.rmdir(); raise
    return {'status':'PROFILE_EXPORTED','state':str(state),'sha256':sha(data)}

def rollback(state):
    state=Path(state)
    from profile_recovery import inspect_state
    inspect_state(state)
    p=state/'profile.json'; r=state/'receipt.json'
    p.unlink(); r.unlink(); state.rmdir()
    return {'status':'PROFILE_REMOVED','system_driver_changed':False}

def summarize(samples):
    if len(samples)<3 or any(isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or v<=0 for v in samples): raise ValueError('Need >=3 finite positive frame times (ms)')
    s=sorted(samples); p95=s[math.ceil(.95*len(s))-1]; avg=statistics.mean(s)
    return {'frames':len(s),'mean_ms':avg,'median_ms':statistics.median(s),'p95_ms':p95,'aggregate_fps':1000/avg}

def compare(a,b):
    # Only matched externally supplied measurements; no hardware or provenance assertion.
    fields=('device','gpu','driver','workload','resolution','thermal_policy','settings')
    if any(k not in a or k not in b or a[k]!=b[k] for k in fields): raise ValueError('Incomparable workload metadata')
    x,y=summarize(a['frame_ms']),summarize(b['frame_ms'])
    return {'baseline':x,'candidate':y,'fps_delta_percent':100*(y['aggregate_fps']/x['aggregate_fps']-1),'status':'USER_SUPPLIED_UNVERIFIED'}

def main():
    parser=argparse.ArgumentParser(description=__doc__); sub=parser.add_subparsers(dest='command',required=True)
    for n in ('list','catalog','probe'): sub.add_parser(n)
    for n in ('match','plan','install'):
        p=sub.add_parser(n); p.add_argument('--device',required=True); p.add_argument('--gpu',required=True)
        if n!='match': p.add_argument('--mode',choices=MODES,default='balanced')
        if n=='install': p.add_argument('--state',type=Path,required=True)
    p=sub.add_parser('rollback'); p.add_argument('--state',type=Path,required=True)
    p=sub.add_parser('adb-probe'); p.add_argument('--serial')
    p=sub.add_parser('compare'); p.add_argument('baseline',type=Path); p.add_argument('candidate',type=Path)
    a=parser.parse_args()
    try:
        if a.command=='list': r=load_profiles()
        elif a.command=='catalog': r=catalog()
        elif a.command=='probe': r=probe()
        elif a.command=='adb-probe': r=adb_probe(a.serial)
        elif a.command=='match': r=select(a.device,a.gpu)
        elif a.command=='plan': r=plan(a.device,a.gpu,a.mode)
        elif a.command=='install': r=install(a.state,a.device,a.gpu,a.mode)
        elif a.command=='rollback': r=rollback(a.state)
        else: r=compare(json.loads(a.baseline.read_text()),json.loads(a.candidate.read_text()))
    except (ValueError,OSError,KeyError,TypeError) as e: parser.error(str(e))
    print(json.dumps(r,indent=2,ensure_ascii=False,allow_nan=False))
if __name__=='__main__': main()
