from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"]); pg=b.new_page(viewport={"width":1080,"height":1080})
    pg.goto("file:///home/claude/seconchance-post/work/post.html"); pg.wait_for_timeout(800)
    pg.screenshot(path="/home/claude/seconchance-post/post-2026-12-23.png"); b.close()
