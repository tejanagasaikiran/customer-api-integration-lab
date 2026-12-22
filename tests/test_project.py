import sys,unittest; sys.path.insert(0,"src")
from lab import map_record,sync
class T(unittest.TestCase):
 def test_map(self): self.assertEqual(map_record({"id":"1","name":" A ","email":"A@B.COM","state":"ACTIVE"})["email"],"a@b.com")
 def test_retry(self): self.assertEqual(sync([{"id":"1","name":"A","email":"a@b.com","state":"active"}],{"1"})["retryable"],1)
if __name__=="__main__": unittest.main()
