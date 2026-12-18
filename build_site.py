"""Regenerate the public portfolio pages using only Python's standard library."""
from pathlib import Path
from html import escape
root = Path(__file__).parent
repo = 'https://github.com/hneklawi-afk/hneklawi-afk.github.io/'
pages = dict(index='Home',game='Pygame',line='Production line',versions='Versions',homework='Homework',docs='Docs')
names = ['Original','Double speed','Blue background','2026 title']
modes = ['','fast','blue','2026']
notes = ['Two ships share one keyboard. Land ten hits to win.', 'Ships and shots move twice as fast. Each pilot still has ten health points.', 'The arena turns blue. Movement and firing speeds stay the same.', 'The title adds 2026. The original timing and colours stay the same.']
reference = 'https://github.com/MoAmine-ui/MoAmine-ui.github.io/'
def page(key,title,content,version=0):
    links=''.join(f'<a href="{k}.html" class="{"active" if key==k else ""}">{name}</a>' for k,name in pages.items())
    file='game'+str(version) if version else key
    (root/(file+'.html')).write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · Abdelhakem ElNeklawi</title>
<link rel="stylesheet" href="style.css"><link rel="stylesheet" href="site.css"></head>
<body data-version="{version}"><header><nav><a class="brand" href="index.html">AE<span>.</span></a>{links}</nav></header>
<main>{content}</main><footer>Abdelhakem ElNeklawi &nbsp; / &nbsp; Applied Mechatronics · SRH Berlin &nbsp; · &nbsp; 2026 &nbsp; <a href="{repo}">GitHub ↗</a></footer></body></html>""",encoding='utf8')

def play(i):
    return 'game'+(str(i) if i else '')+'.html'

def buttons(i):
    return ''.join(f'<a class="{"selected" if i==n else ""}" href="{play(n)}">{name}</a>' for n,name in enumerate(names))

weeks=[
 ('01','Project portfolio','Explore two projects and their source files.','index.html#projects'),
 ('02','Game versions','Compare independent changes to the same Pygame baseline.','versions.html'),
 ('04','Golden Pen merge','Inspect a resolved Git conflict and the separate pancake exercise.','homework.html#merge'),
 ('05','Grafana dashboard','Review the six panels and the steps for live verification.','homework.html#monitoring'),
 ('06','Define a product','Follow a pair of wireless headphones from components to packaging.','homework.html#product')]
weeklinks=''.join(f'<a class="week" href="{url}"><small>WEEK {num}</small><strong>{name}</strong><span>{desc}</span><b>↗</b></a>' for num,name,desc,url in weeks)
road="""<div class="space" aria-hidden="true"><img src="space-battle/assets/spaceship_yellow.png" alt=""><i></i><img src="space-battle/assets/spaceship_red.png" alt=""></div>"""
page('index','Advanced Programming',f"""
<div class="hero"><div><small>SRH BERLIN &nbsp; / &nbsp; APPLIED MECHATRONICS &nbsp; / &nbsp; 2026</small>
<h1>Advanced<br>Programming<span>.</span></h1>
<p>I'm Abdelhakem ElNeklawi. I study how code controls moving systems, from a two-player space battle to a wireless headphone factory.</p>
<div class="actions"><a class="cta" href="game.html">Play Space Battle ↗</a><a href="line.html">Run the headphone line →</a></div></div>
<div class="drawing"><img src="headset.svg" alt="Wireless headphones with four labelled components"><small>FIG. 01 &nbsp; / &nbsp; WIRELESS HEADPHONES</small></div></div>
<section id="projects"><small>01 / PRACTICAL WORK</small><h2>Featured projects</h2><div class="duo">
<a class="project" id="game" href="game.html">{road}<article><small>PYTHON &nbsp; / &nbsp; PYGAME</small><h3>Space Battle ↗</h3>Pilot a ship, dodge incoming fire and try three variations.</article></a>
<a class="project" id="line" href="line.html"><div class="preview"><canvas width="940" height="278" id="machine" aria-label="Headphone production stations"></canvas></div><article><small>AUTOMATION &nbsp; / &nbsp; PYTHON</small><h3>Headphone production line ↗</h3>Build wireless headphones and test stereo sound, pairing and microphone output.</article></a></div></section>
<section id="homework"><small>02 / COURSEWORK</small><h2>Weekly assignments</h2>{weeklinks}</section>
<section><h2>About this portfolio</h2><p>My Advanced Programming coursework brings together object-oriented Python, version control and industrial monitoring. The <a href="docs.html">engineering notes</a> include the test records, source downloads, references and AI disclosure.</p></section>
<script src="factory.js"></script><script>const routes={{'#game':'game.html','#line':'line.html','#git':'homework.html#merge','#docs':'docs.html'}};if(routes[location.hash])location.replace(routes[location.hash])</script>""")
for i,name in enumerate(names):
    page('game', 'Space Battle · '+name, f"""
<section class="battle"><small>PYGAME / BUILD 0{i}</small><h1>Space Battle<span>.</span></h1>
<div class="tabs">{buttons(i)}</div><p>{notes[i]}</p>
<div class="arcade"><div class="row"><strong>{name}</strong><button id="start" disabled>Loading…</button></div>
<canvas id="arena" width="900" height="500" aria-label="Space Battle two-player game"></canvas>
<div class="row pilots"><b>Yellow　WASD + Q to fire</b><b>Red　Arrows + M to fire</b></div>
<div id="status" aria-live="polite"></div></div>
<div class="actions"><a class="cta" href="Space-Battle.zip" download>Download Pygame ↓</a><a href="{repo}tree/main/space-battle">Python source ↗</a><a href="versions.html">Compare versions →</a></div></section>
<section><h2>Play on your computer</h2><p>Each pilot stays on one side of the divider and can have three shots in flight. Press R after a win to restart. Esc pauses the browser game and exits the desktop version.</p>
<p>The browser game uses JavaScript with the Pygame ship images. To run Python, extract the ZIP, open a terminal in the extracted folder and enter</p><pre>python3 -m pip install pygame==2.6.1
python3 main.py {modes[i]}</pre></section><script src="battle.js"></script>""",i)
cards=''.join(f"""<article><small>BUILD 0{i}</small>{road}<h3>{name}</h3>{notes[i]}<pre>python3 main.py {modes[i]}</pre><a href="{play(i)}">Play this build →</a></article>""" for i,name in enumerate(names))
page('versions','Version control',f"""<section><small>WEEK 02 / GIT</small><h1>Four builds<span>.</span></h1><p>Compare one change at a time. All four modes share a single Python project.</p><div class="grid">{cards}</div></section><section><h2>Version control</h2><p>The entry point reads the mode. The game loop controls the frame rate and background. Each player tracks movement, shots and health.</p><div class="actions"><a href="{repo}commits/main/space-battle/">Python history ↗</a><a href="{repo}blob/main/space-battle/game.py">Game loop ↗</a><a href="Space-Battle.zip">Download all modes ↓</a></div></section>""")

panel=(root/'panel.html').read_text(encoding='utf8').replace('<div class="plant">','<div class="factory"><canvas width="940" height="278" id="machine" aria-label="Animated component feeds, quality checks, assembly and packaging"></canvas></div><div class="plant">')
page('line','Headphone production line',panel+"""<section><h2>Try a blocked feed</h2><p>Set Drivers defects to 100%, select Reset &amp; apply and start. Watch the other buffers fill. Restore Drivers to 9% and reset to resume normal operation. A fault requires Clear fault before Start.</p><p><a href="docs.html">Run the local Python backend →</a> &nbsp; <a href="homework.html#monitoring">Explore the dashboard design →</a></p></section><script src="factory.js"></script><script src="app.js"></script>""")
page('homework','Weekly homework',f"""<section><small>ADVANCED PROGRAMMING / 2026</small><h1>Coursework<span>.</span></h1>{weeklinks}</section>
<section id="merge"><small>WEEK 04</small><h2>Golden Pen · reference example</h2><p>The course schedule names the exercise. Its full instructions remain unconfirmed. In the linked reference repository, pen-finish changed the finish and pen-qc added an ink flow test on the same line. Resolving the conflict kept both changes.</p>
<pre>pen-finish  →  gold finish   ┐
                             ├─ 7ec476e  Gold finish + ink flow test
pen-qc      →  ink flow test ┘</pre><a href="{reference}commit/7ec476e">Inspect the merge ↗</a>
<h3>Pancake recipe</h3><p>The master branch added chocolate chips. A vegan branch replaced milk and egg. After merging, the deleted recipe was recovered with <code>git restore pancakes.txt</code>.</p><a href="{reference}commit/01dc8fc">Recipe merge ↗</a> · <a href="{reference}blob/main/pancakes.txt">Final recipe ↗</a></section>
<section id="monitoring"><small>WEEK 05</small><h2>Industrial monitoring</h2><p>Python samples the line once per second. InfluxDB stores the measurements. Grafana queries them with Flux for six panels covering temperature, machine state, finished units, production and rejects, OEE and time by state.</p><p>The dashboard is configured for local use. Live Docker verification is pending.</p><a href="{repo}blob/main/monitoring/headset.json">Dashboard JSON ↗</a> · <a href="docs.html">Setup guide →</a></section>
<section id="product"><small>WEEK 06</small><h2>Define a product</h2><div class="duo"><img src="headset.svg" alt="Headphone assembly drawing"><p>A flexible headband joins two padded earcups. Matched drivers reproduce stereo sound, and a powered Bluetooth board receives wireless audio. Independent queues preserve accepted parts while a faulty part is replaced. The end-of-line tester simulates a pairing check, a left/right sound check and a microphone check. A failed test sends the headset to the reject bin.<br><br><a href="line.html">Open the production line →</a></p></div></section>""")
page('docs','Engineering notes',f"""<section><small>TECHNICAL DOCUMENTATION</small><h1>Engineering notes<span>.</span></h1><div class="actions"><a class="cta" href="{repo}archive/refs/heads/main.zip">Download Python project ↓</a><a href="{repo}">Repository ↗</a></div>
<h2>Space Battle</h2><p><a href="game.html">Play the browser version</a> or <a href="Space-Battle.zip">download the Python files</a>. Game updates both players, Player handles movement and firing, and Bullet checks for collisions.</p><h2>Local Python HMI</h2><p>Extract the archive, open PowerShell in the folder containing server.py and run these commands. The backend uses the Python standard library.</p><pre>python -m unittest -v
python server.py</pre><p>Open http://127.0.0.1:8765/ and check for the Python label. The public browser demo uses a separate JavaScript simulation.</p><img class="shot" src="evidence/hmi.png" alt="Wireless headphone line running on the Python server"></section>
<section><h2>Efficiency and traceability</h2><p>Availability divides running seconds by planned seconds, including stops after Start. Performance compares assemblies to one per running second. Quality divides packed units by assemblies. Multiplying the three gives OEE. The seeded acceptance run packed 40 headsets in 52 seconds for 76.92% OEE.</p><p>Export the trace before Reset. Each headset references its four part records. The batch UUID keeps serials distinct across runs.</p>
<h2>InfluxDB and Grafana</h2><p>With Docker Desktop running, follow the <a href="{repo}blob/main/README.md">Windows guide</a>. Run setup_env.py once, then start Compose and the server. In a second terminal run verify_live.py while producing headsets.</p><a href="{repo}blob/main/PROJECT_STATUS.md">Verification notes ↗</a></section>
<section><h2>Sources and credits</h2><p><a href="https://advancedprogrammingsrh.github.io/production-line.html">SRH production line</a> · <a href="https://advancedprogrammingsrh.github.io/version-control.html">Git lesson</a> · <a href="https://hamza25aamir-sudo.github.io/hamza25aamir.github.io/index.html">Hamza Aamir’s portfolio</a></p><p>The <a href="https://moamine-ui.github.io/index.html">reference portfolio</a> supplied the page structure, simulation framework, monitoring configuration and Git examples. The merge links show that repository’s history. Codex adapted the design and built a browser version of the supplied Space Battle project.
</p></section>""")

