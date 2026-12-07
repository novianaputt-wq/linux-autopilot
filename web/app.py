
from collections import deque
from datetime import datetime, timezone
from pathlib import Path
import socket
import subprocess
from threading import Lock
from time import perf_counter

from flask import Flask, jsonify, render_template

app = Flask(__name__)

PROJECT_DIR = Path(__file__).resolve().parent.parent
PLAYBOOK_DIR = PROJECT_DIR / "playbooks"

AUTOMATIONS = {
    "network": {
        "name": "Network Inspector",
        "file": "01-network-inspector.yml"
    },
    "connection": {
        "name": "Connection Diagnoser",
        "file": "02-connection-diagnoser.yml"
    },
    "ssh": {
        "name": "SSH Security Checker",
        "file": "03-ssh-security-checker.yml"
    },
    "firewall": {
        "name": "Firewall Controller",
        "file": "04-firewall-controller.yml"
    },
    "docker": {
        "name": "Container Automation",
        "file": "05-container-deployment.yml"
    },
    "inspector": {
        "name": "Container Inspector",
        "file": "06-container-inspector.yml"
    }
}

execution_history = deque(maxlen=50)
history_lock = Lock()
metrics_lock = Lock()
cpu_previous = None


def record_execution(automation, success, duration):
    with history_lock:
        execution_history.appendleft({
            "name": automation["name"],
            "success": success,
            "finished_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "duration_seconds": round(duration, 2)
        })


@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/api/automations", methods=["GET"])
def get_automations():
    return jsonify(AUTOMATIONS)


@app.route("/api/metrics", methods=["GET"])
def get_metrics():
    global cpu_previous

    try:
        cpu_fields = Path("/proc/stat").read_text().splitlines()[0].split()
        cpu_values = [int(value) for value in cpu_fields[1:]]
        if len(cpu_values) < 4:
            raise ValueError("Incomplete CPU counters")

        total_ticks = sum(cpu_values)
        idle_ticks = cpu_values[3] + (cpu_values[4] if len(cpu_values) > 4 else 0)
        with metrics_lock:
            previous = cpu_previous
            cpu_previous = (total_ticks, idle_ticks)

        cpu_percent = None
        if previous is not None:
            total_delta = total_ticks - previous[0]
            idle_delta = idle_ticks - previous[1]
            if total_delta > 0:
                cpu_percent = round(max(0, min(100, (1 - idle_delta / total_delta) * 100)), 1)

        memory_fields = {}
        for line in Path("/proc/meminfo").read_text().splitlines():
            key, value, *_ = line.replace(":", "").split()
            if key in ("MemTotal", "MemAvailable"):
                memory_fields[key] = int(value)

        total_memory = memory_fields["MemTotal"]
        available_memory = memory_fields["MemAvailable"]
        used_memory = max(0, total_memory - available_memory)
        release_fields = dict(
            line.split("=", 1)
            for line in Path("/etc/os-release").read_text().splitlines()
            if "=" in line
        )
        operating_system = release_fields.get(
            "PRETTY_NAME", release_fields.get("NAME", "Unknown")
        ).strip('"')

        return jsonify({
            "hostname": socket.gethostname(),
            "operating_system": operating_system,
            "cpu_percent": cpu_percent,
            "ram_percent": round(used_memory / total_memory * 100, 1),
            "ram_used_mb": round(used_memory / 1024, 1),
            "ram_total_mb": round(total_memory / 1024, 1)
        })
    except (OSError, ValueError, IndexError, KeyError):
        app.logger.exception("Unable to collect system metrics")
        return jsonify({"message": "Unable to collect system metrics."}), 500


@app.route("/api/history", methods=["GET"])
def get_history():
    with history_lock:
        return jsonify({"history": list(execution_history)})


@app.route("/api/run/<automation_id>", methods=["POST"])
def run_automation(automation_id):
    automation = AUTOMATIONS.get(automation_id)

    if automation is None:
        return jsonify({
            "success": False,
            "message": "Automation tidak ditemukan."
        }), 404

    playbook = PLAYBOOK_DIR / automation["file"]
    started = perf_counter()

    try:
        result = subprocess.run(
            ["ansible-playbook", str(playbook)],
            cwd=PROJECT_DIR,
            capture_output=True,
            text=True,
            timeout=90,
            check=False
        )
        duration = perf_counter() - started
        success = result.returncode == 0
        record_execution(automation, success, duration)

        return jsonify({
            "success": success,
            "name": automation["name"],
            "output": result.stdout,
            "error": result.stderr,
            "return_code": result.returncode
        })

    except subprocess.TimeoutExpired:
        record_execution(automation, False, perf_counter() - started)
        return jsonify({
            "success": False,
            "message": "Automation melewati batas waktu 90 detik."
        }), 504

    except Exception:
        app.logger.exception("Automation execution failed")
        record_execution(automation, False, perf_counter() - started)
        return jsonify({
            "success": False,
            "message": "Terjadi kesalahan saat menjalankan automation."
        }), 500


if __name__ == "__main__":
    app.run(
        host="192.168.10.50",
        port=3001,
        debug=False
    )
