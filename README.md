## Netdata Monitoring Lab

This project completes **Task 7: Monitor system resources using Netdata** from the Elevate Labs internship brief. It provides everything needed to spin up Netdata in Docker, capture monitoring screenshots, and answer the interview questions.

### Project Structure
- `README.md`: Quick start and task rubric alignment.
- `docker-compose.yml`: Reproducible Netdata stack.
- `scripts/run-netdata.ps1`: Convenience script for Windows PowerShell users.
- `docs/monitoring-checklist.md`: Step-by-step worksheet to gather required evidence.
- `docs/interview-answers.md`: Prompt sheet for the interview questions.

### Prerequisites
- Windows, macOS, or Linux with Docker Desktop / Engine installed.
- Free TCP port `19999`.
- At least 2 CPU cores and 2 GB RAM available for the container.

### Quick Start
1. **Clone or download** this repository on the monitoring host.
2. **Start Netdata with Docker Compose**
   ```powershell
   docker compose up -d
   ```
   or with the provided script:
   ```powershell
   ./scripts/run-netdata.ps1 start
   ```
3. **Open the dashboard** at http://localhost:19999 and explore CPU, memory, disk, and Docker panels.
4. **Capture evidence** following `docs/monitoring-checklist.md`.
5. **Stop the stack** when finished:
   ```powershell
   docker compose down
   ```

### Automated Screenshot Capture
1. Install Python 3.9+ and run:
   ```powershell
   pip install -r requirements.txt
   playwright install chromium
   ```
2. Make sure Netdata is already running and reachable (default `http://localhost:19999`).
3. Capture the dashboard:
   ```powershell
   python scripts/capture_dashboard.py --output docs/screenshots/netdata.png
   ```
   Adjust `--url`, `--wait`, or viewport flags if needed. The script stores the PNG under `docs/screenshots/`.

### Deliverables
- Screenshot of the Netdata dashboard showing live metrics.
- Notes on alerts/logs and observations (template in `docs/monitoring-checklist.md`).
- Answers for the interview questions (see `docs/interview-answers.md`).

### Troubleshooting
- If port `19999` is in use, edit `docker-compose.yml` and change the host port mapping.
- Ensure Docker Desktop is running; the container will exit immediately otherwise.
- Run `docker logs netdata` for detailed diagnostics. The full log path `/var/log/netdata` is mapped to the host for inspection.

