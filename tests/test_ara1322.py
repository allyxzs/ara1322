
import json, re, threading, unittest, urllib.request, urllib.error
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from arquivo_foto.core import audit, audit_record, chart_svg, demo
from arquivo_foto.web import PAGINA_HTML
from arquivo_foto.server import make_server
ROOT = Path(__file__).resolve().parent.parent

class CoreTests(unittest.TestCase):
    def test_demo_deterministic(self):
        self.assertEqual(demo(), demo()); self.assertEqual(demo()["stats"]["records"], 4)
    def test_complete_cool_record_scores_high(self):
        r = demo()["records"][0]
        self.assertEqual(r["completenessPct"], 100); self.assertGreaterEqual(r["preservationScore"], 90); self.assertEqual(r["band"], "stable")
    def test_hot_humid_poor_record_is_urgent(self):
        r = demo()["records"][2]
        self.assertLess(r["preservationScore"], 40); self.assertTrue(any("Cool" in x for x in r["actions"]))
    def test_missing_metadata_listed(self):
        r = demo()["records"][1]
        self.assertEqual(r["missing"], ["creator"]); self.assertEqual(r["completenessPct"], 89)
    def test_nitrate_warning(self):
        self.assertTrue(any("Nitrate" in x for x in demo()["records"][3]["actions"]))
    def test_invalid_inputs(self):
        for bad in [{}, {"records": []}, {"records": [{"condition": "shiny"}]},
                    {"records": [{"storageRhPct": 140}]}, {"records": [{"storageTempC": "hot"}]}]:
            with self.assertRaises(ValueError): audit(bad)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg()); self.assertIn("NEG-01", chart_svg())
    def test_bands_sum_to_records(self):
        self.assertEqual(sum(demo()["bands"].values()), 4)

class I18nTests(unittest.TestCase):
    def test_dictionaries_same_keys_nonempty(self):
        m = re.search(r'<script id="i18n-data" type="application/json">(.*?)</script>', PAGINA_HTML, re.S)
        data = json.loads(m.group(1))
        self.assertEqual(sorted(data), ["en", "es", "pt"])
        en = sorted(data["en"])
        self.assertEqual(sorted(data["pt"]), en); self.assertEqual(sorted(data["es"]), en)
        for lang in data.values():
            for v in lang.values(): self.assertTrue(str(v).strip())
    def test_selector_default_localstorage_no_external(self):
        for l in ("en", "pt", "es"): self.assertIn(f'data-lang="{l}"', PAGINA_HTML)
        self.assertIn('localStorage.getItem("ara1322-lang") || "en"', PAGINA_HTML)
        self.assertIn('localStorage.setItem("ara1322-lang"', PAGINA_HTML)
        self.assertIn('<html lang="en">', PAGINA_HTML)
        self.assertIsNone(re.search(r"https?://(?!127\.0\.0\.1)", PAGINA_HTML))
    def test_readmes_link_each_other(self):
        files = ["README.md", "README.pt-BR.md", "README.es.md"]
        for f in files:
            text = (ROOT / f).read_text(encoding="utf-8")
            for other in files:
                if other != f: self.assertIn(other, text[:600])
            self.assertIn("assets/demo.gif", text)

class HttpTests(unittest.TestCase):
    def test_api(self):
        srv = make_server(0); port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True); t.start()
        try:
            health = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(health, {"ok": True, "agente": "ara1322", "porta": 13220})
            d = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo"))
            self.assertEqual(d["stats"]["records"], 4)
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/audit",
                data=json.dumps({"records": [{"id": "X", "condition": "good"}]}).encode(),
                headers={"Content-Type": "application/json"})
            self.assertEqual(json.load(urllib.request.urlopen(req))["stats"]["records"], 1)
            bad = urllib.request.Request(f"http://127.0.0.1:{port}/api/audit", data=b"{nope",
                headers={"Content-Type": "application/json"})
            with self.assertRaises(urllib.error.HTTPError) as ctx: urllib.request.urlopen(bad)
            self.assertEqual(ctx.exception.code, 400)
            home = urllib.request.urlopen(f"http://127.0.0.1:{port}/").read().decode()
            self.assertIn("ARA 1322", home)
        finally:
            srv.shutdown(); srv.server_close()

if __name__ == "__main__":
    unittest.main()
