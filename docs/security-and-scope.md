# Security and Project Scope

## Current scope

LINUX AUTOPILOT currently performs Linux network and security inspection. It is a learning and portfolio lab demonstrating the integration of a dashboard, Flask, Ansible, and Debian Linux.

## Important limitations

- One Debian VM is used as both control node and local target.
- The first four playbooks are read-only; Container Automation deploys Docker resources, while Container Inspector is read-only.
- The firewall module inspects UFW; it does not change firewall rules.
- The SSH module inspects SSH configuration; it does not harden SSH automatically.
- The dashboard depends on the Debian VM being powered on and reachable.

## Safe publication

Before publishing:
- Check that no passwords, tokens, private keys, or sensitive IPs are committed.
- Keep virtual environments, backups, logs, and temporary files out of Git.
- Restrict access to the dashboard in the lab.
- Review all playbooks before running them on a different system.

The Flask development server is intended for the controlled lab environment, not direct public production exposure.
