# Automation Workflow

## Where the automation lives

The actual task instructions are the YAML files in `playbooks/`. Flask does not contain the Linux inspection commands as a substitute for Ansible; it selects and starts the matching playbook.

## Module mapping

| Dashboard ID | Playbook | Purpose |
|---|---|---|
| `network` | `01-network-inspector.yml` | Network interface, address, route, gateway, DNS checks |
| `connection` | `02-connection-diagnoser.yml` | Gateway, DNS, and HTTPS connectivity checks |
| `ssh` | `03-ssh-security-checker.yml` | SSH service, configuration syntax, effective settings, listening ports |
| `firewall` | `04-firewall-controller.yml` | UFW status, rules, and listening sockets |

## Example: Network Inspector

1. User clicks Network Inspector.
2. JavaScript sends `POST /api/run/network`.
3. Flask checks the requested ID against its automation mapping.
4. Flask runs `ansible-playbook` with `01-network-inspector.yml`.
5. Ansible reads the inventory and configuration.
6. Tasks execute on the Debian target.
7. Ansible returns output and a process return code.
8. Flask sends the result to JavaScript.
9. Dashboard terminal displays the real output.

## Read-only behavior

The current modules gather diagnostic information. They should not be described as auto-remediation or configuration-management features unless the playbooks are deliberately extended and separately tested for those changes.
