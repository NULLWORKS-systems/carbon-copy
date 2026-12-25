"""Local Chromium integration tests. No network or real user packets required."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "carbon-copy-advanced.html"
SAMPLE = json.loads((ROOT / "SAMPLE.json").read_text())

def main():
    with sync_playwright() as pw, TemporaryDirectory() as temp:
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM"), headless=True, args=["--no-sandbox"])
        context = browser.new_context(accept_downloads=True, offline=True)
        page = context.new_page()
        errors, requests = [], []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("request", lambda r: requests.append(r.url) if r.url.startswith(("http:", "https:")) else None)
        page.on("dialog", lambda d: d.accept())
        page.goto(HTML.as_uri())
        page.click("#sample")
        assert page.locator(".entry").count() == 3
        assert page.evaluate("validate(packet).length") == 0
        assert page.evaluate("""scan('test@example.org +1 212-555-0123 4111 1111 1111 1111 password=example123').length""") >= 4
        assert page.evaluate("scan('ordinary text').length") == 0
        # All errors are returned with paths.
        invalid = json.loads(json.dumps(SAMPLE))
        invalid["entries"][0]["status"] = "bad"
        invalid["entries"][0]["source"] = ""
        invalid["entries"][1]["id"] = invalid["entries"][0]["id"]
        issues = page.evaluate("(p)=>validate(p)", invalid)
        assert len(issues) >= 3 and all("path" in i for i in issues)
        # Draft edits survive re-rendering and require a save or cancel.
        page.select_option("#order", "original")
        page.locator(".entry").first.get_by_role("button", name="Edit", exact=True).click()
        page.locator(".entry").first.locator("textarea").first.fill("Edited synthetic statement")
        page.select_option("#order", "original")
        assert page.locator(".entry").first.locator("textarea").first.input_value() == "Edited synthetic statement"
        page.locator(".entry").first.get_by_role("button", name="Save edit").click()
        assert page.evaluate("packet.entries[0].statement") == "Edited synthetic statement"
        # Delete and undo.
        page.locator(".entry").first.get_by_role("button", name="Delete", exact=True).click()
        page.locator(".entry").first.get_by_role("button", name="Undo delete").click()
        for card in page.locator(".entry").all():
            card.get_by_role("button", name="Keep", exact=True).click()
        page.check("#ack")
        with page.expect_download() as dl:
            page.click("#download")
        plain = json.loads(Path(dl.value.path()).read_text())
        assert len(plain["entries"]) == 3
        # Selective export omits non-selected categories.
        page.click("#noneCats")
        page.locator("#categories label").filter(has_text="preferences").locator("input").check()
        page.check("#ack")
        assert page.evaluate("requireReady().entries.length") == 1
        page.click("#allCats")
        # Encryption round trip and wrong-passphrase rejection.
        page.check("#encrypt")
        page.fill("#pass", "synthetic test passphrase")
        page.fill("#confirmPass", "synthetic test passphrase")
        page.check("#ack")
        with page.expect_download(timeout=30000) as dl:
            page.click("#download")
        encrypted = json.loads(Path(dl.value.path()).read_text())
        assert encrypted["format"] == "nullworks-carbon-copy/encrypted-1"
        assert page.evaluate("""async e=>{try{await unseal(e,'wrong');return false}catch{return true}}""", encrypted)
        assert page.evaluate("""async e=>(await unseal(e,'synthetic test passphrase')).entries.length""", encrypted) == 3
        page.uncheck("#encrypt")
        # Merge changed and new entries with an explicit conflict choice.
        other = json.loads(json.dumps(plain))
        other["entries"][0]["statement"] = "Other version"
        other["entries"].append({**other["entries"][0], "id": "E099", "statement": "New entry"})
        file = Path(temp) / "other.json"
        file.write_text(json.dumps(other))
        page.set_input_files("#mergeFile", str(file))
        page.wait_for_function("!document.getElementById('applyMerge').disabled")
        page.locator("#conflicts select").select_option("both")
        page.click("#applyMerge")
        assert page.evaluate("packet.entries.length") == 5
        assert page.evaluate("new Set(packet.entries.map(e=>e.id)).size") == 5
        # Preview and apply mechanical repairs.
        bad = json.loads(json.dumps(SAMPLE))
        bad["entries"][0]["category"] = " Preferences "
        bad["entries"][1]["id"] = bad["entries"][0]["id"]
        page.evaluate("(p)=>loadPacket(p)", bad)
        page.click("#repair")
        assert page.locator("#repairBox").is_visible()
        page.click("#applyRepair")
        assert page.evaluate("validate(packet).length") == 0
        # No remote requests and no page errors.
        assert requests == [], requests
        assert errors == [], errors
        page.click("#clear")
        assert page.locator("#review").is_hidden()
        browser.close()
    print("PASS: offline browser integration, validation, review, scan, export, encryption, merge, repair, clear")

if __name__ == "__main__":
    main()
