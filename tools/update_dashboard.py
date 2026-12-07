from pathlib import Path
from datetime import datetime
import shutil

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"

timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup = ROOT / "backups" / f"dashboard-{timestamp}"

files = {
    "templates/index.html": r'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#0b1120">
    <title>Linux Autopilot | Dashboard</title>

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
<div class="app-shell">

    <aside class="sidebar" id="sidebar">
        <a href="#overview" class="brand">
            <span class="brand-mark"><i data-lucide="terminal"></i></span>
            <span>LINUX<span class="brand-accent">AUTOPILOT</span>
                <small>NETWORK AUTOMATION</small>
            </span>
        </a>

        <div class="nav-label">WORKSPACE</div>
        <nav class="side-nav">
            <a href="#overview" class="nav-link active">
                <i data-lucide="layout-dashboard"></i> Overview
            </a>
            <a href="#automations" class="nav-link">
                <i data-lucide="workflow"></i> Automations
            </a>
            <a href="#terminal-panel" class="nav-link">
                <i data-lucide="terminal-square"></i> Terminal
            </a>
            <a href="#activity" class="nav-link">
                <i data-lucide="history"></i> Activity History
            </a>
        </nav>

        <div class="nav-label system-label">SYSTEM MODULES</div>
        <nav class="side-nav">
            <a href="#network-card" class="nav-link">
                <i data-lucide="network"></i> Network Inspector
            </a>
            <a href="#connection-card" class="nav-link">
                <i data-lucide="activity"></i> Connection Diagnoser
            </a>
            <a href="#ssh-card" class="nav-link">
                <i data-lucide="shield-check"></i> SSH Security
            </a>
            <a href="#firewall-card" class="nav-link">
                <i data-lucide="shield"></i> Firewall Controller
            </a>
        </nav>

        <div class="sidebar-bottom">
            <div class="connection-card">
                <span class="pulse-dot"></span>
                <div><strong>LAB ENVIRONMENT</strong><small>Debian 13 · Local Node</small></div>
            </div>
            <div class="sidebar-version">LINUX AUTOPILOT <span>v1.0</span></div>
        </div>
    </aside>

    <main class="main-content" id="overview">
        <header class="topbar">
            <button class="mobile-menu" id="menuToggle" aria-label="Toggle menu">
                <i data-lucide="menu"></i>
            </button>
            <div class="breadcrumb">Workspace <span>/</span> <strong>Overview</strong></div>
            <div class="topbar-right">
                <div class="system-indicator">
                    <span class="pulse-dot"></span>
                    <span id="connectionText">Checking connection</span>
                </div>
                <div class="top-date" id="currentDate">--</div>
            </div>
        </header>

        <section class="page-content">
            <section class="welcome-section">
                <div>
                    <div class="eyebrow"><span></span> LINUX NETWORK OPERATIONS</div>
                    <h1>Automation <span>Control Center</span></h1>
                    <p>Monitor, diagnose, and audit your Linux infrastructure from one workspace.</p>
                </div>
                <div class="welcome-art">
                    <div class="art-ring ring-one"></div>
                    <div class="art-ring ring-two"></div>
                    <i data-lucide="server-cog"></i>
                    <span class="art-status"></span>
                </div>
            </section>

            <section class="section-block">
                <div class="section-heading">
                    <div>
                        <div class="section-kicker">ENVIRONMENT</div>
                        <h2>System Overview</h2>
                    </div>
                    <span class="live-label"><span class="pulse-dot"></span> DASHBOARD STATUS</span>
                </div>

                <div class="overview-grid">
                    <article class="overview-card">
                        <div class="overview-icon green"><i data-lucide="server"></i></div>
                        <div class="overview-meta">HOST ENVIRONMENT</div>
                        <h3>Debian 13</h3>
                        <p>Linux server platform</p>
                    </article>
                    <article class="overview-card">
                        <div class="overview-icon blue"><i data-lucide="workflow"></i></div>
                        <div class="overview-meta">AUTOMATION ENGINE</div>
                        <h3>Ansible</h3>
                        <p>Playbook execution</p>
                    </article>
                    <article class="overview-card">
                        <div class="overview-icon purple"><i data-lucide="layers"></i></div>
                        <div class="overview-meta">AVAILABLE MODULES</div>
                        <h3>04 Modules</h3>
                        <p>Linux audit and diagnostics</p>
                    </article>
                    <article class="overview-card">
                        <div class="overview-icon amber"><i data-lucide="activity"></i></div>
                        <div class="overview-meta">API CONNECTION</div>
                        <h3 id="apiStatus">Checking...</h3>
                        <p id="apiDescription">Flask service status</p>
                    </article>
                </div>
            </section>

            <section class="section-block" id="automations">
                <div class="section-heading">
                    <div>
                        <div class="section-kicker">AUTOMATION CENTER</div>
                        <h2>Linux Automation Modules</h2>
                        <p class="section-description">Select a module to execute its Ansible playbook.</p>
                    </div>
                    <span class="module-count">04 AVAILABLE</span>
                </div>

                <div class="automation-grid">
                    <article class="automation-card" id="network-card">
                        <div class="card-top">
                            <div class="module-icon green"><i data-lucide="network"></i></div>
                            <span class="module-number">MODULE 01</span>
                        </div>
                        <h3>Network Inspector</h3>
                        <p>Inspect network interfaces, IP addresses, routing tables, DNS configuration, and name resolution.</p>
                        <div class="module-tags"><span>IP Address</span><span>DNS</span><span>Routing</span></div>
                        <div class="card-footer">
                            <span class="module-state" id="state-network">READY</span>
                            <button class="run-button" data-automation="network">
                                Run Automation <i data-lucide="arrow-up-right"></i>
                            </button>
                        </div>
                    </article>

                    <article class="automation-card" id="connection-card">
                        <div class="card-top">
                            <div class="module-icon blue"><i data-lucide="activity"></i></div>
                            <span class="module-number">MODULE 02</span>
                        </div>
                        <h3>Connection Diagnoser</h3>
                        <p>Test gateway connectivity, DNS resolution, and external HTTPS connectivity.</p>
                        <div class="module-tags"><span>Gateway</span><span>Ping</span><span>HTTPS</span></div>
                        <div class="card-footer">
                            <span class="module-state" id="state-connection">READY</span>
                            <button class="run-button" data-automation="connection">
                                Run Automation <i data-lucide="arrow-up-right"></i>
                            </button>
                        </div>
                    </article>

                    <article class="automation-card" id="ssh-card">
                        <div class="card-top">
                            <div class="module-icon purple"><i data-lucide="shield-check"></i></div>
                            <span class="module-number">MODULE 03</span>
                        </div>
                        <h3>SSH Security Checker</h3>
                        <p>Audit SSH service status, authentication settings, configuration, and listening ports.</p>
                        <div class="module-tags"><span>SSH</span><span>Authentication</span><span>Audit</span></div>
                        <div class="card-footer">
                            <span class="module-state" id="state-ssh">READY</span>
                            <button class="run-button" data-automation="ssh">
                                Run Automation <i data-lucide="arrow-up-right"></i>
                            </button>
                        </div>
                    </article>

                    <article class="automation-card" id="firewall-card">
                        <div class="card-top">
                            <div class="module-icon amber"><i data-lucide="shield"></i></div>
                            <span class="module-number">MODULE 04</span>
                        </div>
                        <h3>Firewall Controller</h3>
                        <p>Inspect UFW status, firewall rules, and active listening network services.</p>
                        <div class="module-tags"><span>UFW</span><span>Firewall</span><span>Ports</span></div>
                        <div class="card-footer">
                            <span class="module-state" id="state-firewall">READY</span>
                            <button class="run-button" data-automation="firewall">
                                Run Automation <i data-lucide="arrow-up-right"></i>
                            </button>
                        </div>
                    </article>
                </div>
            </section>

            <section class="lower-grid">
                <section class="terminal-panel" id="terminal-panel">
                    <div class="panel-heading">
                        <div>
                            <div class="section-kicker">EXECUTION CONSOLE</div>
                            <h2>Terminal Output</h2>
                        </div>
                        <span class="terminal-indicator"><span class="pulse-dot"></span> LIVE CONSOLE</span>
                    </div>
                    <div class="terminal-window">
                        <div class="terminal-bar">
                            <div class="window-dots"><span></span><span></span><span></span></div>
                            <span>root@debian13: ~/linux-autopilot</span>
                            <button id="clearTerminal" title="Clear terminal"><i data-lucide="trash-2"></i></button>
                        </div>
                        <div class="terminal-body">
                            <div class="terminal-welcome">
                                <span class="terminal-symbol">▸</span> LINUX AUTOPILOT TERMINAL
                                <span class="terminal-version">v1.0</span>
                            </div>
                            <div class="terminal-subtitle">Ansible-powered Linux automation console</div>
                            <pre id="terminalOutput">System ready.
Select an automation module to begin.</pre>
                            <div class="terminal-cursor"><span>root@debian13</span> <b>❯</b> <i></i></div>
                        </div>
                    </div>
                    <div class="terminal-footer">
                        <span id="terminalStatus">SYSTEM READY</span>
                        <span id="executionTime">NO EXECUTION YET</span>
                    </div>
                </section>

                <section class="activity-panel" id="activity">
                    <div class="panel-heading">
                        <div>
                            <div class="section-kicker">RECENT OPERATIONS</div>
                            <h2>Activity History</h2>
                        </div>
                        <span class="history-count" id="historyCount">0</span>
                    </div>
                    <div class="history-list" id="historyList">
                        <div class="empty-history">
                            <i data-lucide="clock-3"></i>
                            <strong>No activity yet</strong>
                            <span>Automation executions will appear here.</span>
                        </div>
                    </div>
                </section>
            </section>

            <footer class="page-footer">
                <span><strong>LINUX AUTOPILOT</strong> v1.0 · Powered by Flask & Ansible</span>
                <span>Linux Network Automation &amp; Security Dashboard</span>
            </footer>
        </section>
    </main>
</div>

<script src="https://unpkg.com/lucide@latest"></script>
<script src="{{ url_for('static', filename='js/app.js') }}"></script>
</body>
</html>
''',

    "static/css/style.css": r'''
:root {
    --bg: #0b1120;
    --sidebar: #0e1728;
    --surface: #121e31;
    --surface-2: #17243a;
    --border: rgba(148,163,184,.13);
    --text: #edf3fb;
    --muted: #91a1b8;
    --green: #22c55e;
    --blue: #38bdf8;
    --purple: #a78bfa;
    --amber: #fbbf24;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: 90px; }
body {
    margin: 0; background: var(--bg); color: var(--text);
    font-family: 'DM Sans', sans-serif; font-size: 14px;
}
button, a { font: inherit; }
a { color: inherit; text-decoration: none; }
.app-shell { min-height: 100vh; }
.sidebar {
    width: 252px; position: fixed; inset: 0 auto 0 0; z-index: 20;
    display: flex; flex-direction: column; padding: 27px 18px 18px;
    background: var(--sidebar); border-right: 1px solid var(--border);
}
.brand { display: flex; align-items: center; gap: 12px; margin: 2px 5px 49px;
    font: 700 15px 'Space Grotesk', sans-serif; letter-spacing: .4px; }
.brand-mark { width: 39px; height: 39px; display: grid; place-items: center;
    color: var(--green); background: rgba(34,197,94,.12); border: 1px solid rgba(34,197,94,.25); border-radius: 11px; }
.brand-mark svg { width: 21px; }
.brand-accent { color: var(--green); }
.brand small { display: block; margin-top: 4px; color: #71829b; font: 600 9px 'DM Sans'; letter-spacing: 1.6px; }
.nav-label { color: #62728a; font-size: 10px; font-weight: 700; letter-spacing: 1.5px; margin: 0 10px 12px; }
.system-label { margin-top: 32px; }
.side-nav { display: grid; gap: 5px; }
.side-nav .nav-link { display: flex; align-items: center; gap: 13px; padding: 11px 12px;
    color: #9aa9bd; border-radius: 8px; font-size: 13px; transition: .2s; }
.side-nav .nav-link svg { width: 17px; height: 17px; }
.side-nav .nav-link:hover, .side-nav .nav-link.active {
    color: #e9fff0; background: rgba(34,197,94,.10); }
.side-nav .nav-link.active { box-shadow: inset 2px 0 var(--green); }
.sidebar-bottom { margin-top: auto; }
.connection-card { display: flex; align-items: center; gap: 10px; padding: 13px 10px;
    background: rgba(34,197,94,.055); border: 1px solid rgba(34,197,94,.13); border-radius: 9px; }
.connection-card strong, .connection-card small { display: block; }
.connection-card strong { font-size: 9px; letter-spacing: 1px; }
.connection-card small { color: var(--muted); font-size: 10px; margin-top: 3px; }
.pulse-dot { display: inline-block; width: 7px; height: 7px; flex: 0 0 7px;
    background: var(--green); border-radius: 50%; box-shadow: 0 0 10px rgba(34,197,94,.55); }
.sidebar-version { color: #60718b; font-size: 9px; letter-spacing: 1px; margin: 17px 5px 0; }
.sidebar-version span { float: right; }
.main-content { margin-left: 252px; min-height: 100vh; }
.topbar { height: 69px; padding: 0 42px; display: flex; align-items: center; justify-content: space-between;
    border-bottom: 1px solid var(--border); background: rgba(11,17,32,.88); }
.breadcrumb { color: #7f90a8; font-size: 12px; }
.breadcrumb span { margin: 0 10px; color: #42516a; }
.breadcrumb strong { color: #dce7f5; }
.topbar-right { display: flex; align-items: center; gap: 24px; }
.system-indicator { display: flex; align-items: center; gap: 8px; color: #a9b8ca; font-size: 11px; }
.top-date { color: #71829b; font-size: 11px; }
.mobile-menu { display: none; }
.page-content { max-width: 1500px; margin: auto; padding: 36px 42px 22px; }
.welcome-section { min-height: 180px; display: flex; align-items: center; justify-content: space-between;
    padding: 28px 38px; position: relative; overflow: hidden; border: 1px solid rgba(56,189,248,.15);
    border-radius: 15px; background: linear-gradient(110deg,#14243a 0%,#12233a 55%,#112b37 100%); }
.eyebrow, .section-kicker { color: #8295ad; font-size: 9px; font-weight: 700; letter-spacing: 1.8px; }
.eyebrow { display: flex; align-items: center; gap: 8px; color: #8ed9ac; }
.eyebrow span { width: 17px; height: 2px; background: var(--green); }
.welcome-section h1 { margin: 15px 0 8px; font: 700 clamp(25px,3vw,35px) 'Space Grotesk',sans-serif; letter-spacing: -1px; }
.welcome-section h1 span { color: var(--green); }
.welcome-section p { color: #9aabc0; font-size: 12px; margin: 0; }
.welcome-art { width: 155px; height: 125px; position: relative; display: grid; place-items: center; color: #70d99a; }
.welcome-art > svg { width: 49px; height: 49px; z-index: 2; stroke-width: 1.2; }
.art-ring { position: absolute; border: 1px solid rgba(56,189,248,.2); border-radius: 50%; }
.ring-one { width: 90px; height: 90px; }
.ring-two { width: 135px; height: 135px; border-color: rgba(34,197,94,.12); }
.art-status { position: absolute; width: 9px; height: 9px; right: 40px; top: 27px; border-radius: 50%; background: var(--green); box-shadow: 0 0 16px var(--green); }
.section-block { margin-top: 37px; }
.section-heading, .panel-heading { display: flex; justify-content: space-between; align-items: center; gap: 15px; margin-bottom: 17px; }
.section-heading h2, .panel-heading h2 { margin: 5px 0 0; font: 600 19px 'Space Grotesk',sans-serif; }
.section-description { color: var(--muted); font-size: 11px; margin: 5px 0 0; }
.live-label, .module-count { color: #8fa2ba; font-size: 9px; letter-spacing: 1px; }
.live-label { display: flex; align-items: center; gap: 8px; }
.live-label .pulse-dot { width: 6px; height: 6px; flex-basis: 6px; }
.overview-grid { display: grid; grid-template-columns: repeat(4,minmax(0,1fr)); gap: 13px; }
.overview-card { min-width: 0; padding: 17px; border: 1px solid var(--border); border-radius: 11px; background: var(--surface); transition: .2s; }
.overview-card:hover, .automation-card:hover { border-color: rgba(34,197,94,.3); transform: translateY(-2px); }
.overview-icon, .module-icon { display: grid; place-items: center; border-radius: 9px; }
.overview-icon { width: 34px; height: 34px; margin-bottom: 15px; }
.overview-icon svg { width: 17px; }
.green { color: var(--green); background: rgba(34,197,94,.12); }
.blue { color: var(--blue); background: rgba(56,189,248,.12); }
.purple { color: var(--purple); background: rgba(167,139,250,.12); }
.amber { color: var(--amber); background: rgba(251,191,36,.12); }
.overview-meta { color: #8495ad; font-size: 9px; font-weight: 700; letter-spacing: 1px; }
.overview-card h3 { font: 600 17px 'Space Grotesk'; margin: 7px 0 3px; }
.overview-card p { color: #8192a9; font-size: 10px; margin: 0; }
.automation-grid { display: grid; grid-template-columns: repeat(2,minmax(0,1fr)); gap: 15px; }
.automation-card { min-width: 0; padding: 21px; border: 1px solid var(--border); border-radius: 12px; background: var(--surface); transition: .2s; }
.card-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 18px; }
.module-icon { width: 42px; height: 42px; }
.module-icon svg { width: 20px; }
.module-number { color: #6e8098; font-size: 9px; font-weight: 700; letter-spacing: 1px; }
.automation-card h3 { font: 600 16px 'Space Grotesk'; margin: 0 0 8px; }
.automation-card > p { color: #92a2b7; font-size: 11px; line-height: 1.7; min-height: 39px; margin: 0; }
.module-tags { display: flex; gap: 6px; flex-wrap: wrap; margin: 15px 0 18px; }
.module-tags span { color: #9aabc0; background: #1b2a40; padding: 5px 8px; border-radius: 5px; font-size: 9px; }
.card-footer { display: flex; justify-content: space-between; align-items: center; gap: 10px; padding-top: 14px; border-top: 1px solid var(--border); }
.module-state { color: #7f91a9; font-size: 9px; font-weight: 700; letter-spacing: 1px; }
.module-state.success { color: var(--green); }
.module-state.failed { color: #fb7185; }
.module-state.running { color: var(--blue); }
.run-button { display: inline-flex; align-items: center; gap: 9px; border: 1px solid rgba(34,197,94,.3);
    color: #9cf0b7; background: rgba(34,197,94,.09); padding: 9px 12px; border-radius: 7px; font-size: 10px; font-weight: 700; cursor: pointer; transition: .2s; }
.run-button:hover { color: #06140b; background: var(--green); }
.run-button:disabled { opacity: .55; cursor: wait; }
.run-button svg { width: 13px; height: 13px; }
.lower-grid { display: grid; grid-template-columns: minmax(0,1.55fr) minmax(260px,.85fr); gap: 15px; margin-top: 35px; }
.terminal-panel, .activity-panel { min-width: 0; }
.panel-heading { margin-bottom: 14px; }
.panel-heading h2 { font-size: 17px; }
.terminal-indicator { color: #8da1b8; font-size: 9px; display: flex; align-items: center; gap: 8px; }
.terminal-window { border: 1px solid #26364d; border-radius: 10px; overflow: hidden; background: #080e19; }
.terminal-bar { height: 39px; padding: 0 13px; display: flex; align-items: center; gap: 13px; background: #131e2e; border-bottom: 1px solid #26364d; color: #8192a9; font-size: 9px; }
.window-dots { display: flex; gap: 5px; }
.window-dots span { width: 7px; height: 7px; border-radius: 50%; background: #f87171; }
.window-dots span:nth-child(2) { background: #fbbf24; }
.window-dots span:nth-child(3) { background: #4ade80; }
.terminal-bar button { margin-left: auto; border: 0; background: none; color: #91a2b8; cursor: pointer; }
.terminal-bar button svg { width: 14px; }
.terminal-body { padding: 17px; min-height: 210px; }
.terminal-welcome { color: #c7f7d6; font: 600 11px 'Space Grotesk'; }
.terminal-symbol { color: var(--green); }
.terminal-version { color: #70849e; margin-left: 7px; font-size: 9px; }
.terminal-subtitle { color: #63758e; font-size: 9px; margin: 6px 0 16px; }
.terminal-body pre { color: #a8bacd; white-space: pre-wrap; overflow-wrap: anywhere; max-height: 280px; overflow: auto; font: 10px/1.8 monospace; margin: 0; }
.terminal-cursor { color: #8295ad; font: 10px monospace; margin-top: 12px; }
.terminal-cursor b { color: var(--green); }
.terminal-cursor i { display: inline-block; width: 6px; height: 12px; background: var(--green); vertical-align: middle; animation: blink 1s steps(2) infinite; }
@keyframes blink { to { opacity: 0; } }
.terminal-footer { display: flex; justify-content: space-between; color: #7488a2; font-size: 8px; letter-spacing: .8px; padding: 10px 2px; }
.activity-panel { padding: 18px; border: 1px solid var(--border); background: var(--surface); border-radius: 11px; }
.history-count { display: grid; place-items: center; min-width: 25px; height: 25px; border-radius: 7px; background: #1c2c42; color: #b8c8da; font-size: 10px; }
.history-list { display: grid; gap: 9px; max-height: 260px; overflow: auto; }
.empty-history { min-height: 170px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 9px; color: #8092aa; text-align: center; }
.empty-history svg { width: 23px; color: #60748e; }
.empty-history strong { font-size: 11px; color: #c0ccda; }
.empty-history span { font-size: 10px; }
.history-item { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 10px; border: 1px solid var(--border); border-radius: 8px; }
.history-item strong, .history-item small { display: block; }
.history-item strong { color: #dce7f5; font-size: 10px; }
.history-item small { color: #8293a9; font-size: 9px; margin-top: 4px; }
.history-result { font-size: 8px; font-weight: 700; letter-spacing: .5px; }
.history-result.success { color: var(--green); }
.history-result.failed { color: #fb7185; }
.page-footer { display: flex; justify-content: space-between; gap: 12px; margin-top: 32px; padding: 17px 0; border-top: 1px solid var(--border); color: #687b94; font-size: 9px; }
.page-footer strong { color: #a9bacd; letter-spacing: .7px; }
@media (max-width: 1100px) {
    .sidebar { width: 220px; }
    .main-content { margin-left: 220px; }
    .page-content { padding: 28px 25px; }
    .topbar { padding: 0 25px; }
    .overview-grid { grid-template-columns: repeat(2,minmax(0,1fr)); }
}
@media (max-width: 760px) {
    .sidebar { transform: translateX(-100%); transition: transform .25s; box-shadow: 10px 0 30px #0008; }
    .sidebar.open { transform: translateX(0); }
    .main-content { margin-left: 0; }
    .topbar { height: 60px; padding: 0 17px; }
    .mobile-menu { display: grid; place-items: center; color: var(--text); background: none; border: 0; }
    .topbar { justify-content: flex-start; gap: 15px; }
    .topbar-right { margin-left: auto; gap: 10px; }
    .top-date { display: none; }
    .page-content { padding: 22px 16px; }
    .welcome-section { padding: 24px 20px; }
    .welcome-art { width: 85px; opacity: .65; }
    .welcome-section p { max-width: 330px; line-height: 1.6; }
    .automation-grid, .lower-grid { grid-template-columns: 1fr; }
    .overview-grid { gap: 9px; }
    .overview-card { padding: 13px; }
    .overview-card h3 { font-size: 15px; }
    .page-footer { flex-direction: column; }
}
@media (max-width: 420px) {
    .welcome-art { display: none; }
    .section-heading { align-items: flex-start; }
    .live-label { display: none; }
    .run-button { padding: 8px; font-size: 9px; }
    .automation-card { padding: 16px; }
}
''',

    "static/js/app.js": r'''const terminalOutput = document.getElementById("terminalOutput");
const terminalStatus = document.getElementById("terminalStatus");
const executionTime = document.getElementById("executionTime");
const historyList = document.getElementById("historyList");
const historyCount = document.getElementById("historyCount");
const connectionText = document.getElementById("connectionText");
const apiStatus = document.getElementById("apiStatus");
const apiDescription = document.getElementById("apiDescription");

let isRunning = false;
let activityHistory = [];

const moduleNames = {
    network: "Network Inspector",
    connection: "Connection Diagnoser",
    ssh: "SSH Security Checker",
    firewall: "Firewall Controller"
};

function setTerminal(text) {
    terminalOutput.textContent = text;
}

function setModuleState(id, state, label) {
    const element = document.getElementById(`state-${id}`);
    if (!element) return;
    element.className = `module-state ${state}`;
    element.textContent = label;
}

function renderHistory() {
    historyCount.textContent = activityHistory.length;

    if (!activityHistory.length) {
        historyList.replaceChildren();

        const empty = document.createElement("div");
        empty.className = "empty-history";

        const icon = document.createElement("i");
        icon.setAttribute("data-lucide", "clock-3");

        const title = document.createElement("strong");
        title.textContent = "No activity yet";

        const description = document.createElement("span");
        description.textContent = "Automation executions will appear here.";

        empty.append(icon, title, description);
        historyList.appendChild(empty);
        if (window.lucide) lucide.createIcons();
        return;
    }

    historyList.replaceChildren();

    activityHistory.forEach(item => {
        const row = document.createElement("div");
        row.className = "history-item";

        const info = document.createElement("div");
        const name = document.createElement("strong");
        const time = document.createElement("small");

        name.textContent = item.name;
        time.textContent = item.time;
        info.append(name, time);

        const result = document.createElement("span");
        result.className = `history-result ${item.success ? "success" : "failed"}`;
        result.textContent = item.success ? "SUCCESS" : "FAILED";

        row.append(info, result);
        historyList.appendChild(row);
    });
}

function addHistory(name, success) {
    activityHistory.unshift({
        name,
        success,
        time: new Date().toLocaleString()
    });

    activityHistory = activityHistory.slice(0, 10);
    renderHistory();
}

async function checkConnection() {
    try {
        const response = await fetch("/api/automations");
        if (!response.ok) throw new Error("API unavailable");

        const data = await response.json();
        const count = Object.keys(data).length;

        connectionText.textContent = "Backend connected";
        apiStatus.textContent = "Connected";
        apiDescription.textContent = `${count} automation modules available`;
    } catch (error) {
        connectionText.textContent = "Backend unavailable";
        apiStatus.textContent = "Offline";
        apiDescription.textContent = "Cannot reach Flask API";
    }
}

async function runAutomation(id, button) {
    if (isRunning) return;

    isRunning = true;
    const start = performance.now();

    document.querySelectorAll("[data-automation]").forEach(item => {
        item.disabled = true;
    });

    button.textContent = "Running...";
    setModuleState(id, "running", "RUNNING");
    terminalStatus.textContent = "EXECUTION IN PROGRESS";
    executionTime.textContent = "PLEASE WAIT";
    setTerminal(`$ ansible-playbook ${id}\n\nExecuting automation. Please wait...`);

    try {
        const response = await fetch(`/api/run/${encodeURIComponent(id)}`, {
            method: "POST",
            headers: { "Content-Type": "application/json" }
        });

        const result = await response.json();

        if (result.output || result.error) {
            setTerminal(
                `$ ansible-playbook ${moduleNames[id]}\n\n` +
                (result.output || "") +
                (result.error ? "\n\nERROR:\n" + result.error : "")
            );
        } else {
            setTerminal(result.message || "No execution output received.");
        }

        if (!response.ok || !result.success) {
            throw new Error(result.message || `Execution failed (HTTP ${response.status})`);
        }

        setModuleState(id, "success", "SUCCESS");
        terminalStatus.textContent = "EXECUTION SUCCESSFUL";
        addHistory(result.name || moduleNames[id], true);

    } catch (error) {
        setTerminal(`AUTOMATION ERROR\n\n${error.message}`);
        setModuleState(id, "failed", "FAILED");
        terminalStatus.textContent = "EXECUTION FAILED";
        addHistory(moduleNames[id] || id, false);

    } finally {
        const seconds = ((performance.now() - start) / 1000).toFixed(2);
        executionTime.textContent = `COMPLETED IN ${seconds}s`;

        document.querySelectorAll("[data-automation]").forEach(item => {
            item.disabled = false;
            const id = item.dataset.automation;
            item.replaceChildren();

            const label = document.createTextNode("Run Automation ");
            const icon = document.createElement("i");
            icon.setAttribute("data-lucide", "arrow-up-right");
            item.append(label, icon);
        });

        isRunning = false;
        if (window.lucide) lucide.createIcons();
    }
}

document.querySelectorAll("[data-automation]").forEach(button => {
    button.addEventListener("click", () => {
        runAutomation(button.dataset.automation, button);
    });
});

document.querySelectorAll(".side-nav .nav-link").forEach(link => {
    link.addEventListener("click", () => {
        document.querySelectorAll(".side-nav .nav-link").forEach(item => {
            item.classList.remove("active");
        });
        link.classList.add("active");
        document.getElementById("sidebar").classList.remove("open");
    });
});

document.getElementById("menuToggle").addEventListener("click", () => {
    document.getElementById("sidebar").classList.toggle("open");
});

document.getElementById("clearTerminal").addEventListener("click", () => {
    setTerminal("Terminal cleared.\nSelect an automation module to begin.");
    terminalStatus.textContent = "SYSTEM READY";
    executionTime.textContent = "NO EXECUTION YET";
});

document.getElementById("currentDate").textContent =
    new Date().toLocaleDateString(undefined, {
        weekday: "short",
        year: "numeric",
        month: "short",
        day: "numeric"
    });

if (window.lucide) lucide.createIcons();
renderHistory();
checkConnection();
''',
}

# Create a fresh backup before changing any frontend file.
for relative in files:
    source = WEB / relative
    if not source.is_file():
        raise FileNotFoundError(f"Required file missing: {source}")

backup.mkdir(parents=True, exist_ok=True)

for relative in files:
    source = WEB / relative
    destination = backup / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)

print(f"[BACKUP] Saved previous frontend files to: {backup}")

# Write the updated frontend.
for relative, content in files.items():
    destination = WEB / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(content, encoding="utf-8")
    print(f"[UPDATED] web/{relative}")

# Basic validation.
html = (WEB / "templates/index.html").read_text(encoding="utf-8")
js = (WEB / "static/js/app.js").read_text(encoding="utf-8")

required_ids = ["network", "connection", "ssh", "firewall"]
for module_id in required_ids:
    if f'data-automation="{module_id}"' not in html:
        raise RuntimeError(f"Missing automation button: {module_id}")

if "/api/run/" not in js or "/api/automations" not in js:
    raise RuntimeError("Expected Flask API integration not found.")

print("\n[SUCCESS] Dashboard frontend updated and basic checks passed.")
print("[PRESERVED] Flask backend and Ansible playbooks were not modified.")
