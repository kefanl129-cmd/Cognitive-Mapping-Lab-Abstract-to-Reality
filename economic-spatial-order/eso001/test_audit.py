import unittest
from audit import audit,read_csv
from pathlib import Path
from tempfile import TemporaryDirectory
class Test(unittest.TestCase):
    def test_cases(self):
        h=['门店名称','POI_ID','地址','营业状态']
        a=['甲快餐','1','悦达889','营业中']
        for rows,expected in [([a,a],['1']),([a,a[:3]+['停业']],[]),([a,['甲快餐','2',*a[2:]]],[]),([a[:1]+['',*a[2:]]],[]),([a[:2]+['其他','营业中']],[])]:
            self.assertEqual(audit([h]+rows)['候选ID'],expected)
        self.assertEqual(audit([h,a,a])['完全重复记录与原记录'],[[3,2]])
        self.assertEqual(audit([h,['错列']])['异常记录号'],[2])
    def test_encoding(self):
        with TemporaryDirectory() as d:
            p=Path(d)/'sample.csv'
            for enc in ['gb18030','utf-8-sig']:
                p.write_text('店名,地址\n甲,乙',encoding=enc)
                self.assertEqual(audit(read_csv(p))['记录'][0]['名称'],'甲')
