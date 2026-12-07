# Automation Workflow

## Where the automation lives

The actual task instructions are the YAML files in `playbooks/`. Flask selects and starts the matching playbook instead of replacing Ansible as the automation engine.

## Module mapping

| Dashboard ID | Playbook | Purpose |
|---|---|---|
| `network` | `01-network-inspector.yml` | Network interfaces, addresses, routes, gateway, and DNS |
| `connection` | `02-connection-diagnoser.yml` | Gateway, DNS, and HTTPS connectivity checks |
| `ssh` | `03-ssh-security-checker.yml` | SSH service, configuration syntax, effective settings, and listening ports |
| `firewall` | `04-firewall-controller.yml` | UFW status, rules, and listening sockets |
| `docker` | `05-container-deployment.yml` | Docker Compose deployment and HTTP health check |
| `inspector` | `06-container-inspector.yml` | Container status, resource usage, and recent logs |

## Example: Network Inspector

1. User clicks Network Inspector.
2. JavaScript sends `POST /api/run/network`.
3. Flask checks the requested ID against its automation mapping.
4. Flask runs `ansible-playbook` with `01-network-inspector.yml`.
5. Ansible reads the inventory and configuration.
6. Tasks execute on the Debian target.
7. Ansible returns output and a process return code.
8. Flask sends the result to JavaScript.
9. Dashboard terminal displays the execution output.

## Automation behavior

The modules have different operational scopes:

- Network Inspector, Connection Diagnoser, SSH Security Checker, and Firewall Controller perform inspection and diagnosis.
- Container Automation performs an operational Docker deployment. It can create or update Docker resources.
- Container Inspector performs read-only inspection of Docker containers, resource usage, and recent logs.

The project currently targets one local Debian lab machine. It should not be described as a multi-server orchestration platform or as an automatic remediation system.
