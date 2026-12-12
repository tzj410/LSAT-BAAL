"""Run from the repository root with original LSAC disclosure PDFs."""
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
    count = [78,77,75,76,75][index]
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
    assert not page.locator('[onclick="askOfficial()"]').count()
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
      const ctx=releasedContext(active,active.items[i])
      if(!ctx.proof||ctx.key!==letters.indexOf(getReleaseQuestion(active.items[i]).key)||!document.querySelector('.reasoning').textContent.includes(ctx.proof))throw Error(i)
      if(officialCue(active,active.items[i]).length<30||document.body.scrollWidth>375||document.querySelectorAll('.choice').length!==5)throw Error(i)
    }}""")
    click('[onclick="askOfficial()"]')
    page.fill("#question","Compare A and D")
    click("#coachSend")
    assert e("coach.official&&$('#conversation').textContent.includes(coach.proof)&&!localStorage.baal1.includes(coach.text.slice(0,60))")
    click("dialog .plain")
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

def check_library(browser, files):
    page = browser.new_page(viewport={"width":375,"height":812})
    page.set_default_timeout(3000)
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto(Path("index.html").absolute().as_uri())
    e = page.evaluate
    e("go(5)")
    for shelf in ["local","records","law"]:
        page.click("#tab-"+shelf)
        assert e("document.body.scrollWidth<=375")
    assert e("getComputedStyle(document.documentElement).colorScheme.includes('dark')")
    for option, count in [("All",59),("Free",4),("Advantage",55),("Not logged",59)]:
        page.select_option("#ptSelect",label=option)
        assert page.locator(".ptEntry").count()==count
    page.fill("#ptFind","PT 159")
    page.click(".ptEntry .star")
    page.click(".ptEntry button:first-child")
    page.fill("dialog [name=result]","165")
    page.click("dialog .primary")
    page.reload()
    e("go(5);chooseShelf('law')")
    page.select_option("#ptSelect",label="Saved")
    assert page.locator(".ptEntry").count()==1 and "165" in page.inner_text("#ptGrid")
    page.click("#tab-local")
    for path in files:
        page.set_input_files("#localPDF",path)
        page.click("dialog[open] .plain")
    if len(files)==5:
        page.reload()
        e("go(5)")
        page.set_input_files("#localPDF",files)
        page.wait_for_function("loaded.size===5&&!readingFile")
        e("deviceBooks('put')")
        assert "5 PDF" in page.inner_text("#pdfStatus")
        page.reload()
        e("go(5)")
        e("deviceBooks('get')")
        assert e("loaded.size===5")
        e("deviceBooks('delete')")
        assert not e("vault('get')")
    if e("loaded.size") == 5:
        assert e("freshExamCount(loadedSections())===3 && loadedSections().length===12 && filterBank().length===312")
    if e("loaded.size") >= 2:
        page.click('button[onclick="buildExam()"]')
        other = page.input_value('[name=x1]')
        page.select_option('[name=x1]',page.input_value('[name=x0]'))
        page.click("dialog .primary")
        assert "different" in page.inner_text("dialog [role=alert]")
        page.select_option('[name=x1]',other)
        page.click("dialog .primary")
        assert e("active.mode==='mix' && new Set(active.names).size===4 && active.required.length>=2")
        if e("loaded.size") == 5:
            assert e("freshExamCount(loadedSections())===2")
        assert e("active.items.every(r=>!releases[r.book].legacy||r.sourceSection!==0)")
        e("for(const r of scoredRows(active))r.pick=getReleaseQuestion(r).key")
        for stage in [1,"pause",2,3,"blind"]:
            e("moveStage(Date.now());renderRun()")
            assert e("active.section" if isinstance(stage,int) else "active.phase")==stage
        e("gradeRun()")
        assert e("active.raw===scoredRows(active).length && !active.scaled && active.raw>=77 && active.raw<=79")
        assert e("document.querySelector('main h1').textContent===active.raw+' / '+active.raw+' correct'")
        assert 'Unscored' in page.inner_text('main')
        e("for(let i=0;i<active.items.length;i++){jumpRun(i);const r=active.items[i];if(releasedContext(active,r).proof!==officialCue({form:r.book},{...r,s:r.sourceSection}).trim())throw Error(i)}")
        e("go(5);chooseShelf('records')")
        assert "Four sections" in page.inner_text("#shelf-records")
    assert not errors,errors
    page.close()
    print("PASS catalog, theme and available custom exams")

if __name__=="__main__":
    if len(sys.argv)<2:
        raise SystemExit("Pass one or more original local PDFs as arguments")
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
        check_library(browser,sys.argv[1:])
        for path in sys.argv[1:]:
            check_form(browser,path)
