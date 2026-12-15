import json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from gpu_lab import plan, install, rollback, probe, adb_probe, summarize, compare, catalog, load_profiles
D='Redmi Note 12 Pro 5G'; G='Mali-G68 MC4'
class Engine(unittest.TestCase):
    def test_modes(self):
        self.assertEqual(plan(D,G,'gaming')['target_fps'],60)
        self.assertEqual(plan('Xiaomi Pad 7','Adreno 732','gaming')['target_fps'],90)
    def test_install_rollback(self):
        with tempfile.TemporaryDirectory() as p:
            path=Path(p)/'state'; install(path,D,G,'eco'); self.assertTrue(path.is_dir()); rollback(path); self.assertFalse(path.exists())
    def test_existing(self):
        with tempfile.TemporaryDirectory() as p:
            with self.assertRaises(FileExistsError): install(Path(p),D,G,'eco')
    def test_tampering(self):
        with tempfile.TemporaryDirectory() as p:
            path=Path(p)/'state'; install(path,D,G,'eco'); (path/'profile.json').write_text('{}')
            with self.assertRaises(ValueError): rollback(path)
            self.assertTrue(path.exists())
    def test_unrelated(self):
        with tempfile.TemporaryDirectory() as p:
            path=Path(p)/'state'; install(path,D,G,'eco'); (path/'extra').touch()
            with self.assertRaises(ValueError): rollback(path)
    @unittest.skipIf(__import__("os").name=="nt", "symlink privileges vary on Windows")
    def test_symlink(self):
        with tempfile.TemporaryDirectory() as p:
            path=Path(p)/'state'; install(path,D,G,'eco'); link=Path(p)/'link'; link.symlink_to(path,target_is_directory=True)
            with self.assertRaises(ValueError): rollback(link)
    def test_probe(self):
        with tempfile.TemporaryDirectory() as p:
            d=Path(p)/'card0'/'device'; d.mkdir(parents=True); (d/'vendor').write_text('0x10de'); (d/'device').write_text('0x1c81')
            self.assertEqual(probe(Path(p))['drm_cards'][0]['vendor'],'0x10de')
    def test_empty_probe(self):
        with tempfile.TemporaryDirectory() as p: self.assertEqual(probe(Path(p))['status'],'NOT_DETECTED')
    def test_adb_missing(self):
        with patch('gpu_lab.shutil.which',return_value=None): self.assertEqual(adb_probe()['status'],'NOT_RUN')
    def test_benchmark(self): self.assertEqual(summarize([10,10,10])['aggregate_fps'],100)
    def test_invalid_benchmark(self):
        for values in ([1,2], [0,1,2], [1,2,float('nan')], [1,2,True]):
            with self.assertRaises(ValueError): summarize(values)
    def test_compare(self):
        a={k:'same' for k in ('device','gpu','driver','workload','resolution','thermal_policy','settings')}; a['frame_ms']=[20]*3
        b={**a,'frame_ms':[10]*3}; self.assertEqual(compare(a,b)['fps_delta_percent'],100)
        with self.assertRaises(ValueError): compare(a,{**b,'resolution':'different'})
    def test_catalog(self): self.assertEqual(len(catalog()),12)
    def test_profiles(self):
        self.assertGreaterEqual(len(load_profiles()),30)
        self.assertTrue(all(p['suggested_app_fps_caps'] for p in load_profiles()))
