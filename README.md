# Abdelhakem ElNeklawi · Advanced Programming

[Portfolio](https://hneklawi-afk.github.io/) · [Space Battle](space-battle/README.txt)

Site structure and production line adapted from [the reference portfolio](https://github.com/MoAmine-ui/MoAmine-ui.github.io). Run python3 build_site.py to regenerate all nine pages.

## Run the Python line on Windows

Install Python 3.13 with the Python launcher. Download the main ZIP and extract it, or use Git for Windows to clone the repository. Open PowerShell in the folder containing server.py. Commands below use python. If your installation uses the launcher, substitute py.

    python --version
    python -m unittest -v
    python server.py

Open http://127.0.0.1:8765/ in Chrome. The label must say Python. Use Ctrl+C in PowerShell to stop the server. No pip packages are needed for the simulation. The public website runs a separate JavaScript approximation with a different random generator. Its counters stay in that tab and never feed the database.

1. Choose target 12 and expand Batch settings. Reset & apply starts a fresh batch in standby. All connected local tabs share one machine.
2. Start, wait a few seconds and press Stop. Production halts but planned time continues. Start resumes. Simulate fault blocks production, Start and Reset. Clear fault returns to Standby. Start again explicitly.
3. Export batch trace before resetting. Each batch UUID scopes its serial numbers. Match a headset’s parts with the components array. Rejection reasons are retained there, including after the 60-event screen log rolls over.
4. Force Drivers to 100% and reset. Other buffers fill to five. No assembly is possible. After 100 unsuccessful productive cycles the watchdog trips. Clear, restore Drivers to 9%, reset and restart. Assembly at 100% instead exercises final rejection.

## Historian and dashboard on Windows

Docker Desktop with Linux containers and Compose v2 is required for this section. Start Docker Desktop and wait for its engine. Stop the Python server before the first setup so it reloads the generated settings.

    docker version
    docker compose version
    python setup_env.py
    docker compose config --quiet
    docker compose up -d --wait
    docker compose ps
    python server.py

Run setup_env.py once. It creates private random values from .env.example and refuses to replace an existing .env. Keep .env out of Git and screenshots. The initial database and Grafana credentials persist in named volumes. Editing .env later does not rotate them. This is a local classroom configuration with a shared bootstrap token. Use separate restricted read and write tokens, TLS and authenticated gateways in a real deployment.

Start the HMI and wait for Writing / HTTP 204. Open http://127.0.0.1:3000/d/headset-line and sign in as admin with GRAFANA_PASSWORD from .env. Select the last 15 minutes. In a second PowerShell window in this folder run

    python verify_live.py

This queries the last two minutes directly for all eleven fields, fetches the provisioned dashboard and sends each panel query through Grafana. Expect six nonempty query results. Inspect the chart labels and values visually too. Trigger a fault for five seconds, clear and restart. Confirm a downtime interval, a flat packed count during the fault and a falling temperature. Save a genuine dashboard screenshot before claiming verification.

If a health check fails, use docker compose logs --tail 60 influxdb grafana locally. Check ports 8086 and 3000, volume credentials and Docker file sharing. Use docker compose down to stop while retaining volumes. Do not remove volumes unless you intend to erase history. The course image versions are pinned for local compatibility. No live Docker result has been recorded here.

## How to read the model

line.py owns the line. A tick represents one second. Four ComponentMaker instances draw independent Bernoulli outcomes from a seeded generator in fixed order. A full buffer suppresses its maker. Each FIFO feeds one complete kit. A final defect represents a process failure after kitting, including simulated loss of a part. Packaging rechecks the kit. Temperature approaches 64 °C while running or 22 °C otherwise by 8% of the difference per tick.

Planned seconds run from first Start through target completion, including stops and faults. Availability = running / planned. Performance = assembled / running at one ideal assembly per second. Quality = packed / assembled. A zero denominator displays zero. OEE is their product. Performance includes component starvation. Dashboard state distribution counts samples at a nominal 1 Hz, so missing samples bias time estimates. Counters reset per batch. The Python clock runs independently of browser polling. A bounded worker queue can drop samples during outages. Batch trace is memory-only until exported.

