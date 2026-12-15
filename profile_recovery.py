"""Reversible app-profile quarantine, no driver operations.
Use only in a user-owned private parent directory; not safe against a hostile concurrent writer.
"""
import argparse
import json
import stat
from pathlib import Path
from gpu_lab import canonical, install, plan, sha


def inspect_state(path):
    path=Path(path)
    if path.is_symlink() or not path.is_dir(): raise ValueError('invalid state directory')
    if {p.name for p in path.iterdir()} != {'profile.json','receipt.json'}: raise ValueError('unexpected state contents')
    for p in (path/'profile.json',path/'receipt.json'):
        s=p.lstat()
        if not stat.S_ISREG(s.st_mode) or s.st_nlink!=1 or s.st_size>16384: raise ValueError('unsafe state file')
    data=(path/'profile.json').read_bytes(); receipt=json.loads((path/'receipt.json').read_bytes())
    obj=json.loads(data)
    if receipt != {'schema':1,'sha256':sha(data),'scope':'app_preferences_only'} or data!=canonical(plan(obj['device'],obj['gpu'],obj['mode'])):
        raise ValueError('state integrity check failed')
    return obj


def checkpoint(state, vault):
    state,vault=Path(state),Path(vault)
    inspect_state(state)
    if state.resolve()==vault.resolve() or state.parent.resolve()!=vault.parent.resolve(): raise ValueError('vault must be a distinct sibling on the same filesystem')
    vault.mkdir(mode=0o700,exist_ok=False)
    try: state.rename(vault/'profile-state')
    except BaseException:
        vault.rmdir(); raise
    return {'status':'QUARANTINED','checkpoint':str(vault/'profile-state'),'driver_changed':False}


def restore(vault, state):
    vault,state=Path(vault),Path(state)
    if vault.resolve()==state.resolve() or vault.parent.resolve()!=state.parent.resolve(): raise ValueError('restore target must be a distinct sibling')
    if vault.is_symlink() or not vault.is_dir() or {p.name for p in vault.iterdir()}!={'profile-state'}: raise ValueError('invalid vault')
    obj=inspect_state(vault/'profile-state')
    result=install(state,obj['device'],obj['gpu'],obj['mode'])
    return {**result,'status':'RESTORED_COPY','checkpoint_retained':True,'driver_changed':False}

# Read-only classification of interrupted operations. No automated cleanup.
def recovery_status(state, vault):
    state,vault=Path(state),Path(vault)
    def presence(p): return p.exists() or p.is_symlink()
    try:
        if state.parent.resolve()!=vault.parent.resolve() or state==vault:
            return {'status':'REFUSED','reason':'not distinct sibling paths'}
        active=inspect_state(state) if presence(state) else None
        saved=None
        if presence(vault):
            if vault.is_symlink() or not vault.is_dir(): raise ValueError('invalid vault')
            names={p.name for p in vault.iterdir()}
            if not names:
                return {'status':'EMPTY_VAULT_REVIEW','active_valid':active is not None,'automatic_mutation':False}
            if names!={'profile-state'}: raise ValueError('unexpected vault contents')
            saved=inspect_state(vault/'profile-state')
        if active is not None and saved is not None:
            status='MATCHING_COPIES' if active==saved else 'CONFLICT_REVIEW'
        elif saved is not None: status='RESTORE_AVAILABLE'
        elif active is not None: status='ACTIVE_ONLY'
        else: status='NO_CHECKPOINT'
        return {'status':status,'automatic_mutation':False,'driver_changed':False}
    except (OSError,ValueError,TypeError,KeyError):
        return {'status':'REFUSED','reason':'invalid or incomplete state','automatic_mutation':False}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('action',choices=['checkpoint','restore','status']); parser.add_argument('state',type=Path); parser.add_argument('vault',type=Path); a=parser.parse_args()
    print(json.dumps({'checkpoint':checkpoint,'restore':lambda state,vault:restore(vault,state),'status':recovery_status}[a.action](a.state,a.vault),indent=2))
