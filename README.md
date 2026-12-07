# LINUX AUTOPILOT
### Ansible-Powered Linux Network Automation & Security Dashboard

LINUX AUTOPILOT is a web-based dashboard for running repeatable Linux network and security inspections through Ansible. Instead of typing every inspection command manually, a user selects a module from the dashboard. The application calls Ansible, Ansible runs the selected YAML playbook on Debian, and the result is returned to the dashboard terminal.

> **Project scope:** the current modules perform inspection and diagnosis. They do not automatically change network, SSH, or firewall configuration.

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

| Dashboard module | Linux task |
|---|---|
| Network Inspector | Inspect interfaces, IP addresses, routes, gateway, DNS configuration, and DNS resolution |
| Connection Diagnoser | Check gateway reachability, DNS resolution, and HTTPS connectivity |
| SSH Security Checker | Inspect SSH service state, validate SSH configuration, inspect effective SSH settings and listening ports |
| Firewall Controller | Inspect UFW status, firewall rules, and listening sockets |

**Important:** despite the display name “Firewall Controller”, the current playbook is read-only. It inspects firewall state; it does not add, remove, or modify rules.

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
| `playbooks/` | Actual automation instructions written in Ansible YAML |
| `inventory/hosts.ini` | Defines which Linux host Ansible targets |
| `ansible.cfg` | Defines Ansible defaults, including inventory and Python interpreter |
| `web/app.py` | Flask backend; validates requests and invokes `ansible-playbook` |
| `web/static/js/app.js` | Sends dashboard actions to Flask and displays returned output |
| `web/templates/index.html` | Dashboard page structure |
| `web/static/css/style.css` | Dashboard appearance |

A simple analogy:
- Dashboard = control panel
- Flask = dispatcher connecting the panel to Ansible
- Ansible = automation engine
- YAML playbook = task instructions
- Inventory = target list
- Debian = machine being inspected

## 6. Technology stack

- Debian GNU/Linux 13 (Trixie)
- Python 3
- Flask
- Ansible Core
- YAML
- HTML
- CSS
- JavaScript
- systemd (to keep the Flask dashboard running as a background service)

GitHub's **Languages** panel is calculated from the actual source files committed to the repository. It is not manually configured in this README.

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
│   └── 04-firewall-controller.yml
├── docs/
│   ├── architecture.md
│   ├── automation-workflow.md
│   ├── installation.md
│   ├── testing.md
│   └── security-and-scope.md
├── screenshots/
│   └── README.md
├── reports/
└── web/
    ├── app.py
    ├── requirements.txt
    ├── static/
    │   ├── css/style.css
    │   └── js/app.js
    └── templates/index.html
```

`web/venv/`, backups, temporary files, logs, and local secrets should not be committed.

## 8. Installation and configuration

This guide describes the tested lab layout. Adjust the inventory and dashboard bind address if using a different environment.

### Requirements

- Debian 13 or a compatible Debian-based Linux system
- Python 3 and `venv`
- Ansible Core
- Git

### Install dependencies

```bash
apt update
apt install -y python3 python3-venv python3-pip ansible git
```

### Create the Python environment

```bash
cd /root/linux-autopilot/web
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

### Configure Ansible

Check `ansible.cfg` and `inventory/hosts.ini`. In the current single-VM lab, Ansible runs locally against the same Debian VM using `ansible_connection=local`. This means a separate remote Linux server is not required for the demonstrated setup.

### Run the dashboard manually for a first test

```bash
cd /root/linux-autopilot/web
./venv/bin/python app.py
```

Open the dashboard using the address and port configured in `web/app.py`. In the demonstrated lab, it is:

`http://192.168.10.50:3001`

Stop the manual process with `Ctrl+C` only when testing this foreground mode.

### Run as a background service

The lab uses systemd so the Flask process can continue after the SSH terminal is closed:

```bash
systemctl status linux-autopilot --no-pager
systemctl enable --now linux-autopilot
```

Useful service commands:

```bash
systemctl status linux-autopilot
systemctl restart linux-autopilot
systemctl stop linux-autopilot
journalctl -u linux-autopilot -f
```

The Debian VM must remain powered on and reachable. Running Flask as a service does not make the dashboard available while the VM is shut down.

## 9. Testing and evidence

The four playbooks were tested in the lab and completed without failed tasks. The Network Inspector test returned actual interface, IP, route, DNS, and DNS-resolution information.

Recorded Network Inspector recap:

```text
PLAY RECAP
debian-local : ok=5 changed=0 unreachable=0 failed=0
```

This is evidence of a successful read-only inspection run. Capture fresh screenshots from the current dashboard and terminal when preparing the final public portfolio.

See [docs/testing.md](docs/testing.md) for the test checklist.

## 10. Screenshots and demonstration

Add genuine screenshots from your own running environment to `screenshots/`. Suggested evidence:

1. `01-dashboard.png` — full dashboard showing the four modules.
2. `02-network-inspector.png` — Network Inspector output and successful recap.
3. `03-connection-diagnoser.png` — connectivity test output.
4. `04-ssh-security.png` — SSH inspection output.
5. `05-firewall-inspector.png` — UFW inspection output.
6. `06-systemd-service.png` — `systemctl status linux-autopilot`.

Do not use fabricated terminal output or screenshots. A short demo video should show selecting a module, the real Ansible output, and the result displayed in the dashboard.

## 11. Security and limitations

- The current lab inventory targets the local Debian machine; it is not yet a multi-server deployment.
- The current playbooks are intended for inspection and diagnosis.
- Do not publish passwords, private SSH keys, tokens, or sensitive host information.
- The Flask development server is suitable for this controlled lab demonstration, not a production internet-facing deployment.
- Restrict dashboard access to trusted devices on the lab network.
- Review playbooks before running them on another machine.

## 12. Project status

Implemented:
- Flask dashboard with four automation modules.
- Flask-to-Ansible execution flow.
- Four tested read-only Ansible playbooks.
- Local Debian inventory and Ansible configuration.
- systemd service configuration for background dashboard operation.

Portfolio completion tasks:
- Add genuine screenshots and a demonstration video.
- Verify the final repository contains all required source files.
- Review secrets and `.gitignore`.
- Publish the repository and test the README on GitHub.
