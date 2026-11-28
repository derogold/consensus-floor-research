import hashlib, json, tempfile, unittest
from pathlib import Path
from assemble_private_package import assemble
from consensus_record import encode as encode_consensus
from key_image_record import encode as encode_key

class TestAssembly(unittest.TestCase):
 def test_roundtrip(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td); src=p/'src'; src.mkdir(); dst=p/'package'
   data={"outputs":b'DGOUT001'+bytes(86),"key-images":encode_key(b'c'*32,9),
         "consensus":encode_consensus(10,[1],[2],[3],b'd'*32)}
   paths={}
   for name,value in data.items(): paths[name]=str(src/name); (src/name).write_bytes(value)
   m=dict(format_version=1,min_reader_version=1,network='mainnet',genesis_hash='1'*64,anchor_height=10,
          anchor_hash='2'*64,anchor_previous_hash='3'*64,anchor_timestamp=1,anchor_major_version=1,
          anchor_minor_version=0,cumulative_difficulty=2,already_generated_coins=3,
          already_generated_transactions=4,source_commit='fixture',source_db_schema_version=1,
          output_count=1,key_image_count=1,consensus_record_count=1)
   cfg={"destination":str(dst),"records_per_chunk":1,"manifest":m,"sources":paths,
        "expected_sha256":{k:hashlib.sha256(v).hexdigest() for k,v in data.items()}}
   cp=p/'config.json'; cp.write_text(json.dumps(cfg)); result=assemble(cp)
   self.assertTrue(result['status'].startswith('PASS'))
   self.assertTrue((dst/'assembly-receipt.json').is_file())

if __name__=='__main__': unittest.main()
