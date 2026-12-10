<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SolScope — Solana Wallet Intelligence</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');

  :root {
    --bg:#080b10; --surface:#0d1117; --surf2:#131922; --border:#1c2333; --border2:#243045;
    --accent:#9945ff; --green:#14f195; --red:#f05c5c; --yellow:#ffd166; --orange:#f4845f; --blue:#60a5fa;
    --text:#e2e8f0; --muted:#7a8a9e; --dim:#3d4f63;
    --mono:'Space Mono',monospace; --sans:'DM Sans',sans-serif; --r:8px;
  }
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0;}
  body{background:var(--bg);color:var(--text);font-family:var(--sans);min-height:100vh;overflow-x:hidden;}
  body::before{content:'';position:fixed;inset:0;pointer-events:none;z-index:0;
    background:radial-gradient(ellipse 60% 40% at 80% 10%,rgba(153,69,255,.07) 0%,transparent 60%),
               radial-gradient(ellipse 40% 30% at 10% 80%,rgba(20,241,149,.04) 0%,transparent 50%);}
  .wrap{max-width:1400px;margin:0 auto;padding:0 24px;position:relative;z-index:1;}

  /* HEADER */
  header{border-bottom:1px solid var(--border);padding:0;position:sticky;top:0;background:rgba(8,11,16,.95);backdrop-filter:blur(16px);z-index:100;}
  .header-inner{display:flex;align-items:center;justify-content:space-between;gap:12px;height:56px;}
  .logo{font-family:var(--mono);font-size:15px;display:flex;align-items:center;gap:10px;text-decoration:none;}
  .logo-icon{width:30px;height:30px;flex-shrink:0;background:linear-gradient(135deg,var(--accent),var(--green));border-radius:7px;display:flex;align-items:center;justify-content:center;font-size:15px;}
  .logo-text{color:var(--text);} .logo-text em{color:var(--green);font-style:normal;}
  .header-right{display:flex;align-items:center;gap:8px;}
  .status-pill{font-family:var(--mono);font-size:10px;padding:4px 10px;border-radius:20px;border:1px solid var(--border2);color:var(--dim);background:var(--surf2);}
  .status-pill.running{border-color:var(--accent);color:var(--accent);background:rgba(153,69,255,.08);}
  .status-pill.done{border-color:var(--green);color:var(--green);background:rgba(20,241,149,.08);}
  .status-pill.error{border-color:var(--red);color:var(--red);background:rgba(240,92,92,.08);}

  /* BUTTONS */
  .btn{border:none;border-radius:6px;padding:8px 16px;font-family:var(--sans);font-size:13px;font-weight:600;cursor:pointer;transition:all .15s;white-space:nowrap;display:inline-flex;align-items:center;gap:6px;}
  .btn-primary{background:var(--accent);color:#fff;} .btn-primary:hover{background:#8535e6;} .btn-primary:disabled{opacity:.5;cursor:not-allowed;}
  .btn-ghost{background:transparent;border:1px solid var(--border2);color:var(--muted);} .btn-ghost:hover{border-color:var(--accent);color:var(--accent);}
  .btn-teal{background:rgba(20,241,149,.1);border:1px solid rgba(20,241,149,.25);color:var(--green);} .btn-teal:hover{background:rgba(20,241,149,.2);}
  .btn-sm{padding:5px 10px;font-size:11px;}

  main{padding:24px 0 60px;}

  /* STATS */
  .stats-row{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-bottom:20px;}
  @media(max-width:900px){.stats-row{grid-template-columns:repeat(3,1fr);}}
  .stat{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:14px 16px;position:relative;overflow:hidden;}
  .stat::before{content:'';position:absolute;left:0;top:0;bottom:0;width:3px;border-radius:3px 0 0 3px;}
  .stat.c-purple::before{background:var(--accent);} .stat.c-green::before{background:var(--green);}
  .stat.c-blue::before{background:var(--blue);}     .stat.c-yellow::before{background:var(--yellow);}
  .stat.c-orange::before{background:var(--orange);}
  .stat-label{font-size:10px;text-transform:uppercase;letter-spacing:1px;color:var(--muted);font-family:var(--mono);margin-bottom:6px;}
  .stat-val{font-size:20px;font-weight:700;font-family:var(--mono);}
  .cv-purple{color:var(--accent);} .cv-green{color:var(--green);} .cv-blue{color:var(--blue);}
  .cv-yellow{color:var(--yellow);} .cv-orange{color:var(--orange);} .cv-red{color:var(--red);}

  /* TABS */
  .tabs{display:flex;gap:2px;margin-bottom:20px;background:var(--surf2);border:1px solid var(--border);border-radius:var(--r);padding:4px;width:fit-content;}
  .tab{font-family:var(--mono);font-size:11px;padding:7px 18px;border-radius:6px;border:none;background:transparent;color:var(--muted);cursor:pointer;transition:all .15s;white-space:nowrap;display:flex;align-items:center;gap:7px;}
  .tab:hover{color:var(--text);}
  .tab.active{background:var(--surface);color:var(--text);border:1px solid var(--border2);box-shadow:0 1px 4px rgba(0,0,0,.3);}
  .tab-pane{display:none;} .tab-pane.active{display:block;}
  .tab-badge{background:rgba(153,69,255,.15);border:1px solid rgba(153,69,255,.2);color:var(--accent);border-radius:10px;font-size:9px;padding:1px 6px;}
  .tab-badge.orange{background:rgba(244,132,95,.12);border-color:rgba(244,132,95,.25);color:var(--orange);}
  .tab-badge.blue{background:rgba(96,165,250,.12);border-color:rgba(96,165,250,.25);color:var(--blue);}

  /* INPUTS */
  .fi{background:var(--surf2);border:1px solid var(--border);border-radius:5px;color:var(--text);font-size:11px;padding:5px 9px;outline:none;font-family:var(--mono);transition:border-color .2s;}
  .fi::placeholder{color:var(--dim);} .fi:focus{border-color:var(--accent);box-shadow:0 0 0 2px rgba(153,69,255,.1);}
  .fi-xs{width:52px;} .fi-sm{width:70px;} .fi-md{width:90px;} .fi-lg{width:200px;}
  .sel{background:var(--surf2);border:1px solid var(--border);border-radius:5px;color:var(--muted);font-size:11px;padding:5px 9px;outline:none;cursor:pointer;font-family:var(--mono);transition:border-color .2s;}
  .sel:focus{border-color:var(--accent);}

  /* SCRAPE CONFIG */
  .scrape-config{display:flex;align-items:center;gap:10px;flex-wrap:wrap;background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:12px 16px;margin-bottom:12px;}
  .cfg-label{font-size:9px;text-transform:uppercase;letter-spacing:1.2px;color:var(--dim);font-family:var(--mono);font-weight:700;}
  .cfg-sep{width:1px;height:20px;background:var(--border2);margin:0 4px;flex-shrink:0;}
  .cb-label{display:flex;align-items:center;gap:5px;font-size:12px;color:var(--text);cursor:pointer;user-select:none;font-family:var(--mono);}
  .cb-label input[type=checkbox]{accent-color:var(--accent);width:13px;height:13px;cursor:pointer;}

  /* CA PANEL */
  .ca-panel{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:16px 18px;margin-bottom:12px;}
  .ca-panel-title{font-family:var(--mono);font-size:10px;text-transform:uppercase;letter-spacing:1px;color:var(--muted);margin-bottom:12px;}
  .ca-row{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:8px;}
  .ca-input{flex:1;min-width:280px;max-width:500px;background:var(--surf2);border:1px solid var(--border2);border-radius:6px;color:var(--text);font-family:var(--mono);font-size:12px;padding:9px 14px;outline:none;transition:border-color .2s;}
  .ca-input:focus{border-color:var(--accent);box-shadow:0 0 0 2px rgba(153,69,255,.1);} .ca-input::placeholder{color:var(--dim);}
  .ca-hint{font-size:11px;color:var(--dim);font-family:var(--mono);}
  .ca-banner{display:none;background:rgba(20,241,149,.05);border:1px solid rgba(20,241,149,.15);border-radius:6px;padding:10px 14px;margin-top:10px;font-family:var(--mono);font-size:11px;color:var(--green);}
  .ca-banner.err{background:rgba(240,92,92,.05);border-color:rgba(240,92,92,.15);color:var(--red);}

  /* TRENDING NOTICE */
  .trending-notice{display:flex;align-items:flex-start;gap:10px;background:rgba(244,132,95,.06);border:1px solid rgba(244,132,95,.2);border-radius:var(--r);padding:12px 16px;margin-bottom:14px;}
  .tn-icon{font-size:16px;flex-shrink:0;margin-top:1px;}
  .tn-text{font-size:12px;color:var(--muted);line-height:1.6;}
  .tn-text strong{color:var(--orange);}

  /* LOG */
  .log-panel{display:none;background:#060a0f;border:1px solid var(--border);border-radius:var(--r);padding:12px 14px;font-family:var(--mono);font-size:11px;line-height:1.7;max-height:180px;overflow-y:auto;margin-bottom:12px;scrollbar-width:thin;scrollbar-color:var(--border2) transparent;}
  .log-line{color:var(--muted);} .log-line.ok{color:var(--green);} .log-line.err{color:var(--red);} .log-line.inf{color:var(--blue);}
  .progress-bar-wrap{display:none;height:3px;background:var(--border);border-radius:2px;margin-bottom:14px;overflow:hidden;}
  .progress-bar-fill{height:100%;background:linear-gradient(90deg,var(--accent),var(--green));border-radius:2px;transition:width .3s;}

  /* TOOLBAR */
  .toolbar{display:flex;align-items:center;gap:8px;margin-bottom:10px;flex-wrap:wrap;}
  .tb-sep{width:1px;height:22px;background:var(--border2);margin:0 2px;flex-shrink:0;}
  .tb-lbl{font-size:9px;color:var(--dim);font-family:var(--mono);text-transform:uppercase;letter-spacing:1px;white-space:nowrap;}
  .sort-btn{background:var(--surface);border:1px solid var(--border);border-radius:5px;color:var(--muted);font-size:11px;padding:5px 11px;cursor:pointer;display:flex;align-items:center;gap:4px;transition:all .12s;font-family:var(--mono);white-space:nowrap;user-select:none;}
  .sort-btn:hover{border-color:var(--accent);color:var(--text);} .sort-btn.active{border-color:var(--accent);color:var(--accent);background:rgba(153,69,255,.08);}
  .filter-toggle{display:flex;align-items:center;gap:6px;background:var(--surface);border:1px solid var(--border);border-radius:5px;color:var(--muted);font-size:11px;padding:5px 11px;cursor:pointer;font-family:var(--mono);white-space:nowrap;transition:all .12s;}
  .filter-toggle:hover,.filter-toggle.on{border-color:var(--accent);color:var(--accent);background:rgba(153,69,255,.08);}
  .filter-dot{color:var(--accent);font-size:8px;display:none;} .filter-dot.on{display:inline;}
  .count-badge{background:rgba(153,69,255,.1);border:1px solid rgba(153,69,255,.2);border-radius:20px;padding:3px 12px;font-family:var(--mono);font-size:11px;color:var(--accent);margin-left:auto;}

  /* FILTER PANEL */
  .filter-panel{display:none;background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:16px 18px;margin-bottom:12px;animation:fadeIn .15s ease;}
  .filter-panel.open{display:block;}
  @keyframes fadeIn{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:none}}
  .filter-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-bottom:14px;}
  @media(max-width:900px){.filter-grid{grid-template-columns:repeat(2,1fr);}}
  .fg-title{font-size:9px;text-transform:uppercase;letter-spacing:1.2px;color:var(--muted);font-family:var(--mono);font-weight:700;margin-bottom:10px;}
  .fg-row{display:flex;align-items:center;gap:6px;margin-bottom:6px;}
  .fg-lbl{font-size:10px;color:var(--dim);font-family:var(--mono);width:30px;flex-shrink:0;}
  .filter-footer{display:flex;align-items:center;gap:10px;padding-top:10px;border-top:1px solid var(--border);}
  .filter-summary{font-size:11px;color:var(--muted);font-family:var(--mono);flex:1;}

  /* TABLE */
  .table-wrap{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);overflow:hidden;}
  .col-sm  {grid-template-columns:44px 1fr 90px 130px 140px 130px 80px 110px 130px;}
  .col-tr  {grid-template-columns:44px 1fr 110px 220px 130px;}
  .thead{display:grid;background:var(--surf2);border-bottom:1px solid var(--border);}
  .th{font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:1px;color:var(--dim);padding:11px 12px;cursor:pointer;user-select:none;display:flex;align-items:center;gap:3px;transition:color .12s;border-right:1px solid var(--border);white-space:nowrap;}
  .th:last-child{border-right:none;} .th:hover{color:var(--muted);} .th.sorted{color:var(--accent);}
  .th.ns{cursor:default;} .th.ns:hover{color:var(--dim);}
  .t-body{overflow-y:auto;max-height:calc(100vh - 340px);min-height:260px;}
  .wrow{display:grid;border-bottom:1px solid var(--border);transition:background .08s;}
  .wrow:last-child{border-bottom:none;} .wrow:hover{background:rgba(153,69,255,.04);}
  .td{padding:10px 12px;font-size:12px;border-right:1px solid var(--border);display:flex;align-items:center;overflow:hidden;}
  .td:last-child{border-right:none;}
  .td-num{color:var(--dim);font-family:var(--mono);font-size:11px;}
  .w-info{flex-direction:column;align-items:flex-start;gap:3px;}
  .w-addr{font-family:var(--mono);font-size:11px;color:var(--green);cursor:pointer;transition:color .1s;}
  .w-addr:hover{color:#fff;}
  .w-meta{display:flex;align-items:center;gap:5px;}
  .w-lbl{font-size:10px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:160px;}
  .src-badge{font-size:9px;padding:1px 5px;border-radius:3px;font-weight:700;letter-spacing:.5px;text-transform:uppercase;flex-shrink:0;}
  .src-gmgn    {background:rgba(20,241,149,.1); color:var(--green);  border:1px solid rgba(20,241,149,.2);}
  .src-trending{background:rgba(244,132,95,.1); color:var(--orange); border:1px solid rgba(244,132,95,.2);}
  .src-ca      {background:rgba(96,165,250,.1); color:var(--blue);   border:1px solid rgba(96,165,250,.2);}
  .tag{display:inline-block;font-family:var(--mono);font-size:9px;padding:2px 7px;border-radius:3px;font-weight:700;letter-spacing:.3px;white-space:nowrap;}
  .t-whale{background:rgba(255,209,102,.12);border:1px solid rgba(255,209,102,.25);color:var(--yellow);}
  .t-bot  {background:rgba(20,241,149,.12); border:1px solid rgba(20,241,149,.25); color:var(--green);}
  .t-smart{background:rgba(153,69,255,.12); border:1px solid rgba(153,69,255,.25); color:var(--accent);}
  .pnl-p{color:var(--green);font-family:var(--mono);font-size:12px;font-weight:700;}
  .pnl-n{color:var(--red);  font-family:var(--mono);font-size:12px;font-weight:700;}
  .wr-wrap{flex-direction:column;align-items:flex-start;gap:4px;}
  .wr-pct{font-family:var(--mono);font-size:12px;font-weight:700;}
  .wr-bar{width:80px;height:3px;border-radius:2px;background:var(--border2);overflow:hidden;}
  .wr-fill{height:100%;border-radius:2px;}
  .hold-wrap{flex-direction:column;align-items:flex-start;gap:1px;}
  .hold-v{font-family:var(--mono);font-size:13px;} .hold-u{font-size:10px;color:var(--dim);}
  .trd{font-family:var(--mono);font-size:12px;color:var(--muted);}
  .acts{display:flex;align-items:center;gap:6px;flex-wrap:nowrap;}
  .btn-view{display:inline-flex;align-items:center;gap:3px;padding:4px 8px;border-radius:4px;font-size:10px;font-weight:700;background:rgba(20,241,149,.1);color:var(--green);border:1px solid rgba(20,241,149,.25);text-decoration:none;white-space:nowrap;font-family:var(--mono);transition:background .15s;letter-spacing:.3px;}
  .btn-view:hover{background:rgba(20,241,149,.22);}
  .btn-del{display:inline-flex;align-items:center;background:transparent;border:1px solid rgba(240,92,92,.25);color:var(--red);font-size:13px;line-height:1;padding:3px 7px;border-radius:4px;cursor:pointer;transition:all .12s;flex-shrink:0;}
  .btn-del:hover{background:rgba(240,92,92,.12);}

  /* EMPTY */
  .empty{text-align:center;padding:60px 20px;}
  .empty-icon{font-size:28px;margin-bottom:10px;color:var(--dim);}
  .empty-text{font-family:var(--mono);font-size:12px;color:var(--dim);line-height:2;}

  /* TOAST */
  .toast{position:fixed;bottom:24px;left:50%;transform:translateX(-50%) translateY(20px);background:var(--surf2);border:1px solid var(--border2);color:var(--text);font-family:var(--mono);font-size:12px;padding:10px 20px;border-radius:20px;opacity:0;transition:all .25s;pointer-events:none;white-space:nowrap;z-index:999;}
  .toast.show{opacity:1;transform:translateX(-50%) translateY(0);}

  /* PERIOD TOGGLE */
  .period-toggle{display:flex;gap:2px;background:var(--surf2);border:1px solid var(--border);border-radius:6px;padding:2px;}
  .period-btn{font-family:var(--mono);font-size:10px;padding:4px 10px;border-radius:4px;border:none;background:transparent;color:var(--muted);cursor:pointer;transition:all .12s;white-space:nowrap;}
  .period-btn:hover{color:var(--text);}
  .period-btn.active{background:var(--surface);color:var(--accent);border:1px solid var(--border2);}

  @keyframes pulse{0%,100%{opacity:1}50%{opacity:.3}}
  @keyframes spin{to{transform:rotate(360deg)}}
  .spinning{display:inline-block;animation:spin 1s linear infinite;}
.filter-grid label{min-width:0;overflow-wrap:anywhere}.filter-grid label .fi{display:block;width:100%;max-width:100%;box-sizing:border-box;margin-top:5px} #rejectReasons{overflow-wrap:anywhere;word-break:break-all} #hDiagnostic{margin:12px 0} </style>
<style>#workflow432 #hDiagnostic{margin:8px 0 0;border:1px solid #245e50;border-radius:6px;padding:10px;overflow-wrap:anywhere}#workflow432 #hDiagnostic summary{cursor:pointer;color:#20d99a;font-weight:600}#workflow432 #offlineStop45[hidden]{display:none!important}</style><style>#profileStop56[hidden]{display:none!important}</style></head>
<body>

<header>
  <div class="wrap">
    <div class="header-inner">
      <a class="logo" href="#">
        <div class="logo-icon">◎</div>
        <span class="logo-text">Sol<em>Scope</em></span>
      </a>
      <div class="header-right">
        <span class="status-pill" id="statusPill">◎ Idle</span>
        
      </div>
    </div>
  </div>
</header>

<main><section style="margin:12px;padding:12px;border:1px solid #53606a;border-radius:8px"><strong>V64G — Automatic discovery / stricter screening</strong><p id="auto64status" style="white-space:pre-wrap" role="status">Connect to server to see live status.</p><button class="btn btn-teal" id="autoToggle64" onclick="autoToggle64()">Connect / Status</button> <button class="btn btn-ghost" onclick="show67()">Prequalified wallets</button><div id="list67" hidden style="margin:10px 0"><textarea id="addresses67" readonly style="width:100%;height:130px;box-sizing:border-box"></textarea><button class="btn" onclick="copy67()">Copy all</button> <button class="btn" onclick="export67()">Export TXT</button><p id="status67" role="status"></p><div id="links67"></div></div><p id="autoClock64" style="font-size:12px"></p><details><summary>Storage / manual controls</summary><button class="btn btn-teal" onclick="sync64(false)">Save to server</button> <button class="btn" onclick="sync64(true)">Restore from server</button><p id="sync64status">Server snapshot not checked</p><p id="safe64" style="white-space:pre-wrap;font-size:12px">Checking server storage…</p><button class="btn" onclick="document.getElementById('advanced64').open=true;document.getElementById('scrapeBtn').scrollIntoView()">Manual discovery</button></details></section><details id="advanced64" style="margin:12px"><summary>Advanced workflow / reports</summary><section id="workflow432" style="margin:12px;padding:12px;border:1px solid #53606a;border-radius:8px"><strong>Workflow — V64A (manual)</strong><p style="font-size:12px;margin:8px 0">Auto-Discover runs both sources. Dev and Helius remain manual. Check filters before scanning.</p><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px"><div style="min-width:0;grid-column:1/-1"><small>STEP 1</small><button class="btn btn-primary" id="scrapeBtn" onclick="startScrape()">▶ Auto-Discover (GMGN + dEdge)</button><div id="wfStatus1" style="font-size:11px;overflow-wrap:anywhere;margin-top:4px" role="status">Ready</div><div id="gmgnSummary49" style="font-size:11px;white-space:pre-wrap">GMGN: Ready</div><div id="ageReport53" style="font-size:12px;color:#aab8c5;margin:4px 0">Token age: not scanned yet</div><div id="edgeSummary49" style="font-size:11px;white-space:pre-wrap">dEdge: Ready</div><button type="button" class="btn" id="profile55" onclick="profileTrending55()" style="margin-top:8px">Check Trending Profiles — 100 (0 Helius requests)</button><label style="display:block;font-size:12px;margin:8px 0"><input type="checkbox" id="profileAuto56"> Auto batches (up to 5 per run)</label><button type="button" class="btn" id="profileStop56" hidden onclick="profileCancel56=true;stopT18=true">Stop profile scan</button><button type="button" class="btn" id="audit58" onclick="auditGMGN58()">Probe GMGN — 2 wallets (0 Helius requests)</button><p id="auditStatus58" style="font-size:12px"></p><div id="auditLinks58"></div><button type="button" class="btn" onclick="exportAudit58()">Export GMGN Audit (TXT)</button><button type="button" class="btn" onclick="copyAudit60()">Copy GMGN Audit</button><div id="auditCopy60" role="status"></div><textarea id="auditText60" hidden readonly style="width:100%;height:220px;box-sizing:border-box"></textarea><div id="storage63" role="alert" style="color:#ffd166;white-space:pre-wrap"></div><button type="button" class="btn" onclick="backup63()">Export Backup (JSON)</button><button type="button" class="btn" onclick="eligible63()">Export Eligible Wallets (TXT)</button><button type="button" class="btn" onclick="copyEligible63()">Copy Eligible Wallets</button><textarea id="eligibleText63" readonly hidden style="width:100%;height:160px"></textarea><div id="export63" role="status"></div><div id="profileLive57" role="status" style="font-size:12px"></div><div id="profileProgress56" role="status" style="font-size:12px"></div><div id="profileStatus55" role="status" style="font-size:11px"></div><div id="pass50a" style="font-size:11px;margin-top:6px;overflow-wrap:anywhere" role="status">Not run yet</div></div><div style="min-width:0"><small>STEP 2</small><button class="btn" id="devScan34" onclick="scanDev34()" style="color:#20d99a">Scan Dev Wallets (0 Helius requests)</button><div id="wfStatus3" style="font-size:11px;overflow-wrap:anywhere;margin-top:4px" role="status">Ready</div><div id="pass50b" style="font-size:11px;margin-top:6px;overflow-wrap:anywhere" role="status">Not run yet</div></div><div style="min-width:0"><small>STEP 3</small><button class="btn btn-teal" id="hAnalyze" onclick="analyzeFiltered()">Analyze Filtered Wallets</button><div id="wfStatus4" style="font-size:11px;overflow-wrap:anywhere;margin-top:4px" role="status">Ready</div><div id="pass50c" style="font-size:11px;margin-top:6px;overflow-wrap:anywhere" role="status">Not run yet</div></div></div><button type="button" class="btn" id="closestBtn435" style="margin-top:10px;width:100%;justify-content:center" onclick="toggleResult435('closestPanel431','completePanel434')">Closest Wallets (0)</button><button type="button" class="btn" id="completeBtn434" style="margin-top:8px" onclick="toggleResult435('completePanel434','closestPanel431')">Complete Wallets (0)</button><button type="button" class="btn" style="margin-top:8px" onclick="applyFilters()">Refresh Results (0 Helius requests)</button><div id="resultsStamp52" role="status" style="font-size:11px;margin-top:6px">Results not calculated yet</div><button type="button" class="btn" id="offlineBtn45" style="margin-top:8px" onclick="offline31()">Reanalyze Stored Samples (0 Helius requests)</button><div id="offlineStatus45" role="status" style="font-size:11px;margin-top:4px"></div><button type="button" class="btn" id="offlineStop45" hidden onclick="stopHelius=true">Stop offline analysis</button><details id="hDiagnostic"><summary>Helius rejection reasons / wallet diagnostics</summary><div style="display:flex;flex-wrap:wrap;gap:8px;margin:10px 0"><button type="button" class="btn btn-ghost" onclick="copyDiagnostics27('all')">Copy All Diagnostics</button><button type="button" class="btn btn-ghost" onclick="copyDiagnostics27('incomplete')">Copy Incomplete</button><button type="button" class="btn btn-ghost" onclick="copyDiagnostics27('errors')">Copy Errors</button><button type="button" class="btn btn-teal" onclick="exportDiagnostics27()">Export Diagnostics</button></div><p id="hCopyStatus" role="status" aria-live="polite" style="font-size:12px"></p><textarea id="hCopyFallback" readonly hidden style="width:100%;height:160px" aria-label="Diagnostic report for manual copy"></textarea><pre id="hReasons" style="white-space:pre-wrap;overflow-wrap:anywhere;max-height:450px;overflow:auto"></pre></details></section></details><style>#workflow432 .btn{background:rgba(20,241,149,.1);border:1px solid rgba(20,241,149,.35);color:var(--green);width:100%;min-height:44px;white-space:normal;justify-content:center;line-height:1.3;padding:8px;overflow-wrap:anywhere}#workflow432 .btn:hover{background:rgba(20,241,149,.2)}#workflow432 .btn:disabled{opacity:.5;cursor:not-allowed}#closestPanel431,#completePanel434{scroll-margin-top:90px}#closestPanel431:not([open]),#completePanel434:not([open]){display:none}#closestPanel431>summary,#completePanel434>summary{cursor:default}#workflow432 #completeBtn434.has-complete{background:#20d99a;color:#06251a;font-weight:700}</style><div id="discoverTimer43" hidden role="status" style="margin:12px;padding:10px 12px;border:1px solid #53606a;border-radius:8px;font-variant-numeric:tabular-nums">Auto-Discover timer: 00:00:00 — Idle</div><details style="padding:12px;margin:12px;border:1px solid #53606a;border-radius:8px"><summary>dEdge diagnostics (0 Helius requests)</summary><div style="margin:10px 0"></div><p style="font-size:12px">Separate source screen: WR ≥70%, median hold ≥60s, positive 7d realized SOL. GMGN dollar and multi-period filters do not apply to dEdge-only candidates. Final Dev and Helius filters still apply.</p><div style="display:flex;flex-wrap:wrap;gap:8px;margin:10px 0"><label>Min WR % <input class="fi fi-sm" type="number" id="deWr38" min="70" max="100" value="70" onchange="applyFilters()"></label><label>Min hold (s) <input class="fi fi-sm" type="number" id="deHold38" min="60" value="60" onchange="applyFilters()"></label></div><p style="font-size:12px">These settings can tighten, but not lower, the agreed minimums. Run Auto-Discover again to refresh the report.</p><label><input type="checkbox" id="dedgeEnable36" checked onchange="applyFilters()"> Include dEdge-only candidates in Dev / Helius queue (enable to analyze them)</label><details id="dedgeDetails37"><summary>Rejection details</summary><pre id="dedgeReport37" style="white-space:pre-wrap;overflow-wrap:anywhere;font-size:12px"></pre></details><p id="dedgeStatus36" style="white-space:pre-wrap">Not imported yet.</p></details>
<div class="wrap">

  <!-- Stats (smart money only — trending & CA never affect this) -->
  <div class="stats-row">
    <div class="stat c-purple"><div class="stat-label">Wallets Tracked</div><div class="stat-val cv-purple" id="s-count">0</div></div>
    <div class="stat c-green"> <div class="stat-label">Avg Win Rate</div>  <div class="stat-val cv-green"  id="s-wr">—</div></div>
    <div class="stat c-green"> <div class="stat-label">Total PnL</div>     <div class="stat-val"            id="s-pnl">—</div></div>
    <div class="stat c-blue">  <div class="stat-label">Avg Hold Time</div> <div class="stat-val cv-blue"    id="s-hold">—</div></div>
    <div class="stat c-yellow"><div class="stat-label">Profitable</div>    <div class="stat-val cv-yellow"  id="s-prof">—</div></div>
    <div class="stat c-orange"><div class="stat-label">Shown / Total</div> <div class="stat-val cv-orange"  id="s-shown">—</div></div>
  </div>

  <!-- Tabs -->
  <div class="tabs">
    <button class="tab active" onclick="switchTab('smart')"    id="tab-smart">🧠 Smart Money <span class="tab-badge" id="tb-smart">0</span></button>
    <button class="tab"        onclick="switchTab('trending')" id="tab-trending">🔥 Trending <span class="tab-badge orange" id="tb-trending">0</span></button>
    <button class="tab"        onclick="switchTab('ca')"       id="tab-ca">🔍 CA Lookup <span class="tab-badge blue" id="tb-ca">0</span></button>
  </div>

  <!-- Shared log + progress -->
  <div class="log-panel" id="logPanel"></div>
  <div class="progress-bar-wrap" id="progressWrap"><div class="progress-bar-fill" id="progressFill" style="width:0%"></div></div>

  <!-- ══ SMART MONEY ══ -->
  <div class="tab-pane active" id="pane-smart">
    <div class="scrape-config">
      <span class="cfg-label">Period</span>
      <div class="period-toggle">
        <button class="period-btn" id="smP-1d"  onclick="setSmartPeriod('1d')">1D</button>
        <button class="period-btn active" id="smP-7d"  onclick="setSmartPeriod('7d')">7D</button>
        <button class="period-btn" id="smP-30d" onclick="setSmartPeriod('30d')">30D</button>
      </div>
      <div class="cfg-sep"></div>
      <span class="cfg-label">Sources</span>
      <label class="cb-label"><input type="checkbox" id="cfgGmgn" checked> GMGN Leaderboards</label>
      <label class="cb-label"><input type="checkbox" id="cfgTrending" checked> Trending Buyers</label>
      <div class="cfg-sep"></div>
      <span class="cfg-label">Min Threshold</span>
      <span style="font-size:11px;color:var(--muted)">WR</span>
      <input class="fi fi-xs" id="cfgMinWr" value="0" />
      <span style="font-size:11px;color:var(--dim)">%</span>
      <span style="font-size:11px;color:var(--muted)">PnL $</span>
      <input class="fi fi-sm" id="cfgMinPnl" value="0" />
      <span style="font-size:11px;color:var(--muted)">Trades</span>
      <input class="fi fi-xs" id="cfgMinTrades" value="5" />
    </div>

    <div class="toolbar">
      <span class="tb-lbl">Sort</span>
      <button class="sort-btn active" id="sb-pnl"      onclick="setSort('pnl')">PnL <span id="a-pnl">↓</span></button>
      <button class="sort-btn"        id="sb-winrate"  onclick="setSort('winrate')">Win Rate <span id="a-wr">↓</span></button>
      <button class="sort-btn"        id="sb-holdtime" onclick="setSort('holdtime')">Hold Time <span id="a-ht">↓</span></button>
      <button class="sort-btn"        id="sb-trades"   onclick="setSort('trades')">Trades <span id="a-tr">↓</span></button>
      <div class="tb-sep"></div>
      <input class="fi fi-lg" id="fSearch" placeholder="search address or label…" oninput="applyFilters()" />
      <select class="sel" id="fTag" onchange="applyFilters()">
        <option value="">All Tags</option>
        <option value="whale">🐋 Whale</option>
        <option value="smart">🧠 Smart</option>
        <option value="bot">🤖 Bot</option>
      </select>
      <div class="tb-sep"></div>
      <button class="filter-toggle" id="filterBtn" onclick="toggleFilters()">⚙ Filters <span class="filter-dot" id="filterDot">●</span></button>
      <span class="count-badge" id="cBadge">0 wallets</span>
      <button class="btn btn-ghost btn-sm" onclick="clearAll()">Clear All</button>
    </div>

    <div class="filter-panel" id="filterPanel">
      <div class="filter-grid">
        <div>
          <div class="fg-title">💰 PnL (USD)</div>
          <div class="fg-row"><span class="fg-lbl">Min $</span><input class="fi fi-sm" id="fPnlMin" placeholder="e.g. 500" oninput="applyFilters()" /></div>
          <div class="fg-row"><span class="fg-lbl">Max $</span><input class="fi fi-sm" id="fPnlMax" placeholder="no limit" oninput="applyFilters()" /></div>
        </div>
        <div>
          <div class="fg-title">🎯 Win Rate</div>
          <div class="fg-row"><span class="fg-lbl">Min %</span><input class="fi fi-sm" id="fWrMin" placeholder="e.g. 50" oninput="applyFilters()" /></div>
          <div class="fg-row"><span class="fg-lbl">Max %</span><input class="fi fi-sm" id="fWrMax" placeholder="no limit" oninput="applyFilters()" /></div>
        </div>
        <div>
          <div class="fg-title">⏱ Hold Time (mins)</div>
          <div class="fg-row"><span class="fg-lbl">Min</span><input class="fi fi-sm" id="fHoldMin" placeholder="e.g. 30" oninput="applyFilters()" /></div>
          <div class="fg-row"><span class="fg-lbl">Max</span><input class="fi fi-sm" id="fHoldMax" placeholder="no limit" oninput="applyFilters()" /></div>
        </div>
        <div>
          <div class="fg-title">🔁 Trades</div>
          <div class="fg-row"><span class="fg-lbl">Min</span><input class="fi fi-sm" id="fTradesMin" placeholder="e.g. 10" oninput="applyFilters()" /></div>
          <div class="fg-row"><span class="fg-lbl">Max</span><input class="fi fi-sm" id="fTradesMax" placeholder="no limit" oninput="applyFilters()" /></div>
        </div>
      </div>
      <div style="margin:12px 0"><strong>V2 — Multi-period filters (AND)</strong><p style="font-size:12px">Blank = no limit. Missing data fails an active filter. Rescan to refresh old records.</p><details open><summary>1D</summary><div class="filter-grid"><div><div>PnL $</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="pnl" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="pnl" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Win rate %</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="winrate" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="winrate" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Hold minutes</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="holdMins" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="holdMins" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Transactions</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="trades" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="trades" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Buys</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="buys" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="buys" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Sells</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="sells" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="1d" data-key="sells" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div></div></details><details open><summary>7D</summary><div class="filter-grid"><div><div>PnL $</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="pnl" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="pnl" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Win rate %</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="winrate" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="winrate" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Hold minutes</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="holdMins" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="holdMins" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Transactions</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="trades" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="trades" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Buys</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="buys" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="buys" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Sells</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="sells" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="7d" data-key="sells" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div></div></details><details open><summary>30D</summary><div class="filter-grid"><div><div>PnL $</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="pnl" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="pnl" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Win rate %</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="winrate" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="winrate" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Hold minutes</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="holdMins" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="holdMins" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Transactions</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="trades" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="trades" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Buys</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="buys" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="buys" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div><div><div>Sells</div><div class="fg-row"><span class="fg-lbl">Min</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="sells" data-bound="Min" placeholder="no limit" oninput="applyFilters()"></div><div class="fg-row"><span class="fg-lbl">Max</span><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-sm v2filter" data-period="30d" data-key="sells" data-bound="Max" placeholder="no limit" oninput="applyFilters()"></div></div></div></details></div><div style="margin:12px 0"><strong>V12 — Wallet quality (GMGN)</strong><p>Missing metrics fail active limits. Disabled fields await verified API data. Tags are signals, not proof.</p><div class="filter-grid"><label>Max 7D trades<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md qfilter" data-key="trades" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label>Min 7D buys<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md qfilter" data-key="buys" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label>Min 7D realized PnL ($)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md qfilter" data-key="pnl" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label>Min 7D win rate (%)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md qfilter" data-key="winrate" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label>Max 7D traded tokens<br><input type="text" inputmode="decimal" dir="ltr" lang="en" disabled title="Source field not verified" class="fi fi-md qfilter" data-key="tokenCount" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label>Max 7D Didn’t Buy (%)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" disabled title="Source field not verified" class="fi fi-md qfilter" data-key="didntBuy" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label>Max Dev Token count<br><input type="text" inputmode="decimal" dir="ltr" lang="en" disabled title="Source field not verified" class="fi fi-md qfilter" data-key="devCount" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label>Min 7D total PnL ($)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" disabled title="Source field not verified" class="fi fi-md qfilter" data-key="totalPnl" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label><input type="checkbox" class="qcheck" value="bot" onchange="applyFilters()"> Exclude bot signals</label><label><input type="checkbox" class="qcheck" value="sniper" onchange="applyFilters()"> Exclude sniper tags</label><label><input type="checkbox" class="qcheck" value="creator" onchange="applyFilters()"> Exclude creator tags</label></div><button class="btn btn-ghost" onclick="showRejected()">GMGN rejection reasons</button><button type="button" class="btn btn-teal" onclick="copyGMGN55()">Copy GMGN Report</button> <button type="button" class="btn btn-teal" onclick="exportGMGN55()">Export GMGN Report</button><p id="gmgnCopy55" role="status"></p><textarea id="gmgnFallback55" readonly hidden style="width:100%;height:160px"></textarea><pre id="rejectReasons" style="white-space:pre-wrap;max-height:250px;overflow:auto"></pre></div><div style="margin:12px 0"><strong>Helius Filters — latest sample (up to 5000 transactions)</strong><p style="font-size:12px;color:var(--muted)">Blank = no limit. With active Helius filters, partial samples are excluded unless explicitly enabled. Unknown sales are not verified.</p><div class="filter-grid"><label style="font-size:11px">Min Win Rate (%)<br><input type="text" inputmode="decimal" class="fi fi-md hfilter" data-key="profit_win_rate" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Min Realized PnL (SOL)<br><input type="text" inputmode="decimal" class="fi fi-md hfilter" data-key="profit_pnl_sol" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Min ROI (%)<br><input type="text" inputmode="decimal" class="fi fi-md hfilter" data-key="profit_roi_pct" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Min Profitable Tokens<br><input type="text" inputmode="decimal" class="fi fi-md hfilter" data-key="profit_winning_tokens" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Max Loss Tokens (%)<br><input type="text" inputmode="decimal" class="fi fi-md hfilter" data-key="profit_loss_pct" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Max Loss >50% (%)<br><input type="text" inputmode="decimal" class="fi fi-md hfilter" data-key="profit_deep_loss_pct" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Min Profit Coverage (%)<br><input type="text" inputmode="decimal" class="fi fi-md hfilter" data-key="profit_coverage_pct" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Min Evaluated Tokens<br><input type="text" inputmode="decimal" class="fi fi-md hfilter" data-key="profit_tokens" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Min Avg Hold (s)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="avg_hold_seconds" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Max Avg Hold (s)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="avg_hold_seconds" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Min Median Hold (s)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="median_hold_seconds" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Max Fast Sell ≤10s (%)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="fast_sell_pct_10s" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Max Fast Sell ≤30s (%)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="fast_sell_pct_30s" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Max Fast Sell ≤60s (%)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="fast_sell_pct_60s" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Min Matched Sells<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="matched_sells" data-bound="min" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Max receipt-linked sales (%)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="receipt_sale_pct" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Max transfer legs (%)<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="transfer_leg_pct" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Max mint signals<br><input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="mint_signals" data-bound="max" oninput="applyFilters()" placeholder="no limit"></label><label style="font-size:11px">Min Swap Coverage (%) <input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="swap_coverage_pct" data-bound="min" oninput="applyFilters()"></label><label style="font-size:11px">Min Match Coverage (%) <input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="match_coverage_pct" data-bound="min" oninput="applyFilters()"></label> <label style="font-size:11px">Min Hold Time (s) <input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="min_hold_seconds" data-bound="min" oninput="applyFilters()"></label> <label style="font-size:11px">Min Matched Tokens <input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="matched_tokens" data-bound="min" oninput="applyFilters()"></label> <label style="font-size:11px">Max Early First Sells &lt;60s (%) <input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="early_first_sell_pct" data-bound="max" oninput="applyFilters()"></label> <label style="font-size:11px">Min First Sell Time (s) <input type="text" inputmode="decimal" dir="ltr" lang="en" class="fi fi-md hfilter" data-key="min_first_sell_seconds" data-bound="min" oninput="applyFilters()"></label></div><p><label><input type="checkbox" id="hPartial" onchange="applyFilters()"> Include partial samples (unverified)</label></p><label>Max Candidates per run <input id="hMaxCandidates" type="number" min="1" max="200" value="30" onchange="applyFilters()" style="width:65px"></label><p><label><input type="checkbox" id="hAutoNext"> Auto next after early rejection (within run budget)</label> <label>Max attempts <input id="hAttempts" type="number" min="1" max="200" value="10" style="width:65px"></label></p><p id="hShortlist" style="font-size:12px"></p>  <button class="btn btn-ghost btn-sm" onclick="stopHelius=true; clearRun22(); document.getElementById('hStatus').textContent='Stopping…'">Stop</button> <span id="hStatus" style="font-size:11px"></span><div id="hUsage" style="font-size:12px;margin-top:8px"></div><div id="hProgress" style="font-size:12px;margin-top:8px"></div><p style="font-size:11px">V42: ranked batches; no internal hourly/daily analysis cap. Quality score is a GMGN heuristic, not verified performance. Adaptive history: 100–5000 transactions; checks each page; stops on the original fast-sale rule, a corroborated local full-match violation under the active strict hold filter (or the prior complete-decoding rule), or no detected buys after 10 pages. Bounded samples are not lifetime history. First observed buy-to-first sell per mint; early means under 60s. Partial samples remain unverified. V28 engine results reused for 7 days; older analyses require refresh; raw samples retained server-side for 7 days; up to 3 retries per wallet; rate-limited wallets deferred for manual retry. History checkpoints resume on the server.</p></div><div class="filter-footer">
        <button class="btn btn-ghost btn-sm" onclick="resetFilters()">Reset All</button> <button class="btn btn-ghost btn-sm" onclick="restoreDefaults()">Restore Defaults</button>
        <span class="filter-summary" id="filterSummary"></span>
      </div>
    </div>

    <details id="closestPanel431" style="margin:12px;padding:12px;border:1px solid #53606a;border-radius:8px"><summary style="cursor:pointer;font-weight:700;padding:8px 0">Closest Wallets — manual review (Top 10)</summary><p style="font-size:12px">Non-Dev candidates only. Score = weighted fit to active Helius limits; missing values earn zero. Not a probability of profit. Early-stopped samples are incomplete.</p><div id="closest43" style="overflow-wrap:anywhere"></div></details><details id="completePanel434" style="margin:12px;padding:12px;border:1px solid #53606a;border-radius:8px"><summary style="cursor:pointer;font-weight:700;padding:8px 0">Complete Wallets — all active filters passed</summary><p style="font-size:12px">Verified Non-Dev, complete analysis sample, all active limits passed. Sample-based, not a guarantee of future performance.</p><div id="completeList434" role="status" style="overflow-wrap:anywhere"></div></details>

    <div class="table-wrap">
      <div class="thead col-sm">
        <div class="th ns">#</div>
        <div class="th ns">Wallet</div>
        <div class="th ns">Tag</div>
        <div class="th sorted" id="th-pnl"      onclick="setSort('pnl')">PnL <span id="smPeriodLabel" style="color:var(--dim);font-size:8px"></span> <span id="ta-pnl">↓</span></div>
        <div class="th"         id="th-winrate"  onclick="setSort('winrate')">Win Rate <span id="ta-wr">↓</span></div>
        <div class="th"         id="th-holdtime" onclick="setSort('holdtime')">Avg Hold <span id="ta-ht">↓</span></div>
        <div class="th"         id="th-trades"   onclick="setSort('trades')">Trades <span id="ta-tr">↓</span></div>
        <div class="th ns">Last Active</div>
        <div class="th ns">Actions</div>
      </div>
      <div class="t-body" id="tableBody"></div>
      <div class="empty" id="emptyMsg">
        <div class="empty-icon">◎</div>
        <div class="empty-text">No wallets yet.<br>Hit <b style="color:var(--green)">▶ Auto-Discover (GMGN + dEdge)</b> to start.</div>
      </div>
    </div>
  </div>

  <!-- ══ TRENDING ══ -->
  <div class="tab-pane" id="pane-trending">
    <div class="trending-notice">
      <div class="tn-icon">⚠️</div>
      <div class="tn-text">
        <strong>Trending research.</strong> Fetch GMGN profiles before selecting Helius candidates. Unknown metrics remain unknown.
      </div>
    </div>
<div style="margin:12px 0"><strong>V36 — Trending research</strong><p>GMGN first; blank = no limit. Missing values fail active filters. Results cached 24h.</p><div class="filter-grid"><label>Min 7D realized PnL ($)<br><input class="fi fi-md tfilter" id="t18p7" inputmode="decimal" oninput="previewT18()"></label><label>Min 30D realized PnL ($)<br><input class="fi fi-md tfilter" id="t18p30" inputmode="decimal" oninput="previewT18()"></label><label>Min 7D return (%)<br><input class="fi fi-md tfilter" id="t18r7" inputmode="decimal" oninput="previewT18()"></label><label>Min 30D return (%)<br><input class="fi fi-md tfilter" id="t18r30" inputmode="decimal" oninput="previewT18()"></label><label>Min 7D buys<br><input class="fi fi-md tfilter" id="t18bmin" inputmode="decimal" oninput="previewT18()"></label><label>Max 7D buys<br><input class="fi fi-md tfilter" id="t18bmax" inputmode="decimal" oninput="previewT18()"></label><label>Max 7D trades<br><input class="fi fi-md tfilter" id="t18tmax" inputmode="decimal" oninput="previewT18()"></label><label>Max 7D sells / buys<br><input class="fi fi-md tfilter" id="t18ratio" inputmode="decimal" oninput="previewT18()"></label><label>Max last active age (hours)<br><input class="fi fi-md tfilter" id="t18age" inputmode="decimal" oninput="previewT18()"></label><label><input type="checkbox" id="t18sniper" onchange="previewT18()"> Exclude sniper tags</label><label><input type="checkbox" id="t18bot" onchange="previewT18()"> Exclude bot tags</label><label><input type="checkbox" id="t18creator" onchange="previewT18()"> Exclude creator tags</label></div><button class="btn btn-teal" id="t18scan" onclick="scanT18()">Fetch Trending Stats</button> <button class="btn btn-ghost" onclick="stopT18=true">Stop</button> <button class="btn btn-teal" onclick="promoteT18()">Send Selected to Helius</button><label style="display:block;margin:10px 0"><input type="checkbox" id="t24auto" checked> Legacy option (manual profile step above; no automatic Helius)</label><label>GMGN profiles per run <input id="t24limit" type="number" min="1" max="200" value="30" style="width:75px"></label> <button class="btn btn-teal" onclick="runT24()">Continue Trending Pipeline</button><p id="t18status"></p><p id="t18preview"></p></div>    <div class="toolbar">
      <input class="fi fi-lg" id="tSearch" placeholder="search address…" oninput="renderTrending()" />
      <span class="count-badge" id="tBadge">0 wallets</span>
      <button class="btn btn-ghost btn-sm" onclick="clearTrending()">Clear</button>
    </div>
    <div class="table-wrap">
      <div class="thead col-tr">
        <div class="th ns">#</div>
        <div class="th ns">Wallet</div>
        <div class="th ns">From Token</div>
        <div class="th ns">GMGN Tags</div>
        <div class="th ns">Actions</div>
      </div>
      <div class="t-body" id="trendingBody"></div>
      <div class="empty" id="trendingEmpty">
        <div class="empty-icon">🔥</div>
        <div class="empty-text">No trending wallets yet.<br>Hit <b style="color:var(--green)">▶ Auto-Discover (GMGN + dEdge)</b> to fetch.</div>
      </div>
    </div>
  </div>

  <!-- ══ CA LOOKUP ══ -->
  <div class="tab-pane" id="pane-ca">
    <div class="ca-panel">
      <div class="ca-panel-title">🔍 Fetch wallets that traded a specific token</div>
      <div class="ca-row">
        <input class="ca-input" id="caInput" placeholder="Paste token contract address (CA)…" />
        <div class="period-toggle">
          <button class="period-btn" id="caP-1d"  onclick="setCAPeriod('1d')">1D</button>
          <button class="period-btn" id="caP-7d"  onclick="setCAPeriod('7d')">7D</button>
          <button class="period-btn active" id="caP-30d" onclick="setCAPeriod('30d')">30D</button>
        </div>
        <button class="btn btn-teal" id="caBtn" onclick="caLookup()">Fetch Traders</button>
        <button class="btn btn-ghost btn-sm" onclick="clearCA()">Clear</button>
      </div>
      <div class="ca-hint">Pulls top 100 buyers sorted by profit. Period controls which stats window is shown.</div>
      <div class="ca-banner" id="caBanner"></div>
    </div>
    <div class="toolbar">
      <input class="fi fi-lg" id="caSearch" placeholder="search address…" oninput="renderCA()" />
      <select class="sel" id="caTagF" onchange="renderCA()">
        <option value="">All Tags</option>
        <option value="whale">🐋 Whale</option>
        <option value="smart">🧠 Smart</option>
        <option value="bot">🤖 Bot</option>
      </select>
      <select class="sel" id="caStatsF" onchange="renderCA()">
        <option value="">All</option>
        <option value="yes">Has Stats</option>
        <option value="no">No Stats</option>
      </select>
      <span class="count-badge" id="caBadge">0 wallets</span>
    </div>
    <div class="table-wrap">
      <div class="thead col-sm">
        <div class="th ns">#</div>
        <div class="th ns">Wallet</div>
        <div class="th ns">Tag</div>
        <div class="th ns">Realized PnL</div>
        <div class="th ns">Win Rate</div>
        <div class="th ns">Avg Hold</div>
        <div class="th ns">Trades</div>
        <div class="th ns">Stats</div>
        <div class="th ns">Actions</div>
      </div>
      <div class="t-body" id="caBody"></div>
      <div class="empty" id="caEmpty">
        <div class="empty-icon">🔍</div>
        <div class="empty-text">Paste a CA above and hit <b style="color:var(--blue)">Fetch Traders</b>.</div>
      </div>
    </div>
  </div>

</div>
</main>
<div class="toast" id="toastEl"></div>

<script>
// ═══════════════════════════════════════════════════════════════
// SolScope  —  three separate data stores, never mixed
//   wallets[]   → Smart Money  (full stats, persisted)
//   trending[]  → Trending     (addresses only, persisted)
//   caWallets[] → CA Lookup    (per-session)
// ═══════════════════════════════════════════════════════════════

let wallets   = [];
let trending  = [];
let caWallets = [];
let filtered  = [];
let sortField = 'pnl';
let sortAsc   = false;
let scraping  = false;
let smartPeriod = '7d';   // period used for smart money leaderboards
let caPeriod    = '30d';  // period used for CA lookup stats

// ── Persist ───────────────────────────────────────────────────
const storageErrors63=new Map();
function storageNotice63(key,error){if(error)storageErrors63.set(key,String(error));else storageErrors63.delete(key);const el=document.getElementById('storage63');if(el)el.textContent=storageErrors63.size?'Storage warning — export backup before continuing: '+[...storageErrors63].map(([k,v])=>k+': '+v).join(' | '):'Storage OK | Main: '+wallets.length+' | Trending: '+trending.length;}
function persist63(key,value){try{localStorage.setItem(key,JSON.stringify(value));storageNotice63(key,null);return true;}catch(e){storageNotice63(key,e.message);return false;}}
function save(){return persist63('ss12',wallets);}
function saveTrending(){return persist63('ss12t',trending);}
function load(){for(const key of ['ss12','ss12t']){try{const raw=localStorage.getItem(key);if(raw){const rows=JSON.parse(raw);if(!Array.isArray(rows))throw Error('Invalid stored array');if(key==='ss12')wallets=rows;else trending=rows;}storageNotice63(key,null);}catch(e){storageNotice63(key,e.message);}}}
function download63(name,body,type){const url=URL.createObjectURL(new Blob([body],{type}));const a=document.createElement('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);document.getElementById('export63').textContent='Download requested: '+name;}
function backup63(){download63('SolScope-V63-backup.json',JSON.stringify({version:63,at:new Date().toISOString(),wallets,trending,filters:Object.fromEntries(controls22().map(e=>[key22(e),e.type==='checkbox'?e.checked:e.value]))},null,2),'application/json');}
function eligibleText63(){return [...new Set(gmgnCandidates.map(w=>w.address))].join('\n');}
function eligible63(){download63('SolScope-V63-eligible.txt',eligibleText63(),'text/plain');}
async function copyEligible63(){const box=document.getElementById('eligibleText63');box.hidden=false;box.value=eligibleText63();try{await navigator.clipboard.writeText(box.value);document.getElementById('export63').textContent='Copied eligible addresses';}catch(e){box.focus();box.select();document.getElementById('export63').textContent='Select and copy addresses manually';}}
const sleep = ms => new Promise(r => setTimeout(r, ms));

// ── Tabs ──────────────────────────────────────────────────────
function switchTab(name) {
  document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));
  document.getElementById('tab-'+name).classList.add('active');
  document.getElementById('pane-'+name).classList.add('active');
}

function setSmartPeriod(p) {
  smartPeriod = p;
  ['1d','7d','30d'].forEach(k => {
    document.getElementById('smP-'+k)?.classList.toggle('active', k===p);
  });
  const lbl = document.getElementById('smPeriodLabel');
  if (lbl) lbl.textContent = p.toUpperCase();
  // Swap active period data for all wallets that have multi-period data
  wallets.forEach(w => {
    const d = w._periods?.[p];
    if (d) {
      w.pnl      = d.pnl;
      w.winrate  = d.winrate;
      w.holdMins = d.holdMins;
      w.trades   = d.trades;
      w.tag = w.pnl>50000?'whale' : w.winrate>0.65?'smart' : w.trades>300?'bot' : '';
    }
  });
  save();
  applyFilters();
}

function setCAPeriod(p) {
  caPeriod = p;
  ['1d','7d','30d'].forEach(k => {
    document.getElementById('caP-'+k)?.classList.toggle('active', k===p);
  });
  // If we already have results, re-render with new period data
  if (caWallets.length) {
    // Swap in the pre-fetched period data for each wallet
    caWallets.forEach(w => {
      const d = w._periods?.[p];
      if (d) {
        w.pnl      = d.pnl;
        w.winrate  = d.winrate;
        w.holdMins = d.holdMins;
        w.trades   = d.trades;
        w.hasStats = d.pnl !== null;
        w.tag = (d.pnl??0)>50000?'whale':(d.winrate??0)>0.65?'smart':(d.trades??0)>300?'bot':'';
      }
    });
    renderCA();
  }
}

// ── UI helpers ────────────────────────────────────────────────
function log(msg, type='') {
  const p = document.getElementById('logPanel');
  p.style.display = 'block';
  const l = document.createElement('div');
  l.className = 'log-line ' + type;
  l.textContent = '[' + new Date().toLocaleTimeString() + '] ' + msg;
  p.appendChild(l); p.scrollTop = p.scrollHeight;
}
function setProgress(pct) { document.getElementById('progressWrap').style.display='block'; document.getElementById('progressFill').style.width=Math.min(100,pct)+'%'; }
function setStatus(txt, type='') { const el=document.getElementById('statusPill'); el.textContent='◎ '+txt; el.className='status-pill '+type; }
function toast(msg) { const t=document.getElementById('toastEl'); t.textContent=msg; t.classList.add('show'); clearTimeout(t._t); t._t=setTimeout(()=>t.classList.remove('show'),2600); }
function badges() {
  document.getElementById('tb-smart').textContent    = wallets.length;
  document.getElementById('tb-trending').textContent = trending.length;
  document.getElementById('tb-ca').textContent       = caWallets.length;
}

// ── Proxy ─────────────────────────────────────────────────────
const PROXY = window.location.origin;
async function pf(url) {
  const controller=new AbortController();const timer=setTimeout(()=>controller.abort(),30000);let r;try{r=await fetch(PROXY + '/proxy?' + encodeURIComponent(url),{signal:controller.signal});}finally{clearTimeout(timer);}
  if (!r.ok) throw new Error('proxy ' + r.status);
  const j = await r.json();
  if (j.error) throw new Error(j.error);
  return j;
}

// ── Helpers ───────────────────────────────────────────────────
function knownNumber(v) { return v == null || (typeof v !== 'number' && typeof v !== 'string') || (typeof v === 'string' && !v.trim()) || !Number.isFinite(Number(v)) ? null : Number(v); }
function validWR59(v){const n=knownNumber(v);return n!==null&&n>=0&&n<=1?n:null;}
function parsePeriodData(w,p) {
 const pnl=knownNumber(w[`realized_profit_${p}`]);
 const wr=knownNumber(w[`winrate_${p}`]);
 const winrate=wr!==null&&wr>=0&&wr<=1?wr:null;
 const seconds=knownNumber(w[`avg_holding_period_${p}`]);
 const holdMins=seconds===null?null:seconds/60;
 const buys=knownNumber(w[`buy_${p}`] ?? (p==='30d'?w.buy:null));
 const sells=knownNumber(w[`sell_${p}`] ?? (p==='30d'?w.sell:null));
 const trades=buys===null||sells===null?null:buys+sells;
 return {pnl,winrate,holdMins,buys,sells,trades};
}
function parseEntry(w, period) {
  const addr = w.wallet_address || w.address; if (!addr) return null;
  const d = parsePeriodData(w, period);
  return {addr, ...d};
}
function mkWallet(addr, pnl, winrate, holdMins, trades, source, periods) {
  return { id:addr, address:addr, label:'', source, pnl, winrate, holdMins, trades,
    _periods: periods || null,
    tag: pnl>50000?'whale' : winrate>0.65?'smart' : trades>300?'bot' : '',
    lastActive: Date.now() };
}

// ── Leaderboards → wallets[] ──────────────────────────────────
async function scrapeLeaderboards(minWr, minPnl, minTrades, seen) {
  // Always fetch all 6 endpoints (all 3 periods × PnL + WinRate)
  // Each leaderboard response contains all period fields, so we store all 3 at once
  const eps = [
    {url:'https://gmgn.ai/defi/quotation/v1/rank/sol/wallets/1d?orderby=pnl&direction=desc&limit=200',     label:'1d PnL',     period:'1d'},
    {url:'https://gmgn.ai/defi/quotation/v1/rank/sol/wallets/1d?orderby=winrate&direction=desc&limit=200', label:'1d WinRate', period:'1d'},
    {url:'https://gmgn.ai/defi/quotation/v1/rank/sol/wallets/7d?orderby=pnl&direction=desc&limit=200',     label:'7d PnL',     period:'7d'},
    {url:'https://gmgn.ai/defi/quotation/v1/rank/sol/wallets/7d?orderby=winrate&direction=desc&limit=200', label:'7d WinRate', period:'7d'},
    {url:'https://gmgn.ai/defi/quotation/v1/rank/sol/wallets/30d?orderby=pnl&direction=desc&limit=200',    label:'30d PnL',    period:'30d'},
    {url:'https://gmgn.ai/defi/quotation/v1/rank/sol/wallets/30d?orderby=winrate&direction=desc&limit=200',label:'30d WinRate',period:'30d'},
  ];
  let added = 0;
  for (let i=0; i<eps.length; i++) {
    const {url, label, period} = eps[i];
    try {
      log(`[Leaderboard] ${label}…`);
      const d = await pf(url);
      const list = d.data?.rank || d.rank || [];
      log(`[Leaderboard] ${label} — ${list.length} entries`);
      for (const w of list) {
        const addr = w.wallet_address || w.address; if (!addr) continue;
        // Use the threshold period (currently selected) to decide whether to include
        const threshold = parsePeriodData(w, smartPeriod);
        if (threshold.winrate < minWr || threshold.pnl < minPnl || threshold.trades < minTrades) continue;
        if (seen.has(addr)) {
          // Already added — update its period data with any new info from this endpoint
          const existing = wallets.find(ww => ww.address === addr);
          if (existing) {
            if(existing.source==='dedge') existing.source='gmgn';
            captureTags(existing,w);
            if (!existing._periods) existing._periods = {};
            for(const p of ['1d','7d','30d']) {
              const pd=parsePeriodData(w,p);
              existing._periods[p]={...existing._periods[p],...Object.fromEntries(Object.entries(pd).filter(([k,v])=>v!==null))};
            }
          }
          continue;
        }
        seen.add(addr);
        // Pre-store all 3 periods from this single response (all fields are present)
        const periods = {
          '1d':  parsePeriodData(w, '1d'),
          '7d':  parsePeriodData(w, '7d'),
          '30d': parsePeriodData(w, '30d'),
        };
        const active = periods[smartPeriod];
        wallets.unshift(mkWallet(addr, active.pnl, active.winrate, active.holdMins, active.trades, 'gmgn', periods));
        captureTags(wallets[0],w);
        added++;
        log(`  ✓ ${addr.slice(0,8)}… $${Math.round(active.pnl).toLocaleString()} ${active.winrate===null?'N/A':Math.round(active.winrate*100)}%WR`, 'ok');
      }
      setSmartPeriod(smartPeriod); badges();
      setProgress(5 + Math.round((i+1)/eps.length * 90));
      await sleep(650);
    } catch(e) { log(`[Leaderboard] ${label} failed: ${e.message}`, 'err'); }
  }
  return added;
}

// ── Trending buyers → trending[] (separate, no stats) ─────────
// Prefer established tokens within the existing GMGN ranking; unknown age is not a rejection.
function prioritizeTrending53(rows, now=Date.now()) {
  const seen=new Set(), out=[];
  for(const t of rows){
    const address=t.address||t.token_address;
    if(!address||seen.has(address))continue; seen.add(address);
    let age=null;
    // Only explicit creation fields; do not treat last trade or update time as creation.
    for(const key of ['creation_timestamp','created_timestamp','create_timestamp','created_at']){
      const raw=t[key]; if(raw===null||raw===undefined||raw==='')continue;
      let ms=Number(raw); if(Number.isFinite(ms)&&ms>0){if(ms<1e12)ms*=1000;}else{ms=typeof raw==='string'?Date.parse(raw):NaN;}
      if(Number.isFinite(ms)&&ms>=Date.UTC(2020,0,1)&&ms<=now){age=(now-ms)/60000;break;}
    }
    const bucket=age===null?'unknown':age<15?'<15m':age<60?'15–60m':age<=10080?'1h–7d':'>7d';
    out.push({address,bucket});
  }
  const order=['1h–7d','15–60m','unknown','<15m','>7d'];
  return out.sort((a,b)=>order.indexOf(a.bucket)-order.indexOf(b.bucket));
}
async function scrapeTrendingWallets(seenTrend) {
  log('[Trending] Fetching hot tokens…', 'inf');
  let added = 0;
  try {
    const base='https://gmgn.ai/defi/quotation/v1/rank/sol/swaps/1h?orderby=swaps&direction=desc&limit=';
    let td, requested=50;
    try { td=await pf(base+50); if(td.code!==0||!Array.isArray(td.data?.rank||td.rank))throw Error('Invalid rank response'); }
    catch(e){ if(/429|403|rate.limit/i.test(e.message)||pendingOnly)throw e; requested=20; td=await pf(base+20); }
    if(td.code!==0||!Array.isArray(td.data?.rank||td.rank))throw Error('Invalid rank response');
    const ranked=prioritizeTrending53(td.data?.rank||td.rank||[]);
    let history={}; try{history=JSON.parse(localStorage.getItem('ss54tokenHistory')||'{}')||{};}catch(e){}
    const now=Date.now(), cooldown=30*60000;
    for(const k of Object.keys(history))if(!Number.isFinite(history[k])||now-history[k]>86400000)delete history[k];
    const fresh=ranked.filter(t=>!(history[t.address]>now-cooldown));
    const selected=fresh.slice(0,50), tokens=selected.map(t=>t.address);
    const ageSummary=rows=>['1h–7d','15–60m','unknown','<15m','>7d'].map(k=>`${k}: ${rows.filter(t=>t.bucket===k).length}`).join(' | ');
    document.getElementById('ageReport53').textContent=`Token rank: requested ${requested} | received ${ranked.length} unique | selected ${tokens.length} | recent skipped ${ranked.length-fresh.length} (30 min cooldown). Token age — received: ${ageSummary(ranked)}; selected: ${ageSummary(selected)}`;
    log(`[Trending] ${tokens.length} hot tokens; ${ageSummary(selected)}`);
    for (let i=0; i<tokens.length; i++) {
      const tok = tokens[i];
      try {
        const bd = await pf(`https://gmgn.ai/defi/quotation/v1/tokens/top_buyers/sol/${tok}?limit=50&orderby=profit&direction=desc`);
        if(bd.code!==0)throw Error('Invalid buyers response');
        let buyers = bd.data?.holders ?? bd.holders ?? bd.data ?? [];
        if (!Array.isArray(buyers)) buyers = Object.values(buyers).find(v=>Array.isArray(v)) || [];
        for (const b of buyers) {
          const addr = b.wallet_address || b.address;
          if (!addr || seenTrend.has(addr)) continue;
          seenTrend.add(addr);
          const gmgnTags = [...(b.tags||[]),...(b.maker_token_tags||[])].filter(t=>typeof t==='string').slice(0,4);
          trending.push({address:addr, tokenCa:tok, tags:gmgnTags, addedAt:Date.now()});
          added++;
        }
        saveTrending(); renderTrending(); badges();
        history[tok]=Date.now(); try{localStorage.setItem('ss54tokenHistory',JSON.stringify(history));}catch(e){}
        await sleep(350);
      } catch(e) { log(`[Trending] ${tok.slice(0,8)}… ${e.message}`, 'err'); if(/429|403|rate.limit/i.test(e.message)||pendingOnly)break; }
    }
  } catch(e) { log(`[Trending] failed: ${e.message}`, 'err'); }
  log(`[Trending] Done — ${added} addresses`, added>0?'ok':'inf');
  return added;
}

// ── Main pipeline ─────────────────────────────────────────────
async function startScrape() {
  normalizeNumericInputs();
  if (scraping || document.getElementById("hAnalyze").disabled || document.getElementById("t18scan").disabled) return;
  scraping = true;
  const timer = document.getElementById('discoverTimer43');
  const started = Date.now(); lastDiscovery55=started;
  let outcome = 'Finished';
  const tick = (state) => {
    const sec = Math.max(0, Math.floor((Date.now()-started)/1000));
    const elapsed = [Math.floor(sec/3600), Math.floor(sec/60)%60, sec%60].map(n=>String(n).padStart(2,'0')).join(':');
    timer.textContent = `Auto-Discover timer: ${elapsed} — ${state}`;
  };
  tick('Running');
  const timerId = setInterval(()=>tick('Running'), 250);
  const btn = document.getElementById('scrapeBtn');
  btn.disabled=true; btn.textContent='⟳ Running…';
  const locked = ['hAnalyze','devScan34','offlineBtn45','t18scan','profile55'].map(id=>document.getElementById(id));
  const prior = locked.map(b=>b.disabled); locked.forEach(b=>b.disabled=true);
  let gmgnFailed=false; const before51=new Set(gmgnCandidates.map(w=>w.address)); document.getElementById("pass50a").textContent="Running…";
  const gs=document.getElementById("gmgnSummary49"), es=document.getElementById("edgeSummary49"); gs.textContent="GMGN: Running…"; es.textContent="dEdge: Waiting…";
  try {
  document.getElementById('logPanel').innerHTML='';
  document.getElementById('logPanel').style.display='block';
  setStatus('Scraping…','running'); setProgress(2);

  const minWr     = (parseFloat(document.getElementById('cfgMinWr').value)    ||0)/100;
  const minPnl    =  parseFloat(document.getElementById('cfgMinPnl').value)   ||0;
  const minTrades =  parseInt(document.getElementById('cfgMinTrades').value)  ||0;
  const useGmgn   = document.getElementById('cfgGmgn').checked;
  const useTrend  = document.getElementById('cfgTrending').checked;

    let lb=0, tr=0;
    if (useGmgn) { const seen=new Set(wallets.map(w=>w.address)); lb=await scrapeLeaderboards(minWr,minPnl,minTrades,seen); }
    if (useTrend){ const seen=new Set(trending.map(w=>w.address)); tr=await scrapeTrendingWallets(seen); }
    save(); applyFilters(); setProgress(100); badges();
    gs.textContent=`GMGN: ${useGmgn?lb+" new smart":"Leaderboard disabled"} | ${useTrend?tr+" new trending":"Trending disabled"}`;
    setStatus(`Done — ${lb} smart + ${tr} trending`,'done');
    log(`✓ ${lb} smart money + ${tr} trending addresses`,'inf');
    toast(`✓ ${lb} smart money wallets added`);
  } catch(e) { gmgnFailed=true; gs.textContent='GMGN error: '+e.message; log('GMGN: '+e.message,'err'); }
  finally {
    let edgeOK=false; es.textContent="dEdge: Running…";
    try { edgeOK=await importDedge36(true); } catch(e) { log('dEdge: '+e.message,'err'); }
    es.textContent='dEdge: '+(edgeOK?(document.getElementById('dedgeStatus36').textContent.split('\n')[1]||'Finished'):'Failed — see diagnostics');
    outcome=gmgnFailed||!edgeOK?'Finished with source errors':'Finished';
    setStatus(outcome,gmgnFailed||!edgeOK?'error':'done');
    locked.forEach((b,i)=>b.disabled=prior[i]);
    applyFilters();
    discovery51={before:before51,error:gmgnFailed||!edgeOK}; refreshCounts51();
    clearInterval(timerId); tick(outcome);
    scraping=false; btn.disabled=false; btn.textContent='▶ Auto-Discover (GMGN + dEdge)';
  }
}

// ── CA Lookup ─────────────────────────────────────────────────
async function caLookup() {
  const ca = document.getElementById('caInput').value.trim();
  if (!ca) return toast('Paste a contract address first');

  const btn    = document.getElementById('caBtn');
  const banner = document.getElementById('caBanner');
  btn.disabled=true; btn.innerHTML='<span class="spinning">◎</span> Fetching…';
  banner.style.display='none';
  caWallets=[]; renderCA(); badges();

  try {
    log(`[CA] ${ca.slice(0,8)}…`,'inf');
    const bd = await pf(`https://gmgn.ai/defi/quotation/v1/tokens/top_buyers/sol/${ca}?limit=100&orderby=profit&direction=desc`);
    let buyers = bd.data?.holders ?? bd.holders ?? bd.data ?? [];
    if (!Array.isArray(buyers)) buyers = Object.values(buyers).find(v=>Array.isArray(v)) || [];

    if (!buyers.length) {
      banner.className='ca-banner err';
      banner.textContent='No buyers found — check the CA is correct and try again.';
      banner.style.display='block'; return;
    }

    log(`[CA] ${buyers.length} buyers — fetching stats…`,'inf');

    for (let i=0; i<Math.min(buyers.length,100); i++) {
      const addr = buyers[i].wallet_address || buyers[i].address;
      if (!addr) continue;
      // Use null sentinels so we can distinguish "GMGN returned null" from "no data"
      const entry = {address:addr, tokenCa:ca, source:'ca', pnl:null, winrate:null, holdMins:null, trades:null, tag:'', hasStats:false, lastActive:Date.now()};
      try {
        // Fetch once with period=30d — response includes all period fields (1d/7d/30d)
        const sd = await pf(`https://gmgn.ai/defi/quotation/v1/smartmoney/sol/walletNew/${addr}?period=30d`);
        const w = sd.data;
        if (w && typeof w === 'object') {
          // Pre-compute stats for all 3 periods from the single response
          const parsePeriod = (buyKey, sellKey, pnlKey) => {
            const pnl     = w[pnlKey] != null ? parseFloat(w[pnlKey]) : null;
            const winrate = w.winrate  != null ? parseFloat(w.winrate) : null; // same value regardless of period
            const holdMins= w.avg_holding_peroid != null ? Math.round(parseFloat(w.avg_holding_peroid)/60) : null;
            const trades  = parseInt(w[buyKey]??0) + parseInt(w[sellKey]??0) || null;
            return {pnl, winrate, holdMins, trades};
          };
          entry._periods = {
            '1d':  parsePeriod('buy_1d',  'sell_1d',  'realized_profit_1d'),
            '7d':  parsePeriod('buy_7d',  'sell_7d',  'realized_profit_7d'),
            '30d': parsePeriod('buy_30d', 'sell_30d', 'realized_profit_30d'),
          };
          // Apply the currently selected period
          const d = entry._periods[caPeriod];
          entry.pnl      = d.pnl;
          entry.winrate  = d.winrate;
          entry.holdMins = d.holdMins;
          entry.trades   = d.trades;
          entry.hasStats = d.pnl !== null;
          entry.tag = (d.pnl??0)>50000?'whale':(d.winrate??0)>0.65?'smart':(d.trades??0)>300?'bot':'';
        }
      } catch(_) {}
      caWallets.push(entry);
      if ((i+1)%5===0) { renderCA(); badges(); }
      await sleep(300);
    }

    const withFull    = caWallets.filter(w=>w.hasStats && w.winrate!==null).length;
    const withPartial = caWallets.filter(w=>w.hasStats && w.winrate===null).length;
    const addrOnly    = caWallets.filter(w=>!w.hasStats).length;
    banner.className='ca-banner';
    banner.textContent=`✓ ${caWallets.length} wallets · ${withFull} full stats · ${withPartial} PnL+trades only · ${addrOnly} address-only`;
    banner.style.display='block';
    renderCA(); badges();
    log(`[CA] Done — ${caWallets.length} wallets, ${withFull+withPartial} with stats`,'ok');

  } catch(e) {
    banner.className='ca-banner err';
    banner.textContent='Error: '+e.message+' — is server.py running?';
    banner.style.display='block';
    log(`[CA] failed: ${e.message}`,'err');
  }
  btn.disabled=false; btn.textContent='Fetch Traders';
}

function clearCA()       { caWallets=[]; renderCA(); badges(); document.getElementById('caBanner').style.display='none'; document.getElementById('caInput').value=''; }
function clearTrending() { if(!confirm('Clear all trending wallets?')) return; trending=[]; saveTrending(); renderTrending(); badges(); }

// ── Smart money filter/sort ───────────────────────────────────
function toggleFilters() { document.getElementById('filterPanel').classList.toggle('open'); document.getElementById('filterBtn').classList.toggle('on'); }
function resetFilters() {
  ['fPnlMin','fPnlMax','fWrMin','fWrMax','fHoldMin','fHoldMax','fTradesMin','fTradesMax','fSearch'].forEach(id=>{const el=document.getElementById(id);if(el)el.value='';});
  document.querySelectorAll('.v2filter,.hfilter,.qfilter').forEach(e=>e.value=''); document.querySelectorAll('.qcheck').forEach(e=>e.checked=false); document.getElementById('hPartial').checked=false; document.getElementById('fTag').value=''; applyFilters(); saveFilters22();
}
let gmgnCandidates=[];
let rejected=[];
let hDiagnostics=[];
function captureTags(w,raw){w._sourceTags=[...new Set([...(w._sourceTags||[]),...(Array.isArray(raw.tags)?raw.tags:[]),...(Array.isArray(raw.maker_token_tags)?raw.maker_token_tags:[])].filter(x=>typeof x==='string'))];}
function qualityReason(w){
 const d=w._periods?.['7d']||{};
 for(const e of document.querySelectorAll('.qfilter')){if(e.value==='')continue;let v=d[e.dataset.key];if(e.dataset.key==='winrate'&&v!=null)v*=100;if(!Number.isFinite(v))return e.dataset.key+' unavailable';if(e.dataset.bound==='min'?v<Number(e.value):v>Number(e.value))return e.dataset.key+' outside limit';}
 const tags=(w._sourceTags||[]).join(' ').toLowerCase();
 for(const e of document.querySelectorAll('.qcheck:checked')){if(e.value==='bot'&&(/bot/.test(tags)||w.tag==='bot'))return 'bot signal';if(e.value==='sniper'&&/sniper/.test(tags))return 'sniper tag';if(e.value==='creator'&&/creator|dev_token|developer/.test(tags))return 'creator tag';}
 return '';
}
function diagnosticsText27(mode='all') {
 const rows=hDiagnostics.filter(d=>{if(mode==='all')return true;if(mode==='errors')return d.status==='ERROR';const h=freshHelius(d.w);return !!h&&!h.early_rejected&&(h.analysis_status!=='sample_only'||h.profit_status==='partial'||h.profit_status==='insufficient_data'||d.status==='INSUFFICIENT'||d.status==='PARTIAL');});
 const counts={};for(const d of rows)counts[d.status]=(counts[d.status]||0)+1;
 return `SolScope V60 diagnostics (engine V47) — ${mode} — ${new Date().toISOString()}\nWallets: ${rows.length}\n${Object.entries(counts).map(([k,v])=>`${k}: ${v}`).join(' | ')}\n\n`+rows.map(d=>`${d.w.address} — ${d.status}\n${d.reasons.concat(Object.entries(freshHelius(d.w)?.profit_quote_samples||{}).map(([k,v])=>`${k} diagnostic: ${JSON.stringify(v)}`)).join('\n')}`).join('\n\n');
}
async function copyDiagnostics27(mode){
 const report=diagnosticsText27(mode), status=document.getElementById('hCopyStatus'), box=document.getElementById('hCopyFallback');box.hidden=false;box.value=report;
 try{await navigator.clipboard.writeText(report);status.textContent='Copied successfully.';return;}catch(e){}
 box.hidden=false;box.value=report;box.focus();box.select();box.setSelectionRange(0,report.length);
 try{if(document.execCommand('copy')){box.hidden=true;status.textContent='Copied successfully.';return;}}catch(e){}
 status.textContent='Automatic copy unavailable. Copy the selected text manually or use Export Diagnostics.';
}
function exportDiagnostics27(){
 const url=URL.createObjectURL(new Blob([diagnosticsText27()],{type:'text/plain;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download='SolScope-V60-diagnostics.txt';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);document.getElementById('hCopyStatus').textContent='Report download requested.';
}
function renderHDiagnostics(){
 const el=document.getElementById('hReasons');if(!el)return;
 const counts={};for(const d of hDiagnostics)counts[d.status]=(counts[d.status]||0)+1;
 el.textContent=Object.entries(counts).map(([k,v])=>`${k}: ${v}`).join(' | ')+'\n\n'+hDiagnostics.map(d=>`${d.w.address} — ${d.status}\n${d.reasons.concat(Object.entries(freshHelius(d.w)?.profit_quote_samples||{}).map(([k,v])=>`${k} diagnostic: ${JSON.stringify(v)}`)).join('\n')}`).join('\n\n');
}
function gmgnReport55(){
 const counts={}, eligible=new Set(gmgnCandidates.map(w=>w.address)), main=new Set(wallets.map(w=>w.address)), reasons=new Map(rejected), trend=new Map(trending.map(w=>[w.address,w]));
 for(const [,r] of rejected)counts[r]=(counts[r]||0)+1;
 const rows=[...trend.values()], pending=rows.filter(w=>!main.has(w.address)), fresh=pending.filter(t18fresh);
 const missing=rejected.filter(([,r])=>/unavailable|missing/i.test(r)).length;
 const recent=rows.filter(w=>w.addedAt>=lastDiscovery55);
 const recentLines=recent.map(w=>w.address+' — '+(eligible.has(w.address)?'ELIGIBLE':reasons.get(w.address)|| (main.has(w.address)?'Other active filter':t18fresh(w)?'Profile stored; not promoted':'Awaiting fresh profile')));
 return ['SolScope V63 GMGN report — '+new Date().toISOString(),`Stored main: ${wallets.length} | Eligible (combined): ${eligible.size} | Recorded exclusions: ${rejected.length}`,`Missing data (first rejection; unverified): ${missing} | Other recorded exclusions: ${rejected.length-missing}`,`Trending unique: ${rows.length} | In main: ${rows.length-pending.length} | Not in main: ${pending.length} | Fresh profile outside main: ${fresh.length} | Awaiting fresh profile outside main: ${pending.length-fresh.length}`,`Never completed outside main: ${profilePending56().length} | Completed outside main: ${pending.filter(profileDone63).length}`,`Latest discovery new trending (this session): ${recent.length}`,document.getElementById('profileStatus55').textContent,document.getElementById('profileProgress56').textContent,'PnL mapping: realized_profit_7d; missing values are not zero. Currency and live values not independently verified.','First recorded rejection per wallet:',...Object.entries(counts).map(([k,v])=>`${v}: ${k}`),'','Latest discovery addresses:',...recentLines,'','Latest profile scan addresses:',...profileRun63,'','All recorded rejection details:',...rejected.map(x=>x.join(' — '))].join('\n');
}
function showRejected(){document.getElementById('rejectReasons').textContent=gmgnReport55();}
async function copyGMGN55(){const report=gmgnReport55(),status=document.getElementById('gmgnCopy55'),box=document.getElementById('gmgnFallback55');try{await navigator.clipboard.writeText(report);status.textContent='Copied successfully.';return;}catch(e){}box.hidden=false;box.value=report;box.focus();box.select();box.setSelectionRange(0,report.length);try{if(document.execCommand('copy')){box.hidden=true;status.textContent='Copied successfully.';return;}}catch(e){}status.textContent='Copy selected text manually or use Export GMGN Report.';}
function exportGMGN55(){const url=URL.createObjectURL(new Blob([gmgnReport55()],{type:'text/plain;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download='SolScope-V63-GMGN-report.txt';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);document.getElementById('gmgnCopy55').textContent='Report download requested.';}

let auditRows58=[];
async function auditGMGN58(){
 const btn=document.getElementById('audit58'),status=document.getElementById('auditStatus58'),links=document.getElementById('auditLinks58');
 const locks=['audit58','profile55','scrapeBtn','devScan34','hAnalyze','offlineBtn45','t18scan'].map(id=>document.getElementById(id));if(scraping||locks.some(b=>b.disabled))return;
 const sample=['77jYQhNa9M1eskmBQkDkdG4VHyJaeyhSZNLeS7YwLnAp','CHDbebWQ7AQbsH39jYP5VU9C5mbuUwQsBiG262YKQ4JL'].map(address=>({group:'probe',address}));
 auditRows58=[];links.replaceChildren();locks.forEach(b=>b.disabled=true);
 try{for(const row of sample){status.textContent=`Audit ${auditRows58.length+1}/${sample.length}`;const stored=wallets.find(w=>w.address===row.address);row.cached7d=stored?._periods?.['7d']??null;
 row.probes=[];for(const period of ['wallet_stat','profit_stat']){try{const addr=encodeURIComponent(row.address);const url=period==='wallet_stat'?`https://gmgn.ai/api/v1/wallet_stat/sol/${addr}/7d`:`https://gmgn.ai/pf/api/v1/wallet/sol/${addr}/profit_stat/7d`;const j=await pf(url);const d=j.data;if(j.code!==0||!d||typeof d!=='object')throw Error('Missing profile');const returned=d.wallet_address??d.address??null;if(returned&&returned!==row.address)throw Error('Profile address mismatch');const fields={};function walk(o,path,depth){if(!o||typeof o!=='object'||depth>4||Array.isArray(o))return;for(const [k,v] of Object.entries(o)){const key=path+k;if(v&&typeof v==='object')walk(v,key+'.',depth+1);else if(/win|hold|duration|profit_num|pnl_.*num|realized_profit_7d/i.test(key))fields[key]=v;}}walk(d,'',0);row.probes.push({period,keys:Object.keys(d),fields,returned,raw:d});}catch(e){row.probes.push({period,error:String(e.message)});if(/429|403|rate.limit/i.test(e.message)){row.error=String(e.message);break;}}await sleep(650);}
 auditRows58.push(row);const a=document.createElement('a');a.href='https://gmgn.ai/sol/address/'+encodeURIComponent(row.address);a.target='_blank';a.rel='noopener';a.style.color='#36dba0';a.textContent=row.group+' — '+row.address.slice(0,8)+' | variants '+row.probes.length+' (open GMGN)';links.append(a,document.createElement('br'));if(row.error)break;await sleep(650);}
 status.textContent=`Audit finished: ${auditRows58.length}/${sample.length}; errors: ${auditRows58.flatMap(r=>r.probes).filter(p=>p.error).length}. Export report. No filters or stored profiles changed.`;
 }finally{locks.forEach(b=>b.disabled=false);}}
function exportAudit58(){if(!auditRows58.length)return toast('Run GMGN audit first');const report={version:62,at:new Date().toISOString(),note:'Raw API values; currency not independently verified. Compare with GMGN UI at same period.',rows:auditRows58};const url=URL.createObjectURL(new Blob([JSON.stringify(report,null,2)],{type:'text/plain;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download='SolScope-V62-GMGN-audit.txt';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);}

async function copyAudit60(){
 if(!auditRows58.length)return toast('Run GMGN audit first');
 const box=document.getElementById('auditText60'),status=document.getElementById('auditCopy60');
 const report=JSON.stringify({version:62,rows:auditRows58.map(r=>({...r,rawFields:Object.fromEntries(Object.entries(r.rawFields||{}).filter(([k,v])=>v===null||typeof v!=='object'))}))},null,2);
 box.hidden=false;box.value=report;
 try{await navigator.clipboard.writeText(report);status.textContent='Copied successfully — paste into chat.';return;}catch(e){}
 box.focus();box.select();box.setSelectionRange(0,report.length);
 try{if(document.execCommand('copy')){status.textContent='Copied successfully — paste into chat.';return;}}catch(e){}
 status.textContent='Select all text in the box and copy manually.';
}

let lastDiscovery55=Infinity;
let profileCancel56=false;
let profileClock57=null,profileStart57=0,profileLiveText57="";
function paintProfile57(){const e=document.getElementById("profileLive57");if(e)e.textContent=profileLiveText57+" | Elapsed: "+Math.floor((Date.now()-profileStart57)/1000)+"s";}
function priority58(w){const tags=(w.tags||[]).join(' ').toLowerCase();return /bot|sniper|creator|developer/.test(tags)?-1:/smart|whale/.test(tags)?1:0;}
function profileDone63(w){return !!(w._t18?.at&&["1d","7d","30d"].every(p=>w._t18.periods?.[p]));}
function profilePending56(){const main=new Set(wallets.map(w=>w.address));return [...new Map(trending.map(w=>[w.address,w])).values()].filter(w=>!main.has(w.address)&&!profileDone63(w));}
async function profileTrending55(){
 const btn=document.getElementById('profile55'),status=document.getElementById('profileStatus55'),dev=document.getElementById('devScan34'),hel=document.getElementById('hAnalyze'),off=document.getElementById('offlineBtn45'),stop=document.getElementById('profileStop56'),progress=document.getElementById('profileProgress56');
 if(scraping||btn.disabled||dev.disabled||hel.disabled||document.getElementById('t18scan').disabled)return;
 const locks=[btn,dev,hel,off,document.getElementById('scrapeBtn')],prior=locks.map(x=>x.disabled);locks.forEach(x=>x.disabled=true);stop.hidden=false;profileCancel56=false;profileStart57=Date.now();profileLiveText57="Starting";paintProfile57();profileClock57=setInterval(paintProfile57,1000);
 if(storageErrors63.size){status.textContent="Storage error: export backup before scanning";clearInterval(profileClock57);stop.hidden=true;locks.forEach((x,i)=>x.disabled=prior[i]);return;}
 const before=new Set(gmgnCandidates.map(w=>w.address)),initial=profilePending56().length,auto=document.getElementById('profileAuto56').checked;let added=0,requests=0,batches=0,completed=0;profileRun63=[];
 try{for(let i=0;i<(auto?5:1)&&!profileCancel56;i++){
 if(!profilePending56().some(w=>!(w._t24retry>Date.now())&&!(w._v25at>Date.now()-86400000)))break;
 status.textContent='Fetching GMGN profiles — batch '+(i+1);const ok=await scanT18(100,true);batches++;requests+=profileRequests56;completed+=Number((document.getElementById("t18status").textContent.match(/Batch finished: (\d+) profiles/)||[])[1]||0);added+=promoteT18(false);applyFilters();
 const remaining=profilePending56().length;progress.textContent=`Remaining: ${remaining} | Session progress: ${initial?Math.max(0,Math.round(100*(initial-remaining)/initial)):100}% | Batches: ${batches} | GMGN requests: ${requests}`;
 status.textContent=document.getElementById('t18status').textContent+' | Profiles completed this run: '+completed+' | Added to main (includes cached profiles): '+added+' | Newly eligible: '+gmgnCandidates.filter(w=>!before.has(w.address)).length+' | Eligible total: '+gmgnCandidates.length;showRejected();
 if(!ok||profileCancel56||!remaining)break;if(auto&&i<4){status.textContent+=' | Cooling down 15s';await sleep(15000);}
 }if(!batches)status.textContent='No ready pending profiles (or retry cooldown active).';else if(profileCancel56)status.textContent+=' | Stopped';showRejected();
 }catch(e){status.textContent='Profile error: '+e.message;}finally{clearInterval(profileClock57);paintProfile57();stop.hidden=true;locks.forEach((x,i)=>x.disabled=prior[i]);}}



function normalizeDigits(value) {
 return String(value).replace(/[۰-۹]/g,c=>String(c.charCodeAt(0)-0x06F0)).replace(/[٠-٩]/g,c=>String(c.charCodeAt(0)-0x0660)).replace(/٫/g,'.').replace(/٬/g,'');
}
const numericSelector = '.tfilter,.v2filter,.hfilter,.qfilter,#fPnlMin,#fPnlMax,#fWrMin,#fWrMax,#fHoldMin,#fHoldMax,#fTradesMin,#fTradesMax,#cfgMinWr,#cfgMinPnl,#cfgMinTrades';
function normalizeNumericInputs(){document.querySelectorAll(numericSelector).forEach(e=>{const v=normalizeDigits(e.value);if(v!==e.value)e.value=v;});}
document.addEventListener('input',e=>{if(e.target.matches(numericSelector)){const v=normalizeDigits(e.target.value);if(v!==e.target.value)e.target.value=v;}},true);

function toggleResult435(id,other){const p=document.getElementById(id);p.open=!p.open;document.getElementById(other).open=false;if(p.open)p.scrollIntoView({block:"start"});}
function resultDate52(w){const t=Number(w._helius?.analyzed_at)*1000;return Number.isFinite(t)&&t>0?new Date(t).toLocaleString():"Unknown";}
function resultMeta52(root,rows,key){const ids=rows.map(r=>r.d.w.address);let old;try{old=JSON.parse(sessionStorage.getItem(key)||"null");sessionStorage.setItem(key,JSON.stringify(ids));}catch(e){}const stamp=new Date().toLocaleString();const added=Array.isArray(old)?ids.filter(a=>!old.includes(a)).length:null;const moved=Array.isArray(old)?ids.filter((a,i)=>old.includes(a)&&old.indexOf(a)!==i).length:null;const p=document.createElement("p");p.style.fontSize="11px";p.textContent="List recalculated: "+stamp+" | New entries: "+(added??"baseline")+" | Rank changes: "+(moved??"baseline")+" (vs previous calculation; cached data)";root.append(p);return stamp;}
function renderClosest43(rules){
 const root=document.getElementById('closest43');if(!root)return;
 const rows=hDiagnostics.filter(d=>creator34(d.w)?.dev_status==='clear').map(d=>{
 const h=freshHelius(d.w);let total=0,earned=0,known=0;const issues=[];
 for(const e of rules){const k=e.dataset.key,l=Number(e.value),min=e.dataset.bound==='min';let v=h?(k==='swap_coverage_pct'?swapCoverage(h):h[k]):null;
 if(h?.verified_fast40?.length&&k==='min_hold_seconds'){const t=Math.min(...h.verified_fast40.map(x=>x.seconds));v=Number.isFinite(v)?Math.min(v,t):t;}
 const weight=/hold_seconds|first_sell|fast_sell/.test(k)?3:1;total+=weight;
 if(!Number.isFinite(v)){issues.push(k+': unavailable');continue;}known+=weight;
 const pass=min?v>=l:v<=l;const fit=pass?1:min&&l>0?Math.max(0,v/l):!min&&l>=0?Math.max(0,1-(v-l)/100):0;earned+=weight*Math.min(1,fit);
 if(!pass)issues.push(k+': '+Number(v.toFixed(2))+' (target '+(min?'>=':'<=')+l+')');}
 const perfect=!!h&&rules.length>0&&d.status==='PASS SAMPLE';const early=d.status==='EARLY REJECTED'||!!h?.verified_fast40?.length||rules.some(e=>{const k=e.dataset.key;if(!/hold_seconds|first_sell|fast_sell/.test(k))return false;const v=h?.[k],l=Number(e.value);return Number.isFinite(v)&&(e.dataset.bound==='min'?v<l:v>l);});const score=total?Math.min(perfect?100:99,Math.round(100*earned/total)):0;
 return {d,h,score,known,total,issues,perfect,early};
 }).sort((a,b)=>Number(b.perfect)-Number(a.perfect)||b.score-a.score||Number(a.early)-Number(b.early)||b.known-a.known);
 document.getElementById("closestBtn435").textContent="Closest Wallets ("+Math.min(10,rows.length)+")";
 renderComplete434(rows.filter(r=>r.perfect&&r.h.analysis_status==='sample_only'&&r.h.profit_status==='sample_only'&&r.h.dev_status==='clear'));
 root.replaceChildren();const stamp=resultMeta52(root,rows.slice(0,10),"closest52");document.getElementById("resultsStamp52").textContent="Both lists recalculated: "+stamp+" (cached data; no new Helius analysis)";const summary=document.createElement('p');summary.textContent=`Perfect: ${rows.filter(r=>r.perfect).length} | Non-Dev candidates: ${rows.length} | Top 10`;root.append(summary);
 for(const r of rows.slice(0,10)){const box=document.createElement('details');box.style.cssText='margin:8px 0;padding:8px;border:1px solid #53606a;border-radius:6px';const title=document.createElement('summary');title.textContent=(r.perfect?'🟢 Perfect Match (sample)':r.early?'🔴 Hold filter failed / early rejected — review only':r.d.status==='REJECTED'?'🟡 Near Match':'🟠 Watchlist — unverified')+' | '+r.score+'% | '+r.d.w.address.slice(0,8);box.append(title);const addr=document.createElement('p');addr.textContent=r.d.w.address;box.append(addr);const date=document.createElement("p");date.textContent="Last Helius analysis: "+resultDate52(r.d.w);box.append(date);const link=document.createElement('a');link.href='https://gmgn.ai/sol/address/'+encodeURIComponent(r.d.w.address);link.target='_blank';link.rel='noopener';link.textContent='Open GMGN';box.append(link);const copy=document.createElement('button');copy.className='btn btn-ghost';copy.textContent='Copy address';copy.onclick=async()=>{try{await navigator.clipboard.writeText(r.d.w.address);copy.textContent='Copied';}catch{copy.textContent='Select address above to copy';}};box.append(copy);const pre=document.createElement('pre');pre.style.cssText='white-space:pre-wrap;overflow-wrap:anywhere;font-size:12px';pre.textContent='Evidence coverage (weighted): '+(r.total?Math.round(100*r.known/r.total):0)+'%\n'+[...r.issues,...r.d.reasons,...Object.entries(r.h?.profit_quote_samples||{}).map(([k,v])=>k+' diagnostic: '+JSON.stringify(v))].join('\n');box.append(pre);root.append(box);}
 if(!rows.length)root.append('No verified Non-Dev candidates in current queue.');
}
function renderComplete434(rows){
 const btn=document.getElementById('completeBtn434'),root=document.getElementById('completeList434');
 btn.textContent='Complete Wallets ('+rows.length+')';btn.classList.toggle('has-complete',rows.length>0);
 root.replaceChildren();resultMeta52(root,rows,'complete52');if(!rows.length){root.append('No complete wallets yet.');return;}
 for(const r of rows){const box=document.createElement('div');box.style.cssText='margin:8px 0;padding:8px;border:1px solid #20d99a;border-radius:6px';const addr=document.createElement('p');addr.textContent=r.d.w.address;box.append(addr);const date=document.createElement("p");date.textContent="Last Helius analysis: "+resultDate52(r.d.w);box.append(date);const a=document.createElement('a');a.href='https://gmgn.ai/sol/address/'+encodeURIComponent(r.d.w.address);a.target='_blank';a.rel='noopener';a.textContent='Open GMGN';box.append(a);const b=document.createElement('button');b.type='button';b.className='btn btn-ghost';b.textContent='Copy address';b.onclick=async()=>{try{await navigator.clipboard.writeText(r.d.w.address);b.textContent='Copied';}catch{b.textContent='Select address above to copy';}};box.append(b);root.append(box);}
}
function applyFilters() {
  normalizeNumericInputs();
  const g=id=>document.getElementById(id)?.value.trim()||'';
  const num=id=>{const v=parseFloat(g(id).replace(/[$,%\s]/g,''));return isNaN(v)?null:v;};
  const search=g('fSearch').toLowerCase(), tagV=g('fTag');
  const pnlMin=num('fPnlMin'),pnlMax=num('fPnlMax'),wrMin=num('fWrMin'),wrMax=num('fWrMax');
  const holdMin=num('fHoldMin'),holdMax=num('fHoldMax'),tradesMin=num('fTradesMin'),tradesMax=num('fTradesMax');

  const rules=[...document.querySelectorAll('.v2filter')].filter(e=>e.value!=='' && Number.isFinite(Number(e.value)));
  rejected=[]; filtered=wallets.filter(w=>{
    if(w.source==='dedge')return false;
    const reject=r=>{rejected.push([w.address,r]);return false;};
    for(const e of rules){
      let v=w._periods?.[e.dataset.period]?.[e.dataset.key];
      if(v==null || !Number.isFinite(v)) return reject(`${e.dataset.period} ${e.dataset.key}: unavailable`);
      if(e.dataset.key==='winrate') v*=100;
      if(e.dataset.bound==='Min'?v<Number(e.value):v>Number(e.value)) return reject(`${e.dataset.period} ${e.dataset.key}: outside ${e.dataset.bound} ${e.value}`);
    }
    for(const [v,lo,hi] of [[w.pnl,pnlMin,pnlMax],[w.winrate,wrMin,wrMax],[w.holdMins,holdMin,holdMax],[w.trades,tradesMin,tradesMax]]) if((lo!==null||hi!==null)&&!Number.isFinite(v)) return reject("Main filter: unavailable");
    if(search&&!w.address.toLowerCase().includes(search)&&!(w.label||'').toLowerCase().includes(search)) return false;
    if(tagV&&w.tag!==tagV) return false;
    if(pnlMin!==null&&w.pnl<pnlMin)         return reject("Main filter: pnlMin");
    if(pnlMax!==null&&w.pnl>pnlMax)         return reject("Main filter: pnlMax");
    if(wrMin!==null&&w.winrate*100<wrMin)    return reject("Main filter: wrMin");
    if(wrMax!==null&&w.winrate*100>wrMax)    return reject("Main filter: wrMax");
    if(holdMin!==null&&w.holdMins<holdMin)   return reject("Main filter: holdMin");
    if(holdMax!==null&&w.holdMins>holdMax)   return reject("Main filter: holdMax");
    if(tradesMin!==null&&w.trades<tradesMin) return reject("Main filter: tradesMin");
    if(tradesMax!==null&&w.trades>tradesMax) return reject("Main filter: tradesMax");
    return true;
  });

  filtered=filtered.filter(w=>{const reason=qualityReason(w);if(reason)rejected.push([w.address,reason]);return !reason;});
  const external36=document.getElementById('dedgeEnable36')?.checked;
  if(external36){const seen36=new Set(filtered.map(w=>w.address));for(const w of wallets){if(w.source==='dedge'&&!seen36.has(w.address)&&dedgePass36(w._dedge36)&&(!search||w.address.toLowerCase().includes(search))){filtered.push(w);seen36.add(w.address);}}}
  gmgnCandidates=filtered.slice();
  const hrules=[...document.querySelectorAll('.hfilter')].filter(e=>e.value!==''&&Number.isFinite(Number(e.value)));
  hDiagnostics=[];
  filtered=filtered.filter(w=>{
    const h=freshHelius(w), violations=[], missing=[], d=creator34(w);
    if(d?.dev_status==='rejected'||d?.dev_status==='unknown'){hDiagnostics.push({w,status:d.dev_status==='rejected'?'DEV REJECTED':'DEV UNKNOWN',reasons:[d.dev_status==='rejected'?`Created tokens: ${d.dev_count}`:(d.dev_reason||'Creator check required')]});return false;}
    if(!h){hDiagnostics.push({w,status:hFailures.has(w.address)?'ERROR':'PENDING',reasons:hErrorDetails.has(w.address)?[hErrorDetails.get(w.address)]:[]});return false;}
    if(h.dev_status!=='clear'){hDiagnostics.push({w,status:h.dev_status==='rejected'?'DEV REJECTED':'DEV UNKNOWN',reasons:[h.dev_status==='rejected'?`Created tokens: ${h.dev_count}`:(h.dev_reason||'Creator check required')]});return false;}
    for(const e of hrules){const v=e.dataset.key==='swap_coverage_pct'?swapCoverage(h):h[e.dataset.key], limit=Number(e.value), label=e.parentElement.textContent.trim(), op=e.dataset.bound==='min'?'>=':'<=';
      if(!Number.isFinite(v))missing.push(`${label}: unavailable (required ${op} ${limit})`);
      else if(e.dataset.bound==='min'?v<limit:v>limit)violations.push(`${label}: ${Number(v.toFixed(3))} (required ${op} ${limit})`);
    }
    const profitActive=hrules.some(e=>e.dataset.key.startsWith('profit_'));
    if(h.early_rejected){hDiagnostics.push({w,status:'EARLY REJECTED',reasons:[`Fast sales ≤60s: ${h.fast_sell_pct_60s?.toFixed(1)}%; matched sales: ${h.matched_sells}; ${h.sample_transactions} transactions; ${h.history_pages} pages. Cached for 7 days.`]});return false;}
    if(strictReject40(h)){hDiagnostics.push({w,status:'EARLY REJECTED',reasons:[`Strict hold filter: corroborated FIFO purchase/sale under 60s. ${h.sample_transactions} transactions.`,...h.verified_fast40.map(x=>`Mint ${x.mint}; ${x.seconds}s; buy ${x.buy}; sell ${x.sell}`)]});return false;}
    const partial=h.analysis_status!=='sample_only'||(profitActive&&h.profit_status!=='sample_only');
    const status=partial||missing.length?'INSUFFICIENT':violations.length?'REJECTED':'PASS SAMPLE';
    const reasons=[...violations,...missing];
    if(h.profit_fallback_swaps!=null)reasons.push(`Corroborated wrapped SOL fallback swaps (unverified sample): ${h.profit_fallback_swaps}`);
    if(h.reused_raw_sample)reasons.push('Reused stored raw sample; no new history requests.');
    if(h.profit_exclusion_reasons)reasons.push('Profit exclusion reasons (distinct mints per reason): '+JSON.stringify(h.profit_exclusion_reasons));
    if(h.profit_mint_audit?.length)reasons.push('SOL excluded mint audit: '+JSON.stringify(h.profit_mint_audit));
    if(profitActive)reasons.push(`SOL profit sample: ${h.profit_status??'unknown'}; ${h.profit_tokens??0} evaluated tokens; ${h.profit_excluded_tokens??0} excluded; ${h.profit_ambiguous_swaps??0} ambiguous swaps`);
    reasons.push(`Swap coverage: ${swapCoverage(h)?.toFixed(2)??'unknown'}%; match coverage: ${Number.isFinite(h.match_coverage_pct)?h.match_coverage_pct.toFixed(2):'unknown'}%; minimum hold: ${h.min_hold_seconds??'unknown'}s`);
    if(partial)reasons.push(`Incomplete sample: ${h.unmatched_sells??'?'} unmatched sales; ${h.sample_transactions??'?'} transactions; decoded ${h.decoded_swaps??'?'}/${h.swaps??'?'} swaps`);
    hDiagnostics.push({w,status,reasons});
    return !hrules.length||(!violations.length&&!missing.length&&(!partial||document.getElementById('hPartial').checked));
  });
  renderHDiagnostics();
  renderClosest43(hrules);
  const fv=({pnl:w=>w.pnl,winrate:w=>w.winrate,holdtime:w=>w.holdMins,trades:w=>w.trades})[sortField]||(w=>w.pnl);
  filtered.sort((a,b)=>sortAsc?fv(a)-fv(b):fv(b)-fv(a));

  const parts=[pnlMin!=null?`PnL≥$${pnlMin.toLocaleString()}`:'',pnlMax!=null?`PnL≤$${pnlMax.toLocaleString()}`:'',
    wrMin!=null?`WR≥${wrMin}%`:'',wrMax!=null?`WR≤${wrMax}%`:'',holdMin!=null?`Hold≥${holdMin}m`:'',
    holdMax!=null?`Hold≤${holdMax}m`:'',tradesMin!=null?`Trades≥${tradesMin}`:'',tradesMax!=null?`Trades≤${tradesMax}`:''].filter(Boolean);
  const qcount=[...document.querySelectorAll('.qfilter')].filter(e=>e.value!=='').length+document.querySelectorAll('.qcheck:checked').length; if(qcount)parts.push(`${qcount} quality limits`);
  if(hrules.length) parts.push(`${hrules.length} Helius limits`);
  if(rules.length) parts.push(`${rules.length} multi-period limits`);
  const sum=document.getElementById('filterSummary');
  if(sum) sum.textContent=parts.length?parts.join(' · '):'No active filters';
  document.getElementById('filterDot')?.classList.toggle('on',parts.length>0);
  renderSmart();
  updateHeliusProgress();
  refreshCounts51();
}

function setSort(f) {
  if(sortField===f) sortAsc=!sortAsc; else{sortField=f;sortAsc=false;}
  const arr=sortAsc?'↑':'↓';
  const keys={pnl:'pnl',winrate:'wr',holdtime:'ht',trades:'tr'};
  ['pnl','winrate','holdtime','trades'].forEach(k=>{
    const on=k===f;
    document.getElementById('sb-'+k)?.classList.toggle('active',on);
    document.getElementById('th-'+k)?.classList.toggle('sorted',on);
    if(on){const key=keys[k];['a-','ta-'].forEach(p=>{const el=document.getElementById(p+key);if(el)el.textContent=arr;});}
  });
  applyFilters();
}

// ── Shared wallet row HTML ────────────────────────────────────
function wRowHTML(w, i, showDel) {
  const short=w.address.slice(0,5)+'…'+w.address.slice(-4);
  const hs=w.hasStats!==false;
  const pnl=w.pnl!=null?w.pnl:0;
  // winrate/hold/trades may be null if GMGN hasn't indexed this wallet
  const wrRaw=w.winrate; // null = GMGN returned null, not zero
  const wr=wrRaw!=null?Math.round(wrRaw*100):null;
  const hold=fmtHold(w.holdMins!=null?w.holdMins:0);
  const trades=w.trades!=null?w.trades:0;
  const hasWr=wr!==null, hasHold=Number.isFinite(w.holdMins)&&w.holdMins>=0, hasTrades=w.trades!=null;
  const pnlStr=hs&&w.pnl!=null?(pnl>=0?'+$':'-$')+Math.abs(pnl).toLocaleString('en',{maximumFractionDigits:0}):'—';
  const pnlCls=pnl>=0?'pnl-p':'pnl-n';
  const wrCol=wr!=null?(wr>=60?'var(--green)':wr>=45?'var(--yellow)':'var(--red)'):'var(--dim)';
  const wrFill=wr!=null?(wr>=60?'#14f195':wr>=45?'#ffd166':'#f05c5c'):'#3d4f63';
  const tagEl=w.tag?`<span class="tag t-${w.tag}">${w.tag}</span>`:`<span style="color:var(--dim);font-size:10px">—</span>`;
  const statsEl=w.hasStats===undefined
    ? `<span style="font-family:var(--mono);font-size:11px;color:var(--muted)">${fmtDate(w.lastActive)}</span>`
    : w.hasStats
      ? `<span style="font-size:10px;color:var(--green);font-family:var(--mono)">✓ full</span>`
      : `<span style="font-size:10px;color:var(--dim);font-family:var(--mono)">addr only</span>`;
  return `
    <div class="td td-num">${i+1}</div>
    <div class="td w-info">
      <span class="w-addr" onclick="cp('${w.address}')" title="Click to copy">${short}</span>
      <div class="w-meta"><span class="src-badge src-${w.source||'gmgn'}">${w.source||'gmgn'}</span>${w.label?`<span class="w-lbl">${esc(w.label)}</span>`:''}</div>
    </div>
    <div class="td">${tagEl}</div>
    <div class="td"><span class="${hs?pnlCls:''}" style="${!hs?'color:var(--dim)':''}">${pnlStr}</span></div>
    <div class="td wr-wrap">${hs&&hasWr?`<span class="wr-pct" style="color:${wrCol}">${wr}%</span><div class="wr-bar"><div class="wr-fill" style="width:${wr}%;background:${wrFill}"></div></div>`:`<span style="color:var(--dim);font-family:var(--mono);font-size:11px">—</span>`}</div>
    <div class="td hold-wrap"><span class="hold-v">${hs&&hasHold?hold.v:'—'}</span><span class="hold-u">${hs&&hasHold?hold.u:''}</span>${heliusLabel(w)}</div>
    <div class="td"><span class="trd">${hs&&hasTrades?trades.toLocaleString():'—'}</span></div>
    <div class="td">${statsEl}</div>
    <div class="td acts">
      <a class="btn-view" href="https://gmgn.ai/sol/address/${w.address}" target="_blank">GMGN ↗</a>
      ${showDel?`<button class="btn-del" onclick="removeWallet('${w.id||w.address}')">✕</button>`:''}
    </div>`;
}

// ── Render: smart ─────────────────────────────────────────────
function renderSmart() {
  const tbody=document.getElementById('tableBody'), empty=document.getElementById('emptyMsg');
  updateStats();
  document.getElementById('cBadge').textContent=`${filtered.length} wallet${filtered.length!==1?'s':''}`;
  if(!filtered.length){
    tbody.innerHTML=''; empty.style.display='block';
    empty.innerHTML=scraping
      ?'<div class="empty-icon" style="animation:pulse 1.2s infinite">◎</div><div class="empty-text">Discovering wallets…</div>'
      :'<div class="empty-icon">◎</div><div class="empty-text">No wallets yet.<br>Hit <b style="color:var(--green)">▶ Auto-Discover (GMGN + dEdge)</b> to start.</div>';
    return;
  }
  empty.style.display='none';
  const frag=document.createDocumentFragment();
  filtered.forEach((w,i)=>{const el=document.createElement('div');el.className='wrow col-sm';el.innerHTML=wRowHTML(w,i,true);frag.appendChild(el);});
  tbody.innerHTML=''; tbody.appendChild(frag);
}

// ── Render: trending ─────────────────────────────────────────
function renderTrending() {
  const tbody=document.getElementById('trendingBody'), empty=document.getElementById('trendingEmpty');
  const search=(document.getElementById('tSearch')?.value||'').toLowerCase();
  const list=trending.filter(w=>!search||w.address.toLowerCase().includes(search));
  document.getElementById('tBadge').textContent=list.length;
  if(!list.length){tbody.innerHTML='';empty.style.display='block';return;}
  empty.style.display='none';
  const frag=document.createDocumentFragment();
  list.slice(0,500).forEach((w,i)=>{
    const el=document.createElement('div');el.className='wrow col-tr';
    const short=w.address.slice(0,5)+'…'+w.address.slice(-4);
    const tokShort=w.tokenCa?w.tokenCa.slice(0,8)+'…':'—';
    const tagStr=w.tags?.length
      ?w.tags.map(t=>`<span style="font-size:10px;color:var(--muted);background:var(--surf2);border:1px solid var(--border);border-radius:3px;padding:1px 5px;margin-right:3px">${esc(t)}</span>`).join('')
      :`<span style="color:var(--dim);font-size:10px">—</span>`;
    el.innerHTML=`
      <div class="td td-num">${i+1}</div>
      <div class="td w-info">
        <span class="w-addr" onclick="cp('${w.address}')" title="Click to copy">${short}</span>
        <div class="w-meta"><span class="src-badge src-trending">trending</span></div>
      </div>
      <div class="td" style="font-family:var(--mono);font-size:11px;color:var(--blue)" title="${w.tokenCa}">${tokShort}</div>
      <div class="td">${tagStr}</div>
      <div class="td acts">
        <a class="btn-view" href="https://gmgn.ai/sol/address/${w.address}" target="_blank">GMGN ↗</a>
        <button class="btn-del" onclick="removeTrending('${w.address}')">✕</button>
      </div>`;
    frag.appendChild(el);
  });
  tbody.innerHTML='';tbody.appendChild(frag);
}

// ── Render: CA ───────────────────────────────────────────────
function renderCA() {
  const tbody=document.getElementById('caBody'), empty=document.getElementById('caEmpty');
  const search=(document.getElementById('caSearch')?.value||'').toLowerCase();
  const tagV=document.getElementById('caTagF')?.value||'';
  const statsF=document.getElementById('caStatsF')?.value||'';
  const list=caWallets.filter(w=>{
    if(search&&!w.address.toLowerCase().includes(search)) return false;
    if(tagV&&w.tag!==tagV) return false;
    if(statsF==='yes'&&!w.hasStats) return false;
    if(statsF==='no'&&w.hasStats)  return false;
    return true;
  });
  document.getElementById('caBadge').textContent=list.length;
  if(!list.length){tbody.innerHTML='';empty.style.display='block';return;}
  empty.style.display='none';
  const frag=document.createDocumentFragment();
  list.forEach((w,i)=>{const el=document.createElement('div');el.className='wrow col-sm';el.innerHTML=wRowHTML(w,i,false);frag.appendChild(el);});
  tbody.innerHTML='';tbody.appendChild(frag);
}

// ── Stats (smart money only) ──────────────────────────────────
function updateStats() {
  const list=filtered;
  document.getElementById('s-count').textContent=wallets.length;
  if(!list.length){['s-wr','s-pnl','s-hold','s-prof','s-shown'].forEach(id=>document.getElementById(id).textContent='—');return;}
  const avgWr=list.reduce((a,w)=>a+w.winrate,0)/list.length;
  const total=list.reduce((a,w)=>a+w.pnl,0);
  const knownH=list.filter(w=>Number.isFinite(w.holdMins));
  const avgH=knownH.length?knownH.reduce((a,w)=>a+w.holdMins,0)/knownH.length:null;
  const prof=list.filter(w=>w.pnl>0).length;
  document.getElementById('s-wr').textContent=Math.round(avgWr*100)+'%';
  const pe=document.getElementById('s-pnl');
  pe.textContent=(total>=0?'+$':'-$')+Math.abs(total).toLocaleString('en',{maximumFractionDigits:0});
  pe.className='stat-val '+(total>=0?'cv-green':'cv-red');
  const h=fmtHold(avgH);
  document.getElementById('s-hold').textContent=h.v+' '+h.u;
  document.getElementById('s-prof').textContent=prof+' / '+list.length;
  document.getElementById('s-shown').textContent=filtered.length+' / '+wallets.length;
}

// ── Utils ─────────────────────────────────────────────────────
function removeWallet(id)     {wallets=wallets.filter(w=>(w.id||w.address)!==id);save();applyFilters();badges();toast('Removed');}
function removeTrending(addr) {trending=trending.filter(w=>w.address!==addr);saveTrending();renderTrending();badges();toast('Removed');}
function clearAll()           {if(!confirm(`Remove all ${wallets.length} smart money wallets?`))return;wallets=[];save();applyFilters();badges();toast('Cleared');}
function fmtHold(m) {
  if(!Number.isFinite(m)||m<0)return{v:'—',u:''};
  if(m<1)return{v:(m*60).toFixed(1)+'s',u:'seconds'};
  if(m<60)  return{v:Number(m.toFixed(2))+'m',u:'minutes'};
  if(m<1440)return{v:(m/60).toFixed(1)+'h',u:'hours'};
  return         {v:(m/1440).toFixed(1)+'d',u:'days'};
}
function fmtDate(ts){const d=(Date.now()-ts)/86400000;if(d<1)return'today';if(d<2)return'1d ago';return Math.floor(d)+'d ago';}
function esc(s){return s.replace(/[<>&"]/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;'}[c]));}
function cp(addr){navigator.clipboard.writeText(addr).catch(()=>{});toast('Copied '+addr.slice(0,8)+'…');}


function swapCoverage(h){return Number.isFinite(h.swaps)&&h.swaps>0&&Number.isFinite(h.decoded_swaps)&&h.decoded_swaps>=0&&h.decoded_swaps<=h.swaps?100*h.decoded_swaps/h.swaps:null;}
function creator34(w){const d=w._dev34||w._helius;return d&&d.dev_status&&(d.dev_status==='unknown'||Date.now()-Number(d.dev_checked_at)*1000<86400000)?d:null;}
function freshHelius(w){const h=w._helius,d=creator34(w);return h?.version===28&&Date.now()-w._heliusAt<7*86400000?{...h,dev_status:d?.dev_status||'unknown',dev_count:d?.dev_count,dev_reason:d?.dev_reason}:null;}
function pending34(w){return creator34(w)?.dev_status!=='rejected'&&(!freshHelius(w)||creator34(w)?.dev_status!=='clear');}
function heliusLabel(w){
 const h=freshHelius(w); if(!h)return '';
 const avg=Number.isFinite(h.avg_hold_seconds)?fmtHold(h.avg_hold_seconds/60).v:'—';
 const med=Number.isFinite(h.median_hold_seconds)?fmtHold(h.median_hold_seconds/60).v:'—';
 return `<span style="font-size:10px;color:var(--blue)">H: ${avg} avg / ${med} med</span><span style="font-size:10px;color:var(--blue)">SOL sample WR ${h.profit_win_rate?.toFixed(1)??'—'}% · PnL ${h.profit_pnl_sol?.toFixed(4)??'—'} SOL · ROI ${h.profit_roi_pct?.toFixed(1)??'—'}% · ${h.profit_tokens??0} tokens · ${h.profit_status??'unknown'}</span><span style="font-size:9px;color:var(--muted)">${h.analysis_status==='sample_only'?'Complete matched sample':'Partial sample'} · ${Number(h.matched_sells)||0} matched · ${Number.isFinite(h.match_coverage_pct)?h.match_coverage_pct.toFixed(1)+'% coverage':'unknown coverage'} · first sell min ${h.min_first_sell_seconds??'—'}s · early ${h.early_first_sell_pct?.toFixed(1)??'—'}% · min ${h.min_hold_seconds??'—'}s</span>`;
}
let stopHelius=false;
const hFailures=new Set();
const hErrorDetails=new Map();
// Ranking is a heuristic, not a verified win rate. Missing data earns no points.
function candidateScore(w){
 const clamp=x=>Math.max(0,Math.min(1,x)); let score=0;
 for(const [p,weight,target] of [['1d',5,100],['7d',10,500],['30d',15,1000]]){
  const d=w._periods?.[p]||{};
  if(Number.isFinite(d.winrate))score+=weight*clamp(d.winrate);
  if(Number.isFinite(d.pnl))score+=weight/3*clamp(d.pnl/target);
 }
 const d=w._periods?.['7d']||{};
 if(Number.isFinite(d.holdMins))score+=50*clamp(d.holdMins/5);
 if(Number.isFinite(d.trades))score+=10*clamp(d.trades/20);
 return Math.round(score*10)/10;
}
function candidateLimit(){return Math.max(1,Math.min(200,Math.floor(Number(document.getElementById('hMaxCandidates')?.value)||30)));}
function candidateQueue(){return gmgnCandidates.filter(w=>pending34(w)).sort((a,b)=>candidateScore(b)-candidateScore(a)||a.address.localeCompare(b.address)).slice(0,candidateLimit());}
function strictReject40(h){return !!h?.verified_fast40?.length && [...document.querySelectorAll('.hfilter')].some(e=>e.dataset.key==='min_hold_seconds'&&e.value!==''&&Number(e.value)>=60);}
function updateHeliusProgress(){
 const c=gmgnCandidates, checked=c.filter(w=>creator34(w)?.dev_status==='clear'&&freshHelius(w)), pending=c.filter(pending34).length, incomplete=checked.filter(w=>freshHelius(w).analysis_status==='insufficient_data'&&!strictReject40(freshHelius(w))).length;
 const passed=checked.filter(w=>filtered.includes(w)&&freshHelius(w).analysis_status==='sample_only').length;
 const partialPassed=checked.filter(w=>filtered.includes(w)&&freshHelius(w).analysis_status!=='sample_only').length;
 const shortlist=document.getElementById("hShortlist"); const q=candidateQueue(); if(shortlist)shortlist.textContent=`Stored wallets: ${wallets.length} | GMGN + dEdge eligible: ${c.length} | Next run: ${q.length} | Deferred: ${Math.max(0,pending-q.length)} | Quality scores: ${q.length?q.map(w=>candidateScore(w)).join(", "):"—"} / 100`;
 const el=document.getElementById('hProgress');
 if(el)el.textContent=`Candidates: ${c.length} | DEV: ${c.filter(w=>creator34(w)?.dev_status==='rejected').length} | Non-Dev (GMGN): ${c.filter(w=>creator34(w)?.dev_status==='clear').length} | DEV Unknown: ${c.filter(w=>creator34(w)?.dev_status==='unknown').length} | DEV untested: ${c.filter(w=>!creator34(w)).length} | Checked: ${checked.length} | Pending: ${pending} | Early rejected: ${checked.filter(w=>freshHelius(w).early_rejected||strictReject40(freshHelius(w))).length} | Incomplete: ${incomplete} | Failed: ${c.filter(w=>hFailures.has(w.address)&&!freshHelius(w)).length} | Complete shown: ${passed} | Partial shown: ${partialPassed} | Hidden: ${checked.length-passed-partialPassed}`;
}
async function updateHeliusUsage(){
 try{const r=await fetch(PROXY+'/api/helius/usage'); if(!r.ok)return;const u=await r.json();document.getElementById('hUsage').textContent=`V42 API requests: ${u.analysis_requests_total} total / ${u.analysis_requests_24h} last 24h (not credits). Check Helius dashboard for actual credits.`;}catch(e){}
}

const settingsKey22='solscope.filters.v22', runKey22='solscope.run.v23';
const fields22='#filterPanel input:not([type=button]),#filterPanel select,.tfilter,#t18sniper,#t18bot,#t18creator,#t24auto,#t24limit,#dedgeEnable36,#deWr38,#deHold38';
function controls22(){return [...document.querySelectorAll(fields22)].filter(e=>e.id||e.dataset.key||e.classList.contains('qcheck'));}
function key22(e){return e.id||[e.classList.contains('v2filter')?'v2':e.classList.contains('hfilter')?'h':e.classList.contains('qfilter')?'q':'check',e.dataset.period||'',e.dataset.key||e.dataset.tag||e.outerHTML,e.dataset.bound||''].join(':');}
function saveFilters22(){try{localStorage.setItem(settingsKey22,JSON.stringify(Object.fromEntries(controls22().map(e=>[key22(e),e.type==='checkbox'?e.checked:e.value]))));}catch(e){}}
function restoreDefaults(){
 resetFilters();
 const v={'1d:trades':1,'7d:pnl':250,'7d:winrate':60,'7d:trades':20,'30d:pnl':500,'30d:winrate':65,'30d:trades':50};
 const h={profit_win_rate:70,profit_pnl_sol:0.1,profit_roi_pct:10,profit_winning_tokens:10,profit_loss_pct:30,profit_deep_loss_pct:10,profit_coverage_pct:100,profit_tokens:20,avg_hold_seconds:60,median_hold_seconds:60,fast_sell_pct_60s:0,matched_sells:20,min_hold_seconds:60,early_first_sell_pct:0,min_first_sell_seconds:60};
 document.querySelectorAll('.v2filter').forEach(e=>{if(e.dataset.bound==='Min')e.value=v[e.dataset.period+':'+e.dataset.key]??'';});
 document.querySelectorAll('.hfilter').forEach(e=>{if(e.dataset.key!=='avg_hold_seconds'||e.dataset.bound==='min')e.value=h[e.dataset.key]??'';});
 document.querySelectorAll('.qcheck').forEach(e=>e.checked=true);
 document.getElementById('hMaxCandidates').value=5;document.getElementById('hAttempts').value=10;document.getElementById('hAutoNext').checked=true;
 applyFilters();saveFilters22();
}
function loadFilters22(){let data;try{data=JSON.parse(localStorage.getItem(settingsKey22));}catch(e){} if(!data){restoreDefaults();return;}for(const e of controls22()){const k=key22(e);if(Object.hasOwn(data,k)){if(e.type==='checkbox')e.checked=!!data[k];else e.value=data[k];}}}
function saveRun22(v){try{localStorage.setItem(runKey22,JSON.stringify(v));}catch(e){}}
function clearRun22(){try{localStorage.removeItem(runKey22);}catch(e){}}
function readRun22(){try{return JSON.parse(localStorage.getItem(runKey22));}catch(e){return null;}}
for(const event of ['input','change'])document.addEventListener(event,e=>{if(e.target.matches(fields22))saveFilters22();});
async function wait22(until,status){while(!stopHelius&&Date.now()<until){status.textContent=`Helius HTTP 429; retry in ${Math.ceil((until-Date.now())/1000)}s`;await sleep(500);}}

async function analyzeFiltered(resume=false){
 const btn=document.getElementById('hAnalyze'), status=document.getElementById('wfStatus4');
 if(btn.disabled)return;
 status.textContent='Preparing analysis…'; document.getElementById('pass50c').textContent='Running…';
 applyFilters();
 const auto=document.getElementById('hAutoNext').checked;
 const target=candidateLimit(), budget=auto?Math.max(target,Math.min(200,Math.floor(Number(document.getElementById('hAttempts').value)||10))):target;
 const queue=gmgnCandidates.filter(w=>pending34(w)).sort((a,b)=>candidateScore(b)-candidateScore(a)||a.address.localeCompare(b.address)).slice(0,budget);
 if(!queue.length){status.textContent=`No pending candidates. Stored: ${wallets.length}; GMGN + dEdge eligible: ${gmgnCandidates.length}. Check filters or cached results.`; heliusCounts50(0);return;}
 btn.disabled=true; stopHelius=false; let done=0, failed=0, early=0;
 const previous=resume?readRun22():null; let retries=0; saveRun22({until:previous?.until||0,retries});
 
 try{for(const w of queue){
 retries=0;
 if(stopHelius||done-early+failed>=target)break;
 while(!stopHelius){
 status.textContent=`Analyzing ${done+failed+1}/${queue.length}`;
 try{
 const controller=new AbortController();const timeout=setTimeout(()=>controller.abort(),300000);let r;try{r=await fetch(PROXY+'/api/helius/analyze?addr='+encodeURIComponent(w.address)+(Array.from(document.querySelectorAll('.hfilter')).some(e=>e.dataset.key==='min_hold_seconds'&&e.value!==''&&Number(e.value)>=60)?'&strict60=1':''),{signal:controller.signal});}finally{clearTimeout(timeout);}
 let h;try{h=await r.json();}catch(e){throw Error(`Server HTTP ${r.status}: non-JSON response`);}
 if(r.status===429){
 const seconds=Math.max(1,Math.min(86400,Number(h.retry_after)||60));
 const until=Date.now()+seconds*1000;
 if(++retries>3 || seconds>120){failed++;hFailures.add(w.address);hErrorDetails.set(w.address,`HTTP 429; saved pages: ${h.saved_pages??'unknown'}`);log('[Helius] '+w.address+' HTTP 429; deferred, saved pages: '+(h.saved_pages??'unknown'),'err');applyFilters();updateHeliusUsage();retries=0;break;} status.textContent='HTTP 429; retry '+retries+'/3';await wait22(until,status);
 continue;
 }
 if(!r.ok||h.error||h.version!==28)throw Error((h.error||`Server HTTP ${r.status}: unexpected response`)+(h.saved_pages!=null?`; saved pages: ${h.saved_pages}`:''));
 retries=0;saveRun22({until:0,retries});w._dev34={dev_status:h.dev_status,dev_count:h.dev_count,dev_reason:h.dev_reason,dev_checked_at:h.dev_checked_at};w._helius=h;w._heliusAt=Number(h.analyzed_at)*1000||Date.now();hFailures.delete(w.address);hErrorDetails.delete(w.address);done++;if(h.early_rejected||strictReject40(h)||h.dev_status==='rejected')early++;save();applyFilters();updateHeliusUsage();
 }catch(e){failed++;hFailures.add(w.address);hErrorDetails.set(w.address,e.name==='AbortError'?'Browser request timeout (300s)':e.message);log('[Helius] '+w.address.slice(0,8)+' '+e.message,'err');applyFilters();updateHeliusUsage();}
 break;
 }
 await sleep(350);
 }status.textContent=`${stopHelius?'Stopped':'Finished'} — Done: ${done}, early rejected: ${early}, failed: ${failed}.`;
 }catch(e){status.textContent='Analysis error: '+e.message;log('[Helius] '+e.message,'err');}finally{clearRun22();btn.disabled=false;updateHeliusProgress();applyFilters();heliusCounts50(done);}
}


let stopT18=false;
function t18fresh(w){return w._t18 && Date.now()-w._t18.at<86400000;}
function t18parse(raw){
 const periods={}; for(const p of ['1d','7d','30d']){const d=parsePeriodData(raw,p); if(p==='7d'){d.winrate=validWR59(raw.winrate_7d??raw.winrate);const h=knownNumber(raw.avg_holding_peroid);if(d.holdMins===null&&h!==null)d.holdMins=h/60;} periods[p]=d;}
 const d=periods['7d'], r7=knownNumber(raw.pnl_7d),r30=knownNumber(raw.pnl_30d);
 return {at:Date.now(),periods,p7:d.pnl,p30:periods['30d'].pnl,r7:r7===null?null:r7*100,r30:r30===null?null:r30*100,bmin:d.buys,bmax:d.buys,tmax:d.trades,ratio:d.buys>0&&d.sells!==null?d.sells/d.buys:null,last:knownNumber(raw.last_active_timestamp),tags:Array.isArray(raw.tags)?raw.tags.filter(x=>typeof x==='string'):[]};
}
function t18selected(){normalizeNumericInputs();return [...new Map(trending.map(w=>[w.address,w])).values()].filter(w=>{if(!t18fresh(w))return false;const d=w._t18;const tags=[...(w.tags||[]),...d.tags].join(' ').toLowerCase();for(const [k,re] of [['sniper',/sniper/],['bot',/bot/],['creator',/creator|dev_token|developer/]])if(document.getElementById('t18'+k).checked&&re.test(tags))return false;for(const k of ['p7','p30','r7','r30','bmin','bmax','tmax','ratio','age']){const v=document.getElementById('t18'+k).value.trim();if(!v)continue;const n=Number(v),x=k==='age'?(d.last>0?(Date.now()/1000-d.last)/3600:null):d[k];if(!Number.isFinite(n)||!Number.isFinite(x)||(['bmax','tmax','ratio','age'].includes(k)?x>n:x<n))return false;}return true;});}
function previewT18(){document.getElementById('t18preview').textContent=`Fresh profiles: ${trending.filter(t18fresh).length} / ${trending.length} | Selected: ${t18selected().length}`;}
let t24running=false;
function merge25(old, fresh){return {...old,...fresh};}
let profileRequests56=0;let profileRun63=[];
async function scanT18(overrideLimit=null,pendingOnly=false){
 profileRequests56=0;
 const btn=document.getElementById('t18scan'),status=document.getElementById('t18status');if(btn.disabled)return false;btn.disabled=true;stopT18=false;let done=0,failed=0,requests=0;
 const limit=Math.max(1,Math.min(200,Math.floor(overrideLimit??(Number(document.getElementById('t24limit').value)||30))));
 const existing=new Map(wallets.map(w=>[w.address,w]));
 const queue=[...new Map(trending.map(w=>[w.address,w])).values()].filter(w=>(!pendingOnly||(!existing.has(w.address)&&!profileDone63(w)))&&!(w._t24retry>Date.now())&&!(w._v25at>Date.now()-86400000)).sort((a,b)=>Number(existing.has(a.address))-Number(existing.has(b.address))||priority58(b)-priority58(a)||(b.addedAt||0)-(a.addedAt||0)).slice(0,limit);
 let cursor=0,halt=false,finished=0;const started=Date.now();
 async function worker(){while(!stopT18&&!halt&&cursor<queue.length){const w=queue[cursor++];profileRun63.push(w.address);const prior=existing.get(w.address);let profile=JSON.parse(JSON.stringify(w._t18||{periods:{},tags:[]}));let ok=0;
 for(const p of ['1d','7d','30d']){if(stopT18||halt)break;try{requests++;profileRequests56=requests;const j=await pf(`https://gmgn.ai/defi/quotation/v1/smartmoney/sol/walletNew/${encodeURIComponent(w.address)}?period=${p}`);if(j.code!==0||!j.data||typeof j.data!=='object')throw Error('Missing profile');const raw=j.data;const returned=raw.wallet_address??raw.address??null;if(returned&&returned!==w.address)throw Error('Profile address mismatch');const d=parsePeriodData(raw,p);d.winrate=validWR59(raw[`winrate_${p}`]??raw.winrate);const h=knownNumber(raw.avg_holding_peroid);if(d.holdMins===null&&h!==null)d.holdMins=h/60;profile.periods[p]=merge25(merge25(prior?._periods?.[p],profile.periods[p]),d);if(p==='7d'){const t=t18parse(raw);for(const k of ['p7','p30','r7','r30','bmin','bmax','tmax','ratio','last'])if(t[k]!=null)profile[k]=t[k];}profile.tags=[...new Set([...(profile.tags||[]),...(Array.isArray(raw.tags)?raw.tags.filter(x=>typeof x==='string'):[])])];ok++;}catch(e){failed++;if(/429|403|rate.limit/i.test(e.message)||pendingOnly){w._t24retry=Date.now()+3600000;saveTrending();status.textContent='GMGN profile request failed; paused for manual retry: '+e.message;halt=true;break;}}await sleep(650);}
 if(ok===3){profile.at=Date.now();w._t18=profile;if(prior){prior._periods=profile.periods;const d=profile.periods[smartPeriod]||{};for(const k of ['pnl','winrate','holdMins','trades'])prior[k]=d[k]??null;captureTags(prior,{tags:profile.tags});}done++;}if(ok===3)w._v25at=Date.now();else w._t24retry=Date.now()+3600000;const storedT63=saveTrending(),storedM63=save();if(!storedT63||!storedM63)halt=true;finished++;profileLiveText57=`Batch: ${finished}/${queue.length} | Complete: ${done} | Requests: ${requests} | Errors: ${failed} | Batch ETA: ${Math.ceil((Date.now()-started)/1000/finished*(queue.length-finished))}s`;paintProfile57();status.textContent=`Profiles ${done}/${queue.length}; requests ${requests}; errors ${failed}`;}}
 try{await Promise.all(Array.from({length:pendingOnly?3:1},()=>worker()));
 applyFilters();status.textContent=`Batch finished: ${done} profiles; ${requests} GMGN requests; ${failed} errors`;return !stopT18&&!halt;}finally{btn.disabled=false;previewT18();renderTrending();}}
async function runT24(){if(t24running||document.getElementById('t18scan').disabled||document.getElementById('hAnalyze').disabled)return;t24running=true;try{const ok=await scanT18();if(!ok)return;const added=promoteT18(false);log(`[Trending pipeline] ${added} profiles added; ${gmgnCandidates.length} GMGN eligible`,'inf');await analyzeFiltered();}finally{t24running=false;}}

function promoteT18(manual=true){const selected=t18selected();if(!selected.length){if(manual)toast('No selected profiles');return 0;}let added=0;for(const t of selected){if(wallets.some(w=>w.address===t.address))continue;const d=t._t18.periods[smartPeriod]||{};const w=mkWallet(t.address,d.pnl,d.winrate,d.holdMins,d.trades,'trending',t._t18.periods);captureTags(w,{tags:[...(t.tags||[]),...t._t18.tags]});w.lastActive=t._t18.last===null?null:t._t18.last*1000;wallets.push(w);added++;}save();applyFilters();badges();if(manual){switchTab('smart');toast(`${added} new candidates; review Smart Money filters before Helius`);}return added;}

async function offline31(){
 const btn=document.getElementById('hAnalyze'), status=document.getElementById('hStatus');
 if(btn.disabled||scraping)return; btn.disabled=true; stopHelius=false;
 const ob=document.getElementById('offlineBtn45'), os=document.getElementById('offlineStatus45'), stop=document.getElementById('offlineStop45');ob.disabled=true;stop.hidden=false;os.textContent='Loading stored samples…';
 let done=0,missing=0,failed=0; let queue=[];
 try{const r=await fetch(PROXY+'/api/helius/stored-addresses');if(!r.ok)throw Error('Stored index unavailable');const j=await r.json();const addresses=new Set(j.addresses);queue=wallets.filter(w=>addresses.has(w.address));for(const w of queue){if(stopHelius)break;
 os.textContent=status.textContent=`Offline: ${done+missing+failed}/${queue.length}`;
 try{const r=await fetch(PROXY+'/api/helius/analyze?offline=1&addr='+encodeURIComponent(w.address));
 if(r.status===404){missing++;continue;} const h=await r.json();
 if(!r.ok||h.version!==28)throw Error(h.error||'Unexpected engine version');
 w._helius=h;w._heliusAt=Number(h.analyzed_at)*1000||Date.now();hFailures.delete(w.address);hErrorDetails.delete(w.address);done++;save();
 }catch(e){failed++;hFailures.add(w.address);hErrorDetails.set(w.address,e.message);}
 } }catch(e){failed++;}finally{btn.disabled=false;applyFilters();updateHeliusUsage();ob.disabled=false;stop.hidden=true;os.textContent=status.textContent=`Offline ${stopHelius?'stopped':'finished'}: ${done} analyzed, ${missing} no stored sample, ${failed} errors. No new Helius history requests.`;}
}

async function scanDev34(){
 const btn=document.getElementById('hAnalyze'), scan=document.getElementById('devScan34'), status=document.getElementById('wfStatus3');
 if(btn.disabled)return; document.getElementById("pass50b").textContent="Running…"; applyFilters();const queue=gmgnCandidates.filter(w=>!['clear','rejected'].includes(creator34(w)?.dev_status));btn.disabled=true;scan.disabled=true;stopHelius=false;let done=0,errors=0,paused='';
 try{for(const w of queue){if(stopHelius)break;status.textContent=`Dev scan ${done+1}/${queue.length}`;
 try{const r=await fetch(PROXY+'/debug/dev?addr='+encodeURIComponent(w.address));const d=await r.json();if(!r.ok||d.wallet!==w.address||!['clear','rejected','unknown'].includes(d.dev_status))throw Error('Invalid creator response');w._dev34=d;save();applyFilters();if(d.dev_paused){errors++;paused=`GMGN paused: wait at least ${d.retry_after}s, then press Scan Dev Wallets again.`;break;}if(d.dev_status==='unknown')errors++;done++;}catch(e){errors++;w._dev34={dev_status:'unknown',dev_reason:e.message};save();paused='Request failed; resume scan later.';break;}
 if(done<queue.length){const until=Date.now()+10500;while(!stopHelius&&Date.now()<until){status.textContent=`Dev scan ${done}/${queue.length}; next in ${Math.ceil((until-Date.now())/1000)}s`;await sleep(500);}}
 }}finally{btn.disabled=false;scan.disabled=false;applyFilters();updateHeliusUsage();status.textContent=`Dev scan ${paused?'paused':stopHelius?'stopped':'finished'}: ${done}/${queue.length}, ${errors} unknown/errors. ${paused} No Helius history requests.`; devRun51=`Checked this run: ${done}/${queue.length}`; const c=gmgnCandidates; show50('pass50b',devRun51,`Non-Dev eligible (total): ${c.filter(w=>creator34(w)?.dev_status==='clear').length}`,`Dev rejected (total): ${c.filter(w=>creator34(w)?.dev_status==='rejected').length}`,`Unknown / untested: ${c.filter(w=>!['clear','rejected'].includes(creator34(w)?.dev_status)).length}`);}
}


function dedgeNum36(x){return (typeof x==='number'||(typeof x==='string'&&x.trim()!==''))&&Number.isFinite(Number(x))?Number(x):null;}
function deLimits38(){return [Math.min(100,Math.max(70,Number(document.getElementById("deWr38").value)||70)),Math.max(60,Number(document.getElementById("deHold38").value)||60)];}
function dedgePass36(d){if(!d)return false;const wr=dedgeNum36(d.win_rate_percent),hold=dedgeNum36(d.hold_p50_s),pnl=dedgeNum36(d.realized_sol_7d);const [minWr,minHold]=deLimits38();return wr!==null&&wr>=minWr&&wr<=100&&hold!==null&&hold>=minHold&&pnl!==null&&pnl>0;}
async function importDedge36(combined=false){
 const st=document.getElementById('dedgeStatus36');if(!combined)return false;st.textContent='Fetching dEdge…';
 try{const r=await fetch(PROXY+'/api/dedge/top-wallets');const d=await r.json();if(!r.ok||!Array.isArray(d.wallets))throw Error(d.error||'Invalid dEdge response');const [minWr,minHold]=deLimits38();let added=0,duplicates=0,passed=0;const counts={winRate:0,hold:0,pnl:0,missingWR:0,missingHold:0,missingPnL:0,invalidOrDuplicate:0};const report=[];const map=new Map(wallets.map(w=>[w.address,w]));const seen=new Set();for(const x of d.wallets){const a=x.wallet_address;if(typeof a!=='string'||!/^[1-9A-HJ-NP-Za-km-z]{32,44}$/.test(a)||seen.has(a)){counts.invalidOrDuplicate++;continue;}seen.add(a);const wr=dedgeNum36(x.win_rate_percent),hold=dedgeNum36(x.hold_p50_s),pnl=dedgeNum36(x.realized_sol_7d);const why=[];if(wr===null){counts.missingWR++;why.push('WR missing');}else if(wr<minWr||wr>100){counts.winRate++;why.push('WR out of range');}if(hold===null){counts.missingHold++;why.push('hold missing');}else if(hold<minHold){counts.hold++;why.push('hold <'+minHold+'s');}if(pnl===null){counts.missingPnL++;why.push('PnL missing');}else if(pnl<=0){counts.pnl++;why.push('PnL <=0');}report.push(`${a} | WR ${wr??'NA'}% | hold ${hold??'NA'}s | 7d SOL ${pnl??'NA'} | ${why.join(', ')||'PASS'}`);if(!dedgePass36(x))continue;passed++;let w=map.get(a);if(w){w._dedge36=x;duplicates++;continue;}w=mkWallet(a,null,null,null,null,'dedge',null);w._dedge36=x;wallets.push(w);map.set(a,w);added++;}save();applyFilters();badges();st.textContent=`Thresholds: WR ≥${minWr}% | hold ≥${minHold}s\nReceived ${d.wallets.length} | Passed ${passed} | New ${added} | Existing ${duplicates}. No Helius requests.\nWR rejected: ${counts.winRate} | Hold rejected: ${counts.hold} | PnL rejected: ${counts.pnl}\nMissing WR: ${counts.missingWR} | Missing hold: ${counts.missingHold} | Missing PnL: ${counts.missingPnL} | Invalid/duplicate: ${counts.invalidOrDuplicate}\nReasons may overlap.`;document.getElementById("dedgeReport37").textContent=report.join("\n");return true;}catch(e){st.textContent='dEdge import failed: '+e.message;return false;}
}

function show50(id,info,pass,reject='',other=''){
 const el=document.getElementById(id);el.replaceChildren();
 for(const [label,color] of [[info,''],[pass,'#20d99a'],[reject,'#ff7777'],[other,'']]){if(!label)continue;const line=document.createElement('div');line.textContent=label;if(color)line.style.color=color;el.append(line);}
}
let discovery51=null, devRun51=null, heliusRun51=null;
function refreshCounts51(){
 if(discovery51){const gm=new Set(gmgnCandidates.filter(w=>w.source!=='dedge').map(w=>w.address));const de=new Set(wallets.filter(w=>dedgePass36(w._dedge36)).map(w=>w.address));const eligible=new Set(gmgnCandidates.map(w=>w.address));const newly=[...eligible].filter(a=>!discovery51.before.has(a)).length;show50('pass50a',`GMGN eligible (stored): ${gm.size} | dEdge eligible (stored): ${de.size}`,`Passed to Dev (unique): ${eligible.size}`,'',`Newly eligible vs start: ${newly} | Previously eligible: ${eligible.size-newly}${discovery51.error?' | Source error — includes stored results':''}`);}
 if(devRun51!==null){const c=gmgnCandidates;show50('pass50b',devRun51,`Non-Dev eligible (total): ${c.filter(w=>creator34(w)?.dev_status==='clear').length}`,`Dev rejected (total): ${c.filter(w=>creator34(w)?.dev_status==='rejected').length}`,`Unknown / untested: ${c.filter(w=>!['clear','rejected'].includes(creator34(w)?.dev_status)).length}`);}
 if(heliusRun51!==null)heliusCounts50(heliusRun51);
}
function heliusCounts50(done){
 heliusRun51=done;
 const c=hDiagnostics.filter(d=>creator34(d.w)?.dev_status==='clear');
 const complete=document.getElementById('completeBtn434').textContent.match(/\((\d+)\)/)?.[1]||'0';
 show50('pass50c',`Analyzed this run: ${done}`,`Complete passed (total): ${complete}`,`Rejected (total): ${c.filter(d=>['REJECTED','EARLY REJECTED'].includes(d.status)).length}`,`Insufficient: ${c.filter(d=>d.status==='INSUFFICIENT').length} | Pending: ${c.filter(d=>d.status==='PENDING').length} | Errors: ${c.filter(d=>d.status==='ERROR').length}`);
}

// ── Boot ──────────────────────────────────────────────────────
window.addEventListener('error',e=>{const el=document.getElementById('hStatus');if(el)el.textContent='UI error: '+e.message;const p=document.getElementById('statusPill');if(p)p.textContent='UI error: '+e.message;});
window.addEventListener('unhandledrejection',e=>{const el=document.getElementById('hStatus');if(el)el.textContent='UI error: '+(e.reason?.message||String(e.reason));const p=document.getElementById('statusPill');if(p)p.textContent='UI error';});
updateHeliusUsage(); load(); loadFilters22(); setSmartPeriod(smartPeriod); setCAPeriod(caPeriod); applyFilters(); renderTrending(); badges(); previewT18();
clearRun22();
</script>
<script>(()=>{const t=document.getElementById('discoverTimer43'),o=document.getElementById('wfStatus1');const update=()=>{o.textContent=t.textContent;};new MutationObserver(update).observe(t,{childList:true,characterData:true,subtree:true});update();})();</script><script>fetch('/api/v64/storage').then(r=>{if(!r.ok)throw Error('HTTP '+r.status);return r.json()}).then(d=>{document.getElementById('safe64').textContent='Server free: '+Math.round(d.free_bytes/1048576)+' MiB | DB: '+Math.round(d.database_bytes/1048576)+' MiB\nStored samples: '+d.counts.raw_samples+' | Checkpoints: '+d.counts.checkpoints+'\nEnhanced requests/day limit: '+d.enhanced_daily_limit+' (not actual Helius credits)';}).catch(e=>{document.getElementById('safe64').textContent='Storage check unavailable: '+e.message;});</script><script>
let revision64=null;
async function sync64(restore){
 const status=document.getElementById('sync64status');
 const token=prompt('Storage token (Railway SOLSCOPE_STORAGE_TOKEN)'); if(!token)return;
 try{
 const headers={'X-Storage-Token':token,'Content-Type':'application/json'};
 let options={headers};
 if(!restore){if(!wallets.length)throw Error('Empty wallet list; restore first'); options.method='POST';options.body=JSON.stringify({wallets,trending,filters:Object.fromEntries(controls22().map(e=>[key22(e),e.type==='checkbox'?e.checked:e.value])),revision:revision64});}
 const r=await fetch('/api/v64/snapshot',options); const d=await r.json();if(!r.ok)throw Error(d.error||r.status);
 if(restore){const x=d.snapshot;if(!confirm('Restore '+x.wallets.length+' wallets and '+x.trending.length+' trending records? Current browser data will be replaced.'))return;
 if(!persist63('ss12',x.wallets)||!persist63('ss12t',x.trending))throw Error('Browser storage failed');localStorage.setItem(settingsKey22,JSON.stringify(x.filters));load();loadFilters22();applyFilters();renderTrending();badges();previewT18();}
 revision64=d.at;status.textContent=restore?'Restored from server':'Saved: '+d.wallets+' wallets / '+d.trending+' trending; '+d.compressed_bytes+' bytes';
 }catch(e){status.textContent='Snapshot error: '+e.message;}
}
</script><script>
let autoToken64='', autoData64=null, autoBusy64=false, autoReceived64=0;
async function autoToggle64(){await auto64(autoData64?(autoData64.enabled?'stop':'start'):undefined,true);}
async function auto64(action,interactive=false){
 if(autoBusy64)return; const el=document.getElementById('auto64status'),btn=document.getElementById('autoToggle64');
 if(!autoToken64){if(!interactive)return;autoToken64=prompt('Storage token')||'';if(!autoToken64)return;}
 autoBusy64=true;btn.disabled=true;
 try{const opts={cache:'no-store',headers:{'X-Storage-Token':autoToken64,'Content-Type':'application/json'}};if(action){opts.method='POST';opts.body=JSON.stringify({action});}const r=await fetch('/api/v64/auto',opts);const d=await r.json();if(!r.ok){if(r.status===403)autoToken64='';throw Error(d.error||r.status);}if(typeof d.cycles!=='number')throw Error('V64D server not deployed');autoData64=d;autoReceived64=Date.now();btn.textContent=d.enabled?'Stop automatic search':'Start automatic search';el.textContent=[d.enabled?'Enabled':'Stopped','Candidates (not qualified): '+d.queued,'Dev rejected: '+(d.review?.rejected||0),'Dev clear (not qualified): '+(d.review?.clear||0),'Dev unknown: '+(d.review?.unknown||0),'Dev pending: '+Math.max(0,d.queued-(d.review?.rejected||0)-(d.review?.clear||0)-(d.review?.unknown||0)),'Metrics rejected: '+(d.screening?.rejected??'—'),'Metrics missing: '+(d.screening?.missing??'—'),'Prequalified (Helius pending): '+(d.screening?.prequalified??'—'),'Cycles since V64D: '+d.cycles,'Last cycle: '+(d.last?new Date(d.last*1000).toLocaleString():'Not started'),'New / duplicate rows: '+d.added+' / '+d.duplicates,d.report,'Helius requests: '+d.helius_requests+' | Free: '+Math.round(d.free_bytes/1048576)+' MiB'].join('\n');tick64();}catch(e){autoData64=null;btn.textContent='Connect / Status';el.textContent='Status unavailable: '+e.message;document.getElementById('autoClock64').textContent='';}finally{autoBusy64=false;btn.disabled=false;}}
function tick64(){const d=autoData64;if(!d)return;const now=d.server_now+(Date.now()-autoReceived64)/1000;const left=Math.max(0,Math.ceil(d.last+d.interval_seconds-now));document.getElementById('autoClock64').textContent=!d.enabled?'Search stopped':d.started?'Cycle running (reported by server)':left?'Next cycle due in '+Math.floor(left/60)+'m '+left%60+'s':'Next cycle due; awaiting server';}
setInterval(()=>auto64(),15000);setInterval(tick64,1000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)auto64();});
</script><script>
function show67(){const box=document.getElementById('list67');box.hidden=!box.hidden;if(box.hidden)return;const rows=(autoData64?.shortlist||[]).filter(w=>/^[1-9A-HJ-NP-Za-km-z]{32,44}$/.test(w.address));document.getElementById('addresses67').value=rows.map(w=>w.address).join('\n');const root=document.getElementById('links67');root.replaceChildren();for(const w of rows){const p=document.createElement('p');p.style.overflowWrap='anywhere';p.textContent=w.address+' ('+w.source+') ';for(const [name,url] of [['Solscan','https://solscan.io/account/'],['GMGN','https://gmgn.ai/sol/address/']]){const a=document.createElement('a');a.textContent=name+' ';a.href=url+w.address;a.target='_blank';a.rel='noopener noreferrer';p.append(a);}root.append(p);}document.getElementById('status67').textContent=rows.length+' wallets; Helius pending';}
async function copy67(){const t=document.getElementById('addresses67');try{await navigator.clipboard.writeText(t.value);document.getElementById('status67').textContent='Copied';}catch(e){t.focus();t.select();document.getElementById('status67').textContent='Select and copy manually';}}
function export67(){const u=URL.createObjectURL(new Blob([document.getElementById('addresses67').value],{type:'text/plain'}));const a=document.createElement('a');a.href=u;a.download='SolScope-V64G-wallets.txt';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);}
</script></body>
</html>
