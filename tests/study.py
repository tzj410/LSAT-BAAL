from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
 p=b.new_page(viewport={'width':1280,'height':900})
 p.set_default_timeout(2000)
 errors=[]
 p.on('pageerror',lambda err:errors.append(str(err)))
 p.goto(Path('index.html').absolute().as_uri())

 def click(s):p.locator(s).first.click()
 p.on("dialog",lambda d:d.accept())
 e=p.evaluate
 assert e('bank.length===102&&workshops.length===22&&bank.every(q=>q.choices.length===5&&q.choices.every(c=>c.length===2&&c[1])&&lessons[q.skill])')
 click('.hero button');click('.quiz section:nth-child(2) .row button');click('dialog .actions button');click('dialog .plain');click('.option:not([onclick="choose(0)"])');click('#check')
 assert e('missed().length')==1
 e("go(4);start('Review')")
 click('[onclick="choose(0)"]');click('#check');click('.quiz .primary')
 assert e('missed().length')==0
 e("go(3);launch('Full')")
 assert e("session.groups.flat().length===102&&new Set(session.groups.flat().map(r=>r.q.id)).size===102")
 e("cut(1);choose(0);current().flag=true;jump(1);jump(0)")
 deadline=e("session.end");p.reload();assert e("session.end")==deadline
 assert e("current().answer===0&&current().cut[0]===1&&current().flag")
 e("for(let r of session.groups.flat())r.answer=0;endPart();session.end=Date.now()-1;tick()")
 p.reload()
 assert e("session.part===2&&session.breakUntil>0")
 e("resumePart();endPart();endPart();modal.close();jump(session.rows.findIndex(r=>r.group!==session.extra));choose(2);grade()")
 assert e("session.result.correct===77&&session.result.review===76&&state.log.length===104")
 p.reload();e('go(4);reopen()');assert e('session.rows.length===102')
 e("go(3)");click('form button');click('.option');e('finish()');click('dialog .primary');click('dialog .primary');e('finish()');click('dialog .plain')
 e("read(21)");p.fill('label textarea','writing');click('section .primary')
 p.set_viewport_size({'width':375,'height':812})
 for i in range(5):
  e(f'go({i})')
  assert e('document.body.scrollWidth<=375'),i
 e("reopen();session.rows=bank.map(freshEntry);for(let i=0;i<bank.length;i++){jump(i);if(document.body.scrollWidth>375)throw Error(i)}")
 e("go(1);start('All');choose(2);retryBlind();modal.close();choose(0);grade()");assert e("!state.log.at(-1).ok")
 e("go(1);start('All');ask();compareChoices();modal.close();choose(0);grade()");assert e("state.log.at(-1).assisted")
 e("state.log.at(-1).time-=86400100");assert e("due(current().q)")
 e("go(3)");p.fill("[name=pt]","150");p.fill("[name=part]","2");p.fill("[name=num]","13");p.fill("[name=note]","test");click("form:has([name=pt]) button");assert e("state.official[0].num===13")

 # Timed set archives, concrete letter feedback, accessibility and AI fallback.
 e("go(4);reopen(1)")
 assert e("session.rows.length===102&&session.result.correct===77")
 e("go(1);start('All')")
 p.keyboard.press("Shift+A")
 assert e("current().cut.includes(current().order[0])")
 p.keyboard.press("a")
 assert e("current().answer===current().order[0]&&!current().cut.length")
 e("toolsPanel()")
 p.locator('dialog select').select_option("130")
 assert e("state.font===130")
 e("modal.close();ask()")
 p.fill("#question","Compare A and D")
 click("#coachSend")
 assert "A ·" in p.inner_text("#conversation") and "D ·" in p.inner_text("#conversation")
 e("modal.close();go(2)")
 assert e("checks.length===44&&checks.every(c=>c.length===4)")
 e("""()=>{for(let i=0;i<22;i++){read(i);document.querySelectorAll('.mini').forEach(el=>el.querySelector('button').click())}}""")
 assert e("Object.keys(state.checks).length===44")
 # Verify generated exercises and counterexamples across every truth assignment.
 assert e("""()=>{for(let i=0;i<3000;i++){
   const z=logicCase(i,1+i%3)
   if(z.fits.length===0||z.choices.length!==5||!z.fits.every(z.choices[0].ok))return false
   if(!z.choices.slice(1).every(c=>z.fits.some(m=>!c.ok(m))))return false
 }return true}""")
 e("go(1);openLab(3);solveLab(2);solveLab(0)")
 assert e("state.lab.length===1&&!state.lab[0].ok")
 e("go(3);sheet(0)");click("dialog .primary")
 click("#s0 button");click("#s1 button");e("lockSheet(0)")
 click("#s1 button:nth-child(2)")
 p.fill('[name=key]',"X")
 click('form button')
 assert "exactly" in p.inner_text("form p")
 p.fill('[name=key]',"A"*25);click("form button")
 assert "Timed 2/25" in p.inner_text("main") and "Reviewed 1/25" in p.inner_text("main")
 p.reload()
 assert e("state.sheets[0].key.length===25")
 e("go(3);sheet(2)");click("dialog .primary")
 e("state.sheets[2].end=Date.now()-1;bubble(2,0,'A')")
 assert e("state.sheets[2].review.length===27&&!state.sheets[2].answers[0]")
 # Recover an expired intermission without resetting the next deadline.
 e("go(3);launch('Full');endPart();endPart();session.breakUntil=Date.now()-90000;checkpoint()")
 p.reload()
 assert e("session.part===2&&session.end-Date.now()<2011000")
 e("go(4)")
 with p.expect_download() as event:
  click('button[onclick="downloadHistory()"]')
 assert event.value.suggested_filename.endswith('.csv')
 for w in [360,768,1280]:
  p.set_viewport_size({'width':w,'height':820})
  for route in ['go(0)','go(1)','openLab(2)','go(2)','read(6)','go(3)','sheet(0)','go(4)','reopen(1)']:
   e(route)
   assert e('document.body.scrollWidth<=innerWidth'),(route,w)
 # Timed writing and recovery after a reload.
 e("go(3);writing(0)")
 click("dialog .primary")
 p.fill("#outline","Anonymity and public accountability")
 e("state.writing[0].plan=Date.now()-1;save()")
 p.reload()
 e("go(3);writing(0)")
 assert p.input_value("#outline")=="Anonymity and public accountability"
 p.fill("#essayDraft","Independent review requires careful access.")
 click('button:has-text("Finish essay")')
 assert e("document.querySelector('#essayDraft').readOnly")
 assert p.locator("main input[type=checkbox]").count()==5
 # Validate each worked clue, each choice rotation and the written comparison.
 assert e("""()=>bank.every(q=>[0,1,2,3,4].every(k=>{
   const r=freshEntry(q);
   r.order=[0,1,2,3,4].map(i=>(i+k)%5);
   r.answer=1;
   const c=originalContext(r,true),[anchor,proof]=walkthroughs[q.id];
   return c.anchor.toLowerCase()===anchor.toLowerCase()&&proof.length>70&&
     resultPanel(c).includes(escapeText(proof))&&r.order.every((v,i)=>
     choiceLine(c,i).includes(q.choices[v][1])&&choiceLine(c,i).startsWith(letters[i]+" · "+(v===0?"Correct":"Eliminate")));
 }))"""
 )
 p.set_viewport_size({"width":375,"height":812})
 e("startOne(5);ask()")
 assert e("$('#right').value==='1'&&modal.scrollWidth<=modal.clientWidth")
 assert e("guided(coach,'Why is A tempting?').startsWith('A ·')")
 assert e("guided(coach,'No answer please').trim()===coach.hint")
 assert e("new Set([...gameNotes,...olderNotes,...septemberCues,...aprilCues].map(v=>v.trim())).size===381")
 click("button:has-text('Quiz me')")
 assert p.locator("#coachQuiz .mini").count()==2
 click("#coachQuiz .mini button")
 assert p.inner_text("#coachQuiz .mini:first-of-type [role=status]")
 assert e("modal.scrollWidth<=modal.clientWidth")
 click("button:has-text('Hint only')")
 assert e("$('#conversation p').textContent===bank[5].hint")
 for message in ["Compare A and D","What about B?","What is a contrapositive?","Why did I get it wrong?"]:
  p.fill("#question",message)
  click("#coachSend")
  if message=="What about B?":
   assert e("['D ·','B ·'].every(label=>$('#conversation p:last-child').textContent.includes(label))")
 assert "square" in p.inner_text("#conversation")
 e("modal.close();ask()")
 assert e("$('#conversation').children.length===10")
 click("button:has-text('Clear chat')")
 assert not p.inner_text("#conversation")
 e("modal.close();choose(1);grade()")
 assert "50%" in p.inner_text(".reasoning")
 assert e("document.body.scrollWidth<=375")
 e("go(3);launch('LR');ask()")
 assert not e("modal.open")
 e("clearInterval(timer);session=null;go(1)")
 # Test the model interface using a stub, then its failed-prompt fallback.
 e("go(1);start('All');window.LanguageModel={availability:async()=> 'available',create:async()=>({prompt:async()=> 'Sample reply',destroy(){}})};ask()")
 p.fill("#question","What is the relevant trap?")
 click("#coachSend")
 assert "Sample reply" in p.inner_text("#conversation")
 p.fill("#question","Don’t reveal the answer, why B?")
 click("#coachSend")
 assert e("$('#conversation p:last-child').textContent===current().q.hint")
 e("window.LanguageModel.create=async()=>{throw Error('Simulated unavailable')};void 0")
 p.fill("#question","Why B?")
 click("#coachSend")
 assert "Guided fallback" in p.inner_text("#conversation")
 e("modal.close()")
 assert not errors,errors
 print("PASS — study workflows, scoring, 3,000 generated exercises, official worksheets and responsive layouts")
