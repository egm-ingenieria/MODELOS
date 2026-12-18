from playwright.sync_api import sync_playwright as P
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':1000,'height':760})
    g.goto('http://localhost:8124/tesis/etapa1/');g.screenshot(path='/home/claude/e1.png',full_page=True)
    g.click('text=Arq2 · 5 pisos');g.wait_for_timeout(500);g.click('text=Arq2b');g.wait_for_timeout(600);g.screenshot(path='/home/claude/e2.png')
