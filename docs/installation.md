# Installation Guide

## 1. Prepare Debian

Install the required packages:

```bash
apt update
apt install -y python3 python3-venv python3-pip ansible git
```

## 2. Get the project files

Clone the GitHub repository after it has been published:

```bash
git clone https://github.com/novianaputt-wq/linux-autopilot.git
cd linux-autopilot
```

Replace `USERNAME` with the actual GitHub account name.

## 3. Prepare Flask

```bash
cd web
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

## 4. Check Ansible configuration

Review:

- `../ansible.cfg`
- `../inventory/hosts.ini`

The provided lab uses a local Debian target. For another target, configure the inventory and access method deliberately before running any playbook.

## 5. Validate Ansible

From the repository root:

```bash
ansible --version
ansible-inventory --list
ansible-playbook playbooks/01-network-inspector.yml --syntax-check
```

## 6. Start the dashboard

```bash
cd web
./venv/bin/python app.py
```

Use the bind address and port configured in `app.py`. In the demonstrated lab the URL is `http://192.168.10.50:3001`.

For persistent background operation, configure the systemd unit for the local installation path. The example unit used in the lab is named `linux-autopilot.service`; review its `WorkingDirectory` and `ExecStart` before using it on a different installation.
