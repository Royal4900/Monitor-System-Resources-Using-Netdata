## Interview Prep Notes

**1. Why choose Netdata for lightweight monitoring?**  
Key points: zero configuration, second-level granularity, web UI, open-source.

**2. How do you access the dashboard?**  
Example: `http://localhost:19999` from the host running the container.

**3. What metrics can you monitor?**  
List CPU, memory, disk, network, Docker containers, alerts, logs.

**4. How do you inspect Netdata logs?**  
Mention `/var/log/netdata` inside the container or `docs/logs/` on the host.

**5. How do you stop or remove the monitoring stack?**  
Commands: `docker compose down`, optional `docker volume rm netdata-lib netdata-cache`.

Add additional Q&A below as needed.

