# LINUX AUTOPILOT
### DevOps Automation & Infrastructure Orchestration Platform

LINUX AUTOPILOT is a web-based DevOps automation platform that integrates Flask, Ansible, Docker, and Debian Linux.

Users can execute infrastructure inspections, network diagnosis, SSH security audits, and container deployment through a single dashboard. Flask processes each request, Ansible executes the corresponding YAML playbook, and the actual execution result is displayed in the dashboard.

> **Project scope:** the platform combines read-only inspection modules with an operational Docker deployment module. It is currently designed for a single Debian lab machine.

## 1. Project overview

The project combines three competencies:

1. **Linux:** the system being inspected, including network interfaces, routes, DNS, connectivity, SSH, and UFW.
2. **Ansible:** the automation engine that executes tasks described in YAML playbooks.
3. **Automation:** the dashboard workflow that triggers the correct playbook and displays its real execution output.

The dashboard is the control panel. The automation instructions are stored in the `playbooks/` directory.

## 2. Why this project?

Linux administrators often repeat checks when diagnosing network or security issues. LINUX AUTOPILOT groups common checks into named modules and provides one interface to run them consistently.

The project demonstrates how a web interface can be connected to infrastructure automation rather than being only a static dashboard.

## 3. What can it do?

| Dashboard module | Ansible playbook | Function |
|---|---|---|
| Network Inspector | `01-network-inspector.yml` | Inspects interfaces, IP addresses, routes, gateway, and DNS |
| Connection Diagnoser | `02-connection-diagnoser.yml` | Checks gateway, DNS resolution, and HTTPS connectivity |
| SSH Security Checker | `03-ssh-security-checker.yml` | Audits SSH service, configuration syntax, effective settings, and listening ports |
| Firewall Controller | `04-firewall-controller.yml` | Inspects UFW status, firewall rules, and listening sockets |
| Container Automation | `05-container-deployment.yml` | Builds and deploys an application using Docker Compose and verifies HTTP availability |
| Container Inspector | `06-container-inspector.yml` | Inspects containers, resource usage, and recent application logs |

**Important:** The first four modules perform inspection and diagnosis. Firewall Controller does not modify firewall rules. Container Automation performs an actual Docker deployment, while Container Inspector is read-only.

## 4. How the system works

```mermaid
flowchart TD
    A[User clicks a dashboard module] --> B[Browser JavaScript]
    B -->|POST /api/run/module| C[Flask application]
    C --> D[Select matching Ansible playbook]
    D --> E[ansible-playbook command]
    E --> F[Inventory and Ansible configuration]
    F --> G[Debian Linux target]
    G --> H[Actual command results]
    H --> I[Flask returns JSON]
    I --> J[Dashboard terminal displays output]
```

Example: when the user selects **Network Inspector**:

1. Browser JavaScript sends a request to `/api/run/network`.
2. Flask validates the module ID.
3. Flask selects `playbooks/01-network-inspector.yml`.
4. Flask starts `ansible-playbook`.
5. Ansible reads `ansible.cfg` and `inventory/hosts.ini`.
6. The playbook runs inspection tasks on Debian.
7. Ansible returns the execution output.
8. Flask sends the result to the browser as JSON.
9. JavaScript displays the result in the dashboard.

## 5. Where is the automation?

| Path | Responsibility |
|---|---|
| `playbooks/01-network-inspector.yml` | Network interface, IP, route, gateway, and DNS inspection |
| `playbooks/02-connection-diagnoser.yml` | Gateway, DNS, and HTTPS connectivity tests |
| `playbooks/03-ssh-security-checker.yml` | SSH service and security configuration inspection |
| `playbooks/04-firewall-controller.yml` | UFW rules and listening port inspection |
| `playbooks/05-container-deployment.yml` | Docker Compose deployment and HTTP health check |
| `playbooks/06-container-inspector.yml` | Container status, resource usage, and log inspection |
| `inventory/hosts.ini` | Ansible target host |
| `ansible.cfg` | Ansible configuration |
| `web/app.py` | Flask backend and Ansible execution handler |
| `web/static/js/app.js` | Dashboard interaction and result display |
| `deployments/demo-web/` | Demo application Docker and Compose files |
| `tools/` | Project maintenance utilities |

The first four playbooks perform inspection and diagnosis. Container Automation deploys the demo application, while Container Inspector is read-only.

## 6. Technology stack

- Debian GNU/Linux 13 (Trixie)
- Python 3 and Flask
- Ansible Core
- Ansible community.docker collection
- Docker Engine and Docker Compose
- YAML
- HTML, CSS, and JavaScript
- systemd

GitHub's **Languages** panel is calculated automatically from committed source files.

## 7. Repository structure

```text
linux-autopilot/
├── README.md
├── .gitignore
├── .gitattributes
├── ansible.cfg
├── inventory/
│   └── hosts.ini
├── playbooks/
│   ├── 01-network-inspector.yml
│   ├── 02-connection-diagnoser.yml
│   ├── 03-ssh-security-checker.yml
│   ├── 04-firewall-controller.yml
│   ├── 05-container-deployment.yml
│   └── 06-container-inspector.yml
├── deployments/
│   └── demo-web/
│       ├── Dockerfile
│       ├── compose.yaml
│       └── index.html
├── docs/
│   ├── architecture.md
│   ├── automation-workflow.md
│   ├── conclusion.md
│   ├── installation.md
│   ├── security-and-scope.md
│   └── testing.md
├── screenshots/
│   └── README.md
├── tools/
│   ├── prepare_update.py
│   └── update_dashboard.py
└── web/
    ├── app.py
    ├── requirements.txt
    ├── templates/index.html
    └── static/
        ├── css/style.css
        └── js/app.js

## 9. Testing and evidence

The inspection and diagnosis playbooks were tested in the lab. Container deployment and inspection were also tested. The Network Inspector returned actual interface, IP, route, DNS, and DNS-resolution information.

Recorded Network Inspector recap:

```text
PLAY RECAP
debian-local : ok=5 changed=0 unreachable=0 failed=0
```

This is evidence of a successful read-only inspection run. Capture fresh screenshots from the current dashboard and terminal when preparing the final public portfolio.

See [docs/testing.md](docs/testing.md) for the test checklist.


## 10. Screenshots and demonstration

### 01. Main Dashboard
![Main Dashboard](screenshots/01-dashboard.png)

### 02. Network Inspector
![Network Inspector](screenshots/02-network-inspector-detail.png)

### 03. Connection Diagnoser
![Connection Diagnoser](screenshots/03-connection-diagnoser.png)

### 04. SSH Security Checker
![SSH Security Checker](screenshots/04-ssh-security.png)

### 05. Firewall Controller
![Firewall Controller](screenshots/05-firewall-inspector.png)

### 06. Container Deployment
![Container Deployment](screenshots/06-container-deployment.png)

### 07. Container Inspector
![Container Inspector](screenshots/07-container-inspector.png)

### 08. Systemd Service
![Systemd Service](screenshots/08-systemd-service.png)

All screenshots must come from genuine project execution.

## 11. Security and limitations

- The current inventory targets one local Debian machine.
- Network, SSH, and firewall modules perform inspection and diagnosis.
- Container Automation changes Docker resources by deploying the demo application.
- Container Inspector performs read-only inspection.
- The dashboard currently has no authentication. Restrict access to trusted devices on the lab network.
- Do not expose the Flask development server directly to the public internet.
- Never commit passwords, private keys, tokens, or other secrets.

## 12. Project status

Implemented:

- Flask dashboard with six automation modules.
- Flask-to-Ansible execution workflow.
- Six Ansible playbooks.
- Local Debian inventory and Ansible configuration.
- Docker Compose application deployment.
- HTTP health check after deployment.
- Container inspection for container status, resource usage, and recent logs.
- systemd service for background dashboard operation.

Portfolio tasks:

- Add genuine screenshots and a demonstration video.
- Review repository files and `.gitignore`.
- Verify the final GitHub repository and README.

## Contributors

<a href="https://github.com/novianaputt-wq">
  <img src="https://github.com/novianaputt-wq.png" width="80" alt="novianaputt-wq">
</a>

**[novianaputt-wq](https://github.com/novianaputt-wq)**

## Languages

- Python
- JavaScript
- HTML
- CSS
- YAML
- Dockerfile
- Markdown
