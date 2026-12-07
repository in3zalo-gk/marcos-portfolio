from pathlib import Path
import json
import os
import shutil

from playwright.sync_api import sync_playwright

BASE = Path(__file__).resolve().parent
CHROMIUM = os.environ.get("PORTFOLIO_CHROMIUM") or shutil.which("chromium") or shutil.which("chromium-browser")

with sync_playwright() as playwright:
    launch_options = {"headless": True, "args": ["--no-sandbox"]}
    if CHROMIUM:
        launch_options["executable_path"] = CHROMIUM
    browser = playwright.chromium.launch(**launch_options)
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto((BASE / "index.html").as_uri())

    assert page.title() == "Say — Portfólio de projetos"
    assert page.locator(".project:visible").count() == 7
    for project in ["Aether Agent", "Material You Starter Kit", "Atlas / Dashboard financeiro",
                    "Fluxo / Painel de pedidos", "Órbita / SaaS de tarefas", "Zyon Pet Store", "IconBro"]:
        assert page.get_by_role("heading", name=project).count() == 1, project

    page.get_by_role("button", name="Web", exact=True).click()
    assert page.locator(".project:visible").count() == 4
    assert "4 projetos encontrados" in page.locator("#filterStatus").inner_text()
    page.get_by_role("button", name="Código", exact=True).click()
    assert page.locator(".project:visible").count() == 3
    page.get_by_role("button", name="Todos", exact=True).click()
    assert page.locator(".project:visible").count() == 7

    page.locator("#theme").click()
    assert "light" in page.locator("body").get_attribute("class")
    assert page.locator("#theme").get_attribute("aria-pressed") == "true"
    page.locator("#theme").click()
    assert "light" not in (page.locator("body").get_attribute("class") or "")

    page.locator("#period").select_option("month")
    assert page.locator("#orders").inner_text() == "184"
    assert page.locator("#done").inner_text() == "151"
    assert page.locator("#chart > div").count() == 4
    page.locator("#period").select_option("week")
    assert page.locator("#orders").inner_text() == "48"
    assert page.locator("#chart > div").count() == 6

    page.locator("#need").select_option(label="Colaboração em projeto de código")
    page.locator("#details").fill("Quero conversar sobre uma colaboração.")
    page.locator("#copy").click()
    page.wait_for_function("document.getElementById('copyStatus').textContent.length > 0")
    assert page.locator("#copyStatus").inner_text()
    if page.locator("#copyFallback").is_visible():
        assert "Say" in page.locator("#copyFallback").input_value()
        assert "colaboração" in page.locator("#copyFallback").input_value()

    for width in [320, 360, 390, 768, 1024, 1440]:
        page.set_viewport_size({"width": width, "height": 900})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"horizontal overflow at {width}px"

    required_links = [
        "https://aether-secure.pages.dev",
        "https://github.com/in3zalo-gk/aether-agent",
        "https://in3zalo-gk.github.io/material-you-starter-kit/",
        "https://github.com/in3zalo-gk/material-you-starter-kit",
        "https://in3zalo-gk.github.io/atlas-dashboard/",
        "https://in3zalo-gk.github.io/fluxo-painel/",
        "https://in3zalo-gk.github.io/orbita-saas/",
        "https://zyon-conceito-demo.pages.dev/",
        "https://github.com/in3zalo-gk/IconBro",
    ]
    for href in required_links:
        assert page.locator(f'a[href="{href}"]').count() >= 1, href

    # Prevent full-page captures from pinning the sticky nav at an intermediate scroll offset.
    page.add_style_tag(content="header { position: relative !important; top: auto !important; }")
    page.set_viewport_size({"width": 1440, "height": 1000})
    page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
    page.screenshot(path=str(BASE / "desktop.png"), full_page=True)
    page.set_viewport_size({"width": 390, "height": 844})
    page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
    page.screenshot(path=str(BASE / "mobile.png"), full_page=True)
    assert not errors, errors
    browser.close()

print(json.dumps({
    "result": "passed",
    "viewports": [320, 360, 390, 768, 1024, 1440],
    "js_errors": errors,
    "checks": ["project inventory", "web/code filters and status", "theme toggle", "dashboard periods", "copy/fallback", "required links", "horizontal overflow"],
}))
