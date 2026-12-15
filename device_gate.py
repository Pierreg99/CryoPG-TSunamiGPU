"""Conservative device identity assessment, not driver certification."""
import argparse
import json
import re
from pathlib import Path

TARGETS = {
    'redmi note 12 pro 5g': (0x13b5, r'Mali-G68(?:\s+MC4)?', 'PanVK'),
    'xiaomi pad 7': (0x5143, r'Adreno\s*(?:\(TM\)\s*)?732', 'Turnip'),
}

def assess(report):
    result={'status':'UNVERIFIED','driver_change_allowed':False,'hardware_test_verified':False}
    if not isinstance(report,dict): return {**result,'reason':'invalid report'}
    manufacturer=report.get('manufacturer'); model=report.get('model')
    if not isinstance(manufacturer,str) or not isinstance(model,str) or manufacturer.strip().casefold() not in ('xiaomi','redmi') or model.strip().casefold() not in TARGETS:
        return {**result,'reason':'unknown exact model/vendor'}
    vendor, pattern, backend=TARGETS[model.strip().casefold()]
    result['research_backend']=backend
    if not all(isinstance(report.get(k),str) and report[k].strip() for k in ('os_build','gpu_name','driver_version')):
        return {**result,'reason':'missing identity metadata'}
    if type(report.get('vendor_id')) is not int or report['vendor_id']!=vendor or not re.fullmatch(pattern,report['gpu_name'].strip(),re.I):
        return {**result,'reason':'GPU vendor/name mismatch'}
    if type(report.get('device_type')) is not int or report['device_type'] not in (1,2):
        return {**result,'reason':'not an integrated/discrete GPU'}
    if type(report.get('queue_result')) is not int or report['queue_result']!=0:
        return {**result,'reason':'queue smoke failed or missing'}
    return {**result,'status':'REPORTED_IDENTITY_AND_QUEUE_MATCH','reason':'untrusted input; no physical test independently verified'}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('report',type=Path); args=parser.parse_args()
    print(json.dumps(assess(json.loads(args.report.read_text())),indent=2))
