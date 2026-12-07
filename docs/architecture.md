# System Architecture

## Components and responsibilities

| Component | Role |
|---|---|
| Browser dashboard | User interface for selecting an inspection module |
| JavaScript | Sends an HTTP request and renders the response |
| Flask | Validates the requested module and launches Ansible |
| Ansible CLI | Executes the selected playbook |
| `ansible.cfg` | Sets Ansible defaults |
| Inventory | Identifies the managed host |
|YAML playbooks | Describe inspection, diagnosis, and Docker deployment tasks
| Debian Linux | Target system where tasks are executed |

## Current lab topology

The current demonstration uses one Debian 13 virtual machine as both the Ansible control node and the local target. The inventory uses `ansible_connection=local`. The Windows host accesses the dashboard through a browser on the host-only network.

This is a single-machine lab design, not a claim that multiple remote servers are managed.

## Request sequence

```mermaid
sequenceDiagram
    participant U as User / Browser
    participant F as Flask
    participant A as Ansible
    participant L as Debian Linux
    U->>F: POST /api/run/network
    F->>F: Validate module ID
    F->>A: Run selected YAML playbook
    A->>L: Execute inspection tasks locally
    L-->>A: Command results
    A-->>F: stdout, stderr, return code
    F-->>U: JSON response
    U->>U: Display output in dashboard
```
