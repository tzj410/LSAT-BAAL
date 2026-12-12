"""Run from the repository root with original April and September 2025 disclosure PDFs."""
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

def check_form(browser, filename):
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.set_default_timeout(3500)
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto(Path("index.html").absolute().as_uri())
    e = page.evaluate
    click = lambda selector: page.locator(selector).first.click()
    def attach():
        page.get_by_role("button",name="Official",exact=True).click()
        page.set_input_files("#localPDF",filename)
        page.wait_for_selector("dialog[open]")
    attach()
    index = e("[...loaded.keys()][0]")
    count = [78,77][index]
    assert e("loaded.values().next().value.sections.flat().length")==count
    assert e("aprilCues.length===77&&septemberCues.length===78")
    assert e("topics.every((arr,i)=>arr.every((s,j)=>s.length===releases[i].counts[j]))")
    assert e("loaded.values().next().value.sections.flat().every(q=>q.options.length===5&&q.options.every(Boolean)&&q.stem&&q.text&&letters.includes(q.key))")
    click('dialog .plain')
    click('button:has-text("Drill one")')
    click('.choice .option')
    click('button:has-text("Check answer")')
    assert e("active.phase==='done' && active.mode==='drill' && officialCue(active,active.items[0]).length>30")
    click('button:has-text("Next drill")')
    assert e("active.items[0].n!==state.runs[1].items[0].n||active.items[0].s!==state.runs[1].items[0].s")
    e("go(5);configure("+str(index)+")")
    click('dialog .primary')
    assert e("active.items.length")==count
    click('.choice .option')
    click('button:has-text("Flag"):visible')
    page.keyboard.press("Shift+B")
    assert e("active.items[0].flag&&active.items[0].pick==='A'&&active.items[0].cut.includes('B')")
    assert e('!localStorage.baal1.includes(getReleaseQuestion(active.items[0]).text.slice(0,60))')
    original = e("active.end")
    page.reload()
    attach()
    click('dialog .primary')
    assert e("active.end")==original
    assert e("active.items[0].pick==='A'")
    e("for (let r of active.items)r.pick=getReleaseQuestion(r).key;active.items[0].pick='';active.end=Date.now()-1;runTick()")
    assert e("active.section===1")
    click('button:has-text("End section")')
    click('dialog .primary')
    assert e("active.phase==='pause'")
    e("active.end=Date.now()-50000;runTick()")
    assert e("active.section===2&&active.end-Date.now()<2051000")
    e("active.end=Date.now()-1;runTick()")
    assert e("active.phase==='blind'")
    e("modifyRun('answer',getReleaseQuestion(active.items[0]).key)")
    click('button:has-text("Grade answers")')
    click('dialog .primary')
    assert e("active.raw")==count-1 and e("active.after")==count
    assert e("active.scaled===loaded.get(active.form).scale[active.raw]")
    click('button:has-text("Review all")')
    page.set_viewport_size({"width":375,"height":812})
    e("""()=>{for(let i=0;i<active.items.length;i++){
      jumpRun(i)
      if(officialCue(active,active.items[i]).length<30||document.body.scrollWidth>375||document.querySelectorAll('.choice').length!==5)throw Error(i)
    }}""")
    click('button:has-text("Add to study plan")')
    click('dialog .plain')
    assert e("state.official.length===1")
    e("go(5);newRun("+str(index)+",'miss',0)")
    assert e("active.items.length===1&&!active.end")
    e("go(5);newRun("+str(index)+",'2',1.5)")
    assert e("active.items.length===27&&active.end-Date.now()>3140000")
    e("go(5);newRun("+str(index)+",'1',2)")
    assert e("active.end-Date.now()>4190000")
    e("go(5);openRun(3)")
    assert e("active.phase==='done'")
    e("go(5)")
    page.set_input_files('#localPDF',{"name":"wrong.pdf","mimeType":"application/pdf","buffer":b"%PDF-1.7"})
    page.wait_for_selector('#pdfStatus:has-text("Unrecognized")')
    assert not errors,errors
    print("PASS",count,"questions")
    page.close()

if __name__=="__main__":
    if len(sys.argv)<2:
        raise SystemExit("Pass one or both original local PDFs as arguments")
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
        for path in sys.argv[1:]:
            check_form(browser,path)
