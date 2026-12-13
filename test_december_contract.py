import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from tool import capture, verify
class Contract(unittest.TestCase):
    def test_receipt_digest_cannot_mask_inconsistent_span(self):
        with TemporaryDirectory() as root:
            Path(root,'code.txt').write_text('one\ntwo\n')
            receipt=capture(root,'code.txt',1,1)
            self.assertTrue(verify(root,receipt)['ok'])
            receipt['end']=2
            self.assertEqual(verify(root,receipt),{'status':'invalid_receipt','ok':False})
