from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1280,'height':900})
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((root/'index.html').as_uri())
 page.screenshot(path=str(root/'screenshots/01-landing.png'),full_page=True)
 def run(seq,expected,shots=False):
  page.locator('.start').first.click()
  assert page.locator('#next').is_disabled()
  for i,k in enumerate(seq):
   assert page.locator('#step').inner_text()==f'PERTANYAAN {i+1} / 8'
   page.locator('.option').nth((k-i)%3).click()
   if i==0 and shots:page.screenshot(path=str(root/'screenshots/02-kuis.png'))
   page.locator('#next').click()
  assert page.locator('#result').is_hidden()
  page.locator('#lead button[type=submit]').click()
  assert page.locator('#formScreen').is_visible()
  page.locator('#name').fill('Rani Demo');page.locator('#email').fill('invalid')
  page.locator('#lead button[type=submit]').click()
  assert page.locator('#formScreen').is_visible()
  page.locator('#email').fill('rani@example.com')
  page.locator('#lead button[type=submit]').click()
  assert page.locator('#resultTitle').inner_text()==expected
  assert page.locator('#tips li').count()>=2
  if shots:page.screenshot(path=str(root/'screenshots/03-hasil.png'),full_page=True)
  page.locator('#home').click()
  print('PASS:',expected,'8 soal, validasi kosong/email, hasil dan tips')
 run([0]*8,'Visual',True);run([1]*8,'Auditori');run([2]*8,'Kinestetik');run([0]*4+[1]*4,'Kombinasi Visual & Auditori')
 page.set_viewport_size({'width':390,'height':844})
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 page.locator('.start').first.click();page.locator('.option').first.click();page.locator('#next').click();page.locator('#back').click()
 assert page.locator('.option').first.get_attribute('aria-pressed')=='true'
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 assert not errors,errors
 print('PASS: mobile 390px, navigasi kembali mempertahankan pilihan, tanpa error JavaScript')
 b.close()
