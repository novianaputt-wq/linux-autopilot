# Testing Record

## Ansible playbook checks

The four playbooks were run in the Debian 13 lab and completed with no failed tasks.

| Module | Expected evidence | Recorded outcome |
|---|---|---|
| Network Inspector | Interfaces, addresses, routes, DNS | `ok=5`, `failed=0` |
| Connection Diagnoser | Gateway, DNS, HTTPS checks | `ok=4`, `failed=0` |
| SSH Security Checker | Service, syntax, effective settings, ports | `ok=6`, `failed=0` |
| Firewall Controller | UFW state, rules, listening sockets | `ok=5`, `failed=0` |

## Example recorded recap

```text
PLAY RECAP
debian-local : ok=5 changed=0 unreachable=0 failed=0
```

## Final test checklist

- [ ] Dashboard opens from the Windows browser.
- [ ] Each of the four module buttons sends the correct request.
- [ ] Each request runs the matching Ansible playbook.
- [ ] Real stdout and errors are displayed in the dashboard.
- [ ] A failed playbook is reported as a failure, not success.
- [ ] `systemctl status linux-autopilot` reports `active (running)`.
- [ ] Dashboard remains available after closing the SSH terminal.
- [ ] Dashboard is unavailable when Debian is powered off (expected for this architecture).
- [ ] Screenshots are captured from the actual running environment.

Update this document if future tests produce different results. Do not claim a test passed unless it was actually run.
