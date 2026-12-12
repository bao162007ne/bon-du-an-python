from pathlib import Path
import importlib.util
import ast
import io
import unittest

ROOT = Path(__file__).resolve().parent

def load(folder):
    spec = importlib.util.spec_from_file_location(folder, ROOT/folder/'logic.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class TestProjects(unittest.TestCase):
    def test_syntax_and_video(self):
        for path in ROOT.rglob('*.py'):
            ast.parse(path.read_text(encoding='utf-8'))
        video = (ROOT/'da1_clt/clt_simulation.mp4').read_bytes()
        self.assertEqual(video[4:8], b'ftyp')
        self.assertGreater(len(video), 1000)

    def test_scores(self):
        from matplotlib import pyplot as plt
        a = load('da2_diem_sinh_vien'); df = a.load_and_clean_data()
        self.assertEqual(a.compute_summary(df), dict(total_students=15, avg_score=6.94, pass_rate=86.7, max_score=9.35))
        for name in df.class_name.unique():
            sub = df[df.class_name == name]
            self.assertEqual(len(sub),5)
            fig=a.histogram(sub);fig.savefig(io.BytesIO(),format='png');plt.close(fig)
            self.assertEqual(sum(sum(t.y) for t in a.rank_chart(sub).data),len(sub))

    def test_regression(self):
        a=load('da3_hoi_quy'); model,metrics=a.train_model()
        self.assertEqual(metrics,dict(r2=.866,mae=.368))
        self.assertAlmostEqual(a.predict(model,5,85,7,7),6.8614,places=3)
        self.assertEqual(a.predict(model,0,0,0,3),0)
        self.assertEqual(a.predict(model,12,100,10,10),10)

    def test_csv(self):
        from matplotlib import pyplot as plt
        a=load('da4_csv_dashboard');df=a.load_csv((ROOT/'da4_csv_dashboard/sample_sales.csv').read_bytes())
        self.assertEqual(df.shape,(9,6));self.assertEqual(a.describe(df).shape,(4,6))
        for typ,x,y in [('Histogram','doanh_thu',None),('Boxplot','doanh_thu',None),('Scatter','doanh_thu','chi_phi'),('Line','thang','doanh_thu'),('Line','doanh_thu',None),('Bar','khu_vuc',None),('Bar','khu_vuc','doanh_thu')]:
            fig=a.make_chart(df,typ,x,y);fig.savefig(io.BytesIO(),format='png');plt.close(fig)
        for sep in [',',';','\t']:
            for enc in ['utf-8','utf-8-sig','latin1']:
                self.assertEqual(a.load_csv(f'x{sep}y\n1{sep}2\n'.encode(enc),sep,enc).shape,(1,2))
        with self.assertRaises(ValueError): a.load_csv(b'x'*(a.MAX_BYTES+1))
        with self.assertRaises(ValueError): a.make_chart(df,'Scatter','doanh_thu')

if __name__=='__main__': unittest.main()
