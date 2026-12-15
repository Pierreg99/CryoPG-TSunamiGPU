import unittest
from gpu_lab import load_profiles, select

class Profiles(unittest.TestCase):
    def test_unique(self):
        profiles = load_profiles()
        self.assertEqual(len(profiles), len({p['id'] for p in profiles}))
    def test_redmi(self):
        self.assertEqual(select('Redmi Note 12 Pro 5G', 'Mali-G68 MC4')['soc'], 'MediaTek Dimensity 1080')
    def test_pad(self):
        self.assertEqual(select('Xiaomi Pad 7', 'Adreno 732')['status'], 'UNTESTED_ON_DEVICE')
    def test_wrong_gpu(self):
        with self.assertRaises(ValueError):
            select('Redmi Note 12 Pro 5G', 'Adreno 732')
    def test_wrong_model(self):
        with self.assertRaises(ValueError):
            select('Xiaomi Pad 7 Pro', 'Adreno 732')
    def test_no_test_claims(self):
        self.assertTrue(all(p['status'] == 'UNTESTED_ON_DEVICE' for p in load_profiles()))
    def test_desktop(self):
        self.assertEqual(select('NVIDIA GeForce GTX 1050','GeForce GTX 1050')['platform'], 'Windows/Linux')
