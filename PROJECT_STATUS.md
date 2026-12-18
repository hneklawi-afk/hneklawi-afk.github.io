# Verification record

* Run python3 -m unittest -v for nine model, control, configuration and writer checks. Run python3 check_game.py with Pygame installed for the four headless game checks.
* [Local Grafana](evidence/dashboard.png) used InfluxDB 2.10.3 and Grafana 11.0.0. [Recorded batch](evidence/result.json) and [genealogy](evidence/trace.json) cover 200 components and 42 assemblies. Six downtime ticks increased planned time from 52 to 58 seconds.
* [Docker log](evidence/docker.txt) records a second deployment in an isolated Ubuntu ARM64 VM. Both services passed health checks. The host Python process sent simulation data, followed by direct Flux readback and seven Grafana query checks.
* [A/B comparison](evidence/compare.txt) is a separate generated dataset. [Pen trials](evidence/pen.txt) used the SRH code. Golden Pen is a reconstruction from the public calendar, which gives no exact conflict text.
* GitHub Pages runs a browser simulation. The dashboard image and public trace are recorded evidence. Live telemetry requires the local stack. All physical measurements and inspection results are simulated.
