import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from cookbook_shelf.core import plan, DEMO
from cookbook_shelf.grafico import grafico_svg
from cookbook_shelf.server import make_server
from cookbook_shelf.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class Core(unittest.TestCase):
    def test_demo_shelf(self):
        r = plan(DEMO)
        self.assertEqual(r["shelf_fill_pct"], 80.0)
        self.assertEqual(r["free_slots"], 12)
        self.assertEqual(r["favorite_share_pct"], 25.0)
        self.assertEqual(r["cooks_per_book"], 0.75)
        self.assertEqual(r["days_between_cooks"], 10.1)
        self.assertEqual(r["years_full_rotation"], 1.3)
        self.assertEqual(r["warnings"], [])

    def test_warnings(self):
        r = plan({"books": 58, "favorites": 40, "cooked": 10, "capacity": 60, "wishlist": 9})
        for wname in ("overfull", "wishlist_overflow", "low_rotation", "favorite_heavy"):
            self.assertIn(wname, r["warnings"])

    def test_no_cooks(self):
        r = plan({"books": 10, "favorites": 2, "cooked": 0, "capacity": 20, "wishlist": 0})
        self.assertIn("no_cooks", r["warnings"])
        self.assertEqual(r["days_between_cooks"], 0)

    def test_validation(self):
        with self.assertRaises(ValueError):
            plan({"books": 5, "favorites": 9, "cooked": 1, "capacity": 10, "wishlist": 0})
        with self.assertRaises(ValueError):
            plan({"books": 0, "favorites": 0, "cooked": 1, "capacity": 10, "wishlist": 0})
        with self.assertRaises(ValueError):
            plan({"books": 5.5, "favorites": 1, "cooked": 1, "capacity": 10, "wishlist": 0})

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class I18n(unittest.TestCase):
    def test_page_parity(self):
        raw = PAGE.split("var I18N=")[1].split(";\nvar FIELDS")[0]
        i18n = json.loads(raw)
        self.assertEqual(sorted(i18n), ["en", "es", "pt"])
        keys = sorted(i18n["en"])
        self.assertEqual(sorted(i18n["pt"]), keys)
        self.assertEqual(sorted(i18n["es"]), keys)
        self.assertIn("localStorage", PAGE)
        for lab in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(lab, PAGE)

    def test_readmes_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)


class Server(unittest.TestCase):
    def test_health_demo_post(self):
        httpd = make_server(0)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1986", "porta": port})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["books"], 48)
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/shelf",
                data=json.dumps({"books": 10, "favorites": 5, "cooked": 20,
                                  "capacity": 10, "wishlist": 0}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["shelf_fill_pct"], 100.0)
        finally:
            httpd.shutdown()


if __name__ == "__main__":
    unittest.main()
