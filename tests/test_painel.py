
import json,os,sys,threading,unittest,urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from painel_compras.core import demo,panel,format_demo,grafico
from painel_compras.web import I18N,PAGINA
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_demo(self):
        d=demo(); self.assertEqual(d["months"],6); self.assertEqual(d["totalOrders"],273)
        self.assertIn("savings_goal_not_reached_yet",d["alerts"]); self.assertEqual(demo(),d)
    def test_goals_met(self):
        d=panel({"months":[{"month":"2026-01","spend":900,"budget":1000,"orders":10,"savings":500,"onTimePct":95}],
                 "goals":{"savingsGoal":500,"onTimeGoalPct":90,"budgetAdherenceGoalPct":95}})
        self.assertEqual(d["overallGoalPct"],100); self.assertEqual(d["alerts"],["all_goals_on_track"])
    def test_over_budget(self):
        d=panel({"months":[{"month":"2026-01","spend":1200,"budget":1000,"orders":10,"savings":0,"onTimePct":50}]})
        self.assertIn("spend_above_budget",d["alerts"]); self.assertEqual(d["rows"][0]["variance"],-200)
    def test_invalid(self):
        with self.assertRaises(ValueError): panel({"months":[]})
        with self.assertRaises(ValueError): panel({"months":[{"month":"x","spend":-1,"budget":1,"orders":1,"savings":0,"onTimePct":1}]})
    def test_langs_and_chart(self):
        for l in ("en","pt","es"): self.assertIn("1242",format_demo(demo(),l))
        self.assertIn("Painel",format_demo(demo(),"pt")); self.assertTrue(grafico(demo()).startswith("<svg"))
class I18n(unittest.TestCase):
    def test_keys_equal(self):
        self.assertEqual(sorted(I18N["pt"]),sorted(I18N["en"])); self.assertEqual(sorted(I18N["es"]),sorted(I18N["en"]))
    def test_page_selector(self):
        for s in ('data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage","ara1242-lang"): self.assertIn(s,PAGINA)
    def test_readmes(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            t=open(os.path.join(ROOT,f),encoding="utf-8").read()
            self.assertIn("README.pt-BR.md",t); self.assertIn("README.es.md",t); self.assertIn("assets/demo.gif",t)
        self.assertIn("not financial advice",open(os.path.join(ROOT,"README.md"),encoding="utf-8").read())
        self.assertIn("não é aconselhamento financeiro",open(os.path.join(ROOT,"README.pt-BR.md"),encoding="utf-8").read())
        self.assertIn("no es asesoramiento financiero",open(os.path.join(ROOT,"README.es.md"),encoding="utf-8").read())
class Server(unittest.TestCase):
    def test_http(self):
        from http.server import ThreadingHTTPServer
        from painel_compras.server import Handler
        srv=ThreadingHTTPServer(("127.0.0.1",0),Handler); port=srv.server_address[1]
        th=threading.Thread(target=srv.serve_forever,daemon=True); th.start()
        try:
            h=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(h,{"ok":True,"agente":"ara1242","porta":12420})
            d=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo")); self.assertEqual(d["agent"],"ara1242")
            req=urllib.request.Request(f"http://127.0.0.1:{port}/api/panel",data=json.dumps({"months":[{"month":"2026-01","spend":10,"budget":20,"orders":1,"savings":1,"onTimePct":100}]}).encode(),headers={"Content-Type":"application/json"})
            self.assertEqual(json.load(urllib.request.urlopen(req))["months"],1)
            self.assertIn("Purchasing Panel",urllib.request.urlopen(f"http://127.0.0.1:{port}/").read().decode())
        finally: srv.shutdown()
if __name__=="__main__": unittest.main()
