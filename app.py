import os
from flask import Flask, render_template_string, jsonify, request

app = Flask(__name__)

HTML = r"""
<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AILCAF</title>
<style>
:root{--blue:#173f70;--orange:#f28c28;--bg:#f3f5f9;--ink:#172334;--muted:#6b7788;--line:#e4e9f0;--white:#fff;--green:#16865b;--red:#c94c4c}
*{box-sizing:border-box}body{margin:0;background:var(--bg);font-family:Inter,Arial,sans-serif;color:var(--ink)}
header{background:var(--blue);color:white;padding:22px clamp(16px,4vw,48px);display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}
.brand h1{font-size:clamp(22px,3vw,30px);margin:0;font-weight:800;letter-spacing:.3px}.brand p{margin:6px 0 0;color:#d9e6f4}
.header-right{font-size:13px;color:#d9e6f4}
.shell{max-width:1440px;margin:auto;padding:22px clamp(12px,3vw,36px) 48px}
nav{display:flex;gap:8px;overflow:auto;padding:4px 0 18px}
nav button{border:1px solid var(--line);background:white;color:var(--muted);border-radius:9px;padding:11px 15px;font-weight:700;white-space:nowrap;cursor:pointer}
nav button.active{background:var(--blue);color:white;border-color:var(--blue)}
.page-title{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:8px 0 18px}
h2{font-size:22px;margin:0}.sub{color:var(--muted);font-size:14px;margin-top:5px}
.btn{border:0;border-radius:8px;padding:11px 15px;background:var(--blue);color:white;font-weight:700;cursor:pointer}
.btn.orange{background:var(--orange)}.btn.light{background:#edf2f8;color:var(--blue)}.btn.danger{background:#fff0f0;color:var(--red)}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:18px 0}
.card{background:white;border:1px solid var(--line);border-radius:13px;padding:18px;box-shadow:0 2px 8px #18375a08}
.kpi-label{font-size:13px;color:var(--muted)}.kpi{font-size:29px;font-weight:800;margin-top:7px}.kpi-note{font-size:12px;color:var(--muted);margin-top:5px}
.panel{background:white;border:1px solid var(--line);border-radius:13px;padding:18px;margin-top:16px}
.panel-head{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:14px}
.panel h3{margin:0;font-size:17px}
input,select,textarea{width:100%;padding:11px 12px;border:1px solid #d8e0ea;border-radius:8px;background:white;font:inherit;color:var(--ink)}
label{display:block;font-size:12px;font-weight:700;color:var(--muted);margin:0 0 6px}
.form-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.field{margin-bottom:12px}.wide{grid-column:1/-1}
.search{max-width:300px}
table{width:100%;border-collapse:collapse;min-width:650px}th,td{text-align:left;padding:12px 10px;border-bottom:1px solid var(--line);font-size:13px}th{color:var(--muted);font-size:11px;text-transform:uppercase;letter-spacing:.5px}
.table-wrap{overflow:auto}.pill{display:inline-block;padding:5px 8px;border-radius:99px;background:#edf2f8;color:var(--blue);font-size:11px;font-weight:700}.pill.green{background:#e8f6ef;color:var(--green)}.pill.orange{background:#fff2e4;color:#a95a0b}.pill.red{background:#fff0f0;color:var(--red)}
.actions{display:flex;gap:6px;flex-wrap:wrap}.small{padding:7px 9px;font-size:12px}
.empty{text-align:center;color:var(--muted);padding:30px}
.view{display:none}.view.active{display:block}
.modal{display:none;position:fixed;inset:0;background:#101b2c88;z-index:5;align-items:center;justify-content:center;padding:16px}.modal.open{display:flex}
.modal-box{background:white;border-radius:14px;padding:22px;width:min(760px,100%);max-height:92vh;overflow:auto}
.modal-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}.modal-head h3{margin:0}.close{border:0;background:#edf2f8;border-radius:8px;padding:8px 11px;cursor:pointer}
.note{font-size:12px;color:var(--muted);line-height:1.5}.footer{text-align:center;color:var(--muted);font-size:11px;padding:24px}
@media(max-width:850px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.form-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
.calendar-grid{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}.calendar-day{min-height:92px;background:#fff;border:1px solid var(--line);border-radius:8px;padding:7px;font-size:12px}.calendar-day.muted{opacity:.42}.calendar-day.today{border:2px solid var(--orange)}.calendar-day-head{font-weight:800;color:var(--muted);text-align:center;padding:7px 2px;font-size:11px}.calendar-event{display:block;margin-top:5px;padding:4px 5px;border-radius:5px;background:#fff2e4;color:#92500d;font-size:10px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.calendar-event.approved{background:#e8f6ef;color:#126b49}.calendar-event.rejected{background:#fff0f0;color:#a33}.personal-card{background:white;border:1px solid var(--line);border-radius:12px;padding:16px;margin-top:14px}.@media(max-width:560px){.calendar-day{min-height:68px;padding:4px}.calendar-event{font-size:9px;padding:3px}.calendar-grid{gap:3px}header{padding:18px 16px}.shell{padding:14px 12px 36px}.grid{gap:9px}.card{padding:14px}.kpi{font-size:24px}.form-grid{grid-template-columns:1fr}.page-title{align-items:flex-start}.search{max-width:none;width:100%}}
.brand-mark{display:flex;align-items:center;gap:12px}.brand-mark .word{font-size:25px;font-weight:850;letter-spacing:-.7px}.brand-mark .word span{color:#ff9a32}.aicaf-emblem{width:54px;height:54px;border:3px solid #f28c28;border-radius:50%;display:flex;align-items:center;justify-content:center;flex-direction:column;background:#fff;color:#173f70;font-size:12px;line-height:1}.aicaf-emblem span{color:#f28c28;font-weight:800}.aicaf-emblem b{font-size:13px}.dash-insights{display:grid;grid-template-columns:1.15fr .85fr;gap:14px;margin:18px 0}.chart-bars{display:grid;gap:13px;margin-top:18px}.chart-row{display:grid;grid-template-columns:125px 1fr 54px;gap:10px;align-items:center;font-size:13px}.chart-track{height:13px;background:#edf1f6;border-radius:99px;overflow:hidden}.chart-fill{height:100%;border-radius:99px;background:linear-gradient(90deg,#173f70,#f28c28);min-width:0}.chart-value{font-weight:800;text-align:right;font-variant-numeric:tabular-nums}.attendance-form{display:grid;grid-template-columns:1.2fr 1fr .8fr auto;gap:9px;align-items:end}.metric-strip{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.metric-mini{background:#f5f7fa;border-radius:10px;padding:12px}.metric-mini b{display:block;font-size:21px;color:var(--blue);margin-top:4px}@media(max-width:750px){.dash-insights{grid-template-columns:1fr}.attendance-form{grid-template-columns:1fr 1fr}.chart-row{grid-template-columns:100px 1fr 45px}.brand-mark .word{font-size:22px}}
/* Accesso Supabase */
body:not(.auth-ok) header,body:not(.auth-ok) .shell{display:none!important}
#authGate{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:24px;background:linear-gradient(145deg,#173f70,#102c50)}
#authGate[hidden]{display:none!important}
#authGate .auth-card{width:min(100%,430px);background:#fff;border-radius:18px;padding:30px;box-shadow:0 18px 55px #071b3380}
#authGate .auth-brand{display:flex;align-items:center;gap:12px;margin-bottom:24px;color:#173f70}
#authGate .auth-brand strong{font-size:25px}#authGate .auth-brand strong span{color:#f28c28}
#authGate h2{margin:0 0 8px;font-size:23px}#authGate .auth-sub{color:#6b7788;margin:0 0 22px}
#authGate label{display:block;font-weight:700;font-size:13px;margin:14px 0 6px;color:#344256}
#authGate input{width:100%;padding:13px;border:1px solid #d8e0ea;border-radius:9px;font:inherit}
#authGate button{width:100%;margin-top:20px;padding:13px;border:0;border-radius:9px;background:#f28c28;color:#fff;font-weight:800;font-size:15px}
#authError{color:#bd3434;font-size:13px;margin-top:12px;min-height:18px}
#authUserBar{display:flex;gap:12px;align-items:center;justify-content:flex-end;color:#d9e6f4;font-size:13px}
#authUserBar button{background:transparent;color:#fff;border:1px solid #ffffff66;border-radius:7px;padding:6px 10px;cursor:pointer}
body.scoped-readonly #attendanceForm,body.scoped-readonly #deptHoursForm,body.scoped-readonly button[onclick^="openEmployee"],body.scoped-readonly button[onclick^="openContract"],body.scoped-readonly button[onclick^="openLeave"],body.scoped-readonly button[onclick^="openDocument"]{display:none!important}
/* Badge obiettivi sbloccati nel simulatore (a destra, niente popup) */
.rete-layout{display:grid;grid-template-columns:minmax(0,1fr);grid-template-areas:"inputs" "rail" "results";gap:18px;align-items:start}
.rete-results table{min-width:0;width:100%}.rete-results th,.rete-results td{overflow-wrap:anywhere;vertical-align:top}.rete-results td{white-space:nowrap}.contact-link{color:var(--blue);text-decoration:none;font-weight:700}
.rete-layout.has-bonuses{grid-template-columns:minmax(0,1fr) 320px;grid-template-areas:"inputs rail" "results rail"}
.rete-inputs{grid-area:inputs;min-width:0}.rete-results{grid-area:results;min-width:0}
.bonus-rail{grid-area:rail;position:sticky;top:16px}
.bonus-rail[hidden]{display:none!important}
.bonus-rail h4{margin:2px 0 12px;font-size:14px;color:var(--blue);display:flex;align-items:center;gap:8px}
.bonus-rail h4 .bonus-count{background:var(--orange);color:#fff;border-radius:99px;padding:2px 9px;font-size:12px}
.bonus-badge{display:flex;gap:12px;align-items:center;background:linear-gradient(135deg,#eaf7f0,#fff7ec);border:1.5px solid #9fd8ba;border-left:6px solid var(--green);border-radius:14px;padding:13px 15px;margin-bottom:11px;box-shadow:0 4px 14px #16865b1f}
.bonus-badge .bonus-check{flex:0 0 auto;width:38px;height:38px;border-radius:50%;background:var(--green);color:#fff;display:flex;align-items:center;justify-content:center;font-size:21px;font-weight:900;box-shadow:0 3px 9px #16865b55}
.bonus-badge .bonus-text{min-width:0;flex:1}
.bonus-badge .bonus-label{font-size:13px;font-weight:800;color:var(--ink);line-height:1.3}
.bonus-badge .bonus-detail{font-size:11.5px;color:var(--muted);margin-top:2px;line-height:1.35}
.bonus-badge .bonus-amount{flex:0 0 auto;text-align:right;font-size:19px;font-weight:900;color:var(--green);white-space:nowrap}
.bonus-badge .bonus-amount small{display:block;font-size:10px;font-weight:800;color:#a95a0b;text-transform:uppercase;letter-spacing:.6px}
.bonus-badge.is-new{animation:bonusPop .55s cubic-bezier(.2,1.6,.4,1) both}
.bonus-badge.is-new .bonus-check{animation:bonusCheck .55s cubic-bezier(.2,1.8,.4,1) both}
@keyframes bonusPop{0%{opacity:0;transform:translateX(34px) scale(.88)}60%{opacity:1;transform:translateX(-4px) scale(1.03)}100%{opacity:1;transform:none}}
@keyframes bonusCheck{0%{transform:scale(0) rotate(-40deg)}70%{transform:scale(1.25) rotate(8deg)}100%{transform:scale(1)}}
@media(max-width:1050px){.rete-layout,.rete-layout.has-bonuses{grid-template-columns:minmax(0,1fr);grid-template-areas:"inputs" "rail" "results"}.bonus-rail{position:static}.bonus-badge.is-new{animation-name:bonusPopUp}@keyframes bonusPopUp{0%{opacity:0;transform:translateY(18px) scale(.94)}100%{opacity:1;transform:none}}}
.sim-section{border:1px solid var(--line);border-radius:13px;padding:15px 16px 5px;margin-bottom:13px;background:#fbfcfe;transition:border-color .25s,box-shadow .25s}
.sim-section.centered{border-color:#9fd8ba;box-shadow:0 0 0 3px #16865b14}
.sim-section-head{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:12px}
.sim-section-head h4{margin:0;font-size:15px;color:var(--blue);text-transform:uppercase;letter-spacing:.7px}
.objective-flag{display:inline-flex;align-items:center;gap:6px;background:var(--green);color:#fff;border-radius:99px;padding:6px 12px;font-size:12px;font-weight:900;box-shadow:0 3px 10px #16865b44}
.objective-flag[hidden]{display:none!important}
.objective-flag.is-new{animation:bonusCheck .5s cubic-bezier(.2,1.8,.4,1) both}
.bonus-group{margin-bottom:16px}.bonus-group h5{margin:0 0 9px;font-size:11.5px;text-transform:uppercase;letter-spacing:.8px;color:var(--muted)}
@media(prefers-reduced-motion:reduce){.bonus-badge.is-new,.bonus-badge.is-new .bonus-check,.objective-flag.is-new{animation:none}}
.local-part-head{display:flex;align-items:center;justify-content:space-between;gap:10px;background:linear-gradient(135deg,var(--blue),#1d5aa8);color:#fff;border-radius:13px;padding:13px 16px;margin:4px 0 13px;font-size:16px;font-weight:900;text-transform:uppercase;letter-spacing:.6px}
.local-part-head span{font-size:12px;font-weight:700;text-transform:none;letter-spacing:0;opacity:.85}
.local-part-head .obj-label{font-size:12px;font-weight:900;text-transform:uppercase;letter-spacing:.8px;opacity:.95}
.obj-rows{display:grid;gap:10px;margin-bottom:13px}
.obj-row{display:grid;grid-template-columns:minmax(110px,1fr) minmax(110px,180px) auto;align-items:center;gap:10px;border:1px solid var(--line);border-radius:13px;padding:12px 14px;background:#fbfcfe}
.obj-row.centered{border-color:#9fd8ba;box-shadow:0 0 0 3px #16865b14}
.obj-row label{font-size:15px;font-weight:900;color:var(--blue);text-transform:uppercase;letter-spacing:.6px}
.obj-row input{width:100%;box-sizing:border-box;padding:12px;border:1px solid var(--line);border-radius:10px;font-size:16px}
.obj-pair{display:grid;grid-template-columns:1fr 1fr;gap:9px}.obj-pair .field{margin:0}.obj-pair label{font-size:11px;text-transform:uppercase;letter-spacing:.6px}.obj-pair input.obj-in{border:1.5px dashed var(--orange);background:#fff7ec;font-weight:800}.sim-section .field label.obj-lab{color:#a95a0b}.sim-section input.obj-in{border:1.5px dashed var(--orange);background:#fff7ec;font-weight:800}
@media(max-width:700px){.obj-row{grid-template-columns:minmax(82px,.8fr) minmax(150px,1.4fr);padding:11px}.obj-row label{font-size:13px}.obj-row .objective-flag{grid-column:1/-1;justify-self:end;padding:6px 9px;font-size:11px}}
.sim-section[hidden]{display:none!important}
.objective-flag.not-centered{background:#eef2f7;color:var(--muted);box-shadow:none;border:1px solid var(--line)}
.obj-table{border:1.5px solid #f3c48a;background:#fffaf2;border-radius:13px;padding:14px 16px;margin-bottom:14px}
.obj-table h4{margin:0 0 4px;font-size:15px;color:var(--blue);text-transform:uppercase;letter-spacing:.7px}
.obj-table table{min-width:0}.obj-table th,.obj-table td{padding:8px 6px}.obj-table td:first-child{font-weight:800;color:var(--blue)}
.obj-table input{max-width:170px;border:1.5px dashed var(--orange);background:#fff;font-weight:800;font-size:16px}
.obj-table .obj-group th{background:#fff2e4;color:#a95a0b}
.dash-obj-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:12px 0}
.dash-obj-card{border:1.5px solid #f3c48a;background:#fffaf2;border-radius:13px;padding:14px 16px}
.dash-obj-card h4{margin:0 0 10px;font-size:15px;color:var(--blue);text-transform:uppercase;letter-spacing:.7px}
.dash-obj-row{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:8px 0;border-top:1px solid var(--line)}
.dash-obj-row:first-of-type{border-top:0}
.dash-obj-row b{font-size:16px}
.obj-status{font-size:12px;font-weight:900;padding:6px 10px;border-radius:999px;white-space:nowrap;background:#e8f6ef;color:#126b49;border:1px solid #9fd8ba}
.obj-status.not{background:#eef2f7;color:var(--muted);border-color:var(--line)}
.simula-estratto{width:100%;padding:16px;font-size:17px;margin:6px 0 4px}
.dash-actions{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0 4px}.dash-actions .btn{padding:15px 8px;font-size:16px;width:100%}@media(max-width:430px){.dash-actions{grid-template-columns:1fr 1fr}.dash-actions .btn{font-size:14px;padding:13px 4px}}
.dash-obj-items{display:flex;flex-wrap:wrap;gap:14px;justify-content:space-around}
.donut-wrap{text-align:center;min-width:96px}
.donut{position:relative;width:96px;height:96px;margin:0 auto}
.donut svg{transform:rotate(-90deg)}
.donut-center{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:900;color:var(--blue);line-height:1.1}
.donut-center b{font-size:17px}.donut-center small{font-size:10px;color:var(--muted);text-transform:uppercase;letter-spacing:.5px}
.estratto-box{border:1.5px solid var(--line);border-radius:13px;padding:14px 16px;margin:12px 0;background:#fff}
.estratto-box>h4{margin:0 0 8px;font-size:16px;color:#fff;background:linear-gradient(135deg,var(--blue),#1d5aa8);border-radius:10px;padding:11px 14px;text-transform:uppercase;letter-spacing:.6px}
.estratto-head,.estratto-row{display:grid;grid-template-columns:118px 1fr 1fr;gap:10px;align-items:center;padding:8px 0}
.estratto-head{font-size:11px;font-weight:900;color:var(--muted);text-transform:uppercase;letter-spacing:.6px;border-bottom:1px solid var(--line)}
.estratto-row{border-bottom:1px solid var(--line)}.estratto-row:last-child{border-bottom:0}
.estratto-row>span{font-weight:900;color:var(--blue)}
.estratto-row input{width:100%;box-sizing:border-box;padding:11px;border:1px solid var(--line);border-radius:10px;font-size:16px}
.estratto-row input.obj-in{border:1.5px dashed var(--orange);background:#fff7ec;font-weight:800}
.estratto-card-types{display:grid;grid-template-columns:1fr 1fr;gap:7px}
.estratto-card-types label{font-size:11px;font-weight:800;color:var(--muted)}
@media(max-width:560px){.estratto-head,.estratto-row{grid-template-columns:82px 1fr 1fr;gap:7px}.estratto-row>span{font-size:13px}}
.donut-label{font-size:12px;font-weight:800;color:var(--muted);text-transform:uppercase;letter-spacing:.5px;margin:6px 0 4px}
tr.sim-sep th{background:#eef4fb;color:var(--blue);text-transform:uppercase;letter-spacing:.6px;font-size:12.5px}
tr.sim-subtotal th,tr.sim-subtotal td{background:#fff7ec}
@media(max-width:700px){.panel{padding:14px}.rete-layout{gap:14px}.sim-section{padding:13px 12px 4px}.sim-section .form-grid{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:9px}.rete-results .actions .btn{width:100%;padding:14px}.rete-results th,.rete-results td{padding:10px 7px;font-size:12.5px}.bonus-badge{padding:12px}.bonus-amount{font-size:17px}.local-part-head{font-size:14px;flex-wrap:wrap}}

</style>
</head>
<body>

<div id="authGate">
 <div class="auth-card">
  <div class="auth-brand"><div class="aicaf-emblem" aria-hidden="true"><span>AIL</span><b>CAF</b></div><div><strong>AIL<span>CAF</span></strong><div>Gestione Risorse Umane</div></div></div>
  <h2>Accesso riservato</h2><p class="auth-sub">Accedi con le credenziali aziendali autorizzate.</p>
  <form id="authForm">
   <label for="authIdentity">Username o email</label><input id="authIdentity" name="identity" autocomplete="username" required placeholder="Username o email">
   <label for="authPassword">Password</label><input id="authPassword" name="password" type="password" autocomplete="current-password" required placeholder="Password">
   <button id="authSubmit" type="submit">Accedi</button>
   <button type="button" id="showRegister" style="background:#fff;color:#164b7a;border:1px solid #164b7a;margin-top:9px">Prima registrazione dipendente</button>
   <div id="registerPanel" hidden style="margin-top:16px;text-align:left">
    <p class="auth-sub">La registrazione è possibile solo se il Super Admin ha già inserito la tua anagrafica e la stessa e-mail.</p>
    <label for="registerEmail">E-mail presente nell'anagrafica</label><input id="registerEmail" type="email" autocomplete="email" placeholder="nome@azienda.it">
    <label for="registerPassword">Crea password</label><input id="registerPassword" type="password" minlength="8" autocomplete="new-password" placeholder="Almeno 8 caratteri">
    <button type="button" id="registerSubmit">Crea account</button>
   </div>
   <div id="authError" role="alert"></div>
  </form>
 </div>
</div>

<header><div class="brand-mark"><div class="aicaf-emblem" aria-hidden="true"><span>AIL</span><b>CAF</b></div><div><div class="word">AIL<span>CAF</span></div><p>Gestione Risorse Umane</p></div></div><div class="header-right"><div id="authUserBar"><span id="authUserLabel"></span><button type="button" id="authLogout">Esci</button></div></div></header>
<div class="shell">
<nav>
<button class="active" data-view="dashboard">Dashboard</button>
<button data-view="employees">Dipendenti</button>
<button data-view="contracts">Contratti</button>
<button data-view="leave">Ferie e permessi</button>
<button data-view="payroll">Simula busta paga</button>
<button data-view="documents">Documenti</button>
<button data-view="calendar">Calendario</button>
<button data-view="personal">Area personale</button>
<button data-view="dataTools">Importazione / Esportazione</button>
</nav>
<section id="dashboard" class="view active">
<div class="page-title"><div><h2>Dashboard aziendale</h2><div class="sub">Panoramica delle risorse e delle attività HR</div></div><button class="btn orange" onclick="openEmployee()">+ Nuovo dipendente</button></div>
<div class="grid">
<div class="card"><div class="kpi-label">Dipendenti registrati</div><div class="kpi" id="kEmployees">0</div><div class="kpi-note">Anagrafica aziendale</div></div>
<div class="card"><div class="kpi-label">Contratti attivi</div><div class="kpi" id="kContracts">0</div><div class="kpi-note">Rapporti in essere</div></div>
<div class="card"><div class="kpi-label">Richieste in attesa</div><div class="kpi" id="kPending">0</div><div class="kpi-note">Ferie e permessi da valutare</div></div>
<div class="card"><div class="kpi-label">Documenti archiviati</div><div class="kpi" id="kDocs">0</div><div class="kpi-note">Registro documentale</div></div>
</div>
<div class="dash-insights">
<div class="panel" style="margin-top:0"><div class="panel-head"><div><h3>Riepilogo attività</h3><div class="sub">Ore registrate e assenze del mese corrente</div></div><span class="pill">Questo mese</span></div><div class="metric-strip"><div class="metric-mini"><span class="kpi-label">Ore lavorate</span><b id="mWorked">0 h</b></div><div class="metric-mini"><span class="kpi-label">Ferie approvate</span><b id="mVacation">0 h</b></div><div class="metric-mini"><span class="kpi-label">Permessi approvati</span><b id="mPermissions">0 h</b></div></div><div class="chart-bars" id="hoursChart"></div><p class="note">Le ore lavorate derivano dalle registrazioni inserite qui sotto. Ferie e permessi sono conteggiati quando la richiesta contiene una quantità numerica in ore.</p></div>
<div class="panel" style="margin-top:0"><div class="panel-head"><h3>Presenze del mese</h3><span class="pill">Riepilogo</span></div><p class="note">Le registrazioni delle ore lavorate si inseriscono nella schermata Dipendenti, direttamente nell’area dedicata alle presenze.</p><div id="attendanceRecent" class="note" style="margin-top:12px">Nessuna registrazione inserita.</div></div></div>
<div class="panel"><div class="panel-head"><h3>Ultime richieste ferie e permessi</h3><button class="btn light small" onclick="showView('leave')">Apri richieste</button></div><div id="recentLeave" class="empty">Nessuna richiesta registrata.</div></div>
<div class="panel"><div class="panel-head"><h3>Dipendenti inseriti di recente</h3><button class="btn light small" onclick="showView('employees')">Apri anagrafica</button></div><div id="recentEmployees" class="empty">Nessun dipendente registrato.</div></div>
</section>
<section id="employees" class="view">
<div class="page-title"><div><h2>Anagrafica dipendenti</h2><div class="sub">Dati personali, area aziendale, ruolo e profilo di accesso</div></div><button class="btn orange" onclick="openEmployee()">+ Aggiungi dipendente</button></div>
<div class="panel"><div class="panel-head"><h3>Elenco dipendenti</h3><label class="note" style="display:flex;align-items:center;gap:6px"><input type="checkbox" id="showFired" onchange="renderEmployees()"> Mostra licenziati</label><input class="search" id="employeeSearch" placeholder="Cerca nome, ruolo, cellulare, email o ufficio..." oninput="renderEmployees()"></div><div class="table-wrap" id="employeeTable"></div></div>
<div class="panel"><div class="panel-head"><div><h3>Presenze e ore lavorate</h3><div class="sub">Registra le ore per il singolo dipendente e consulta le ultime registrazioni</div></div></div><form id="attendanceForm" class="attendance-form"><div><label>Dipendente</label><select id="aEmployee" required><option value="">Seleziona</option></select></div><div><label>Data</label><input id="aDate" type="date" required></div><div><label>Ore lavorate</label><input id="aHours" type="number" min="0.5" max="24" step="0.5" required placeholder="8"></div><button class="btn orange" type="submit">Registra ore</button></form><div id="attendanceRecentEmployees" class="note" style="margin-top:12px">Nessuna registrazione inserita.</div></div>
</section>
<section id="contracts" class="view">
<div class="page-title"><div><h2>Contratti di lavoro</h2><div class="sub">Inquadramento e condizioni contrattuali collegate ai dipendenti</div></div><button class="btn orange" onclick="openContract()">+ Nuovo contratto</button></div>
<div class="panel"><div class="panel-head"><h3>Registro contratti</h3></div><div class="table-wrap" id="contractTable"></div></div>
</section>
<section id="leave" class="view">
<div class="page-title"><div><h2>Ferie e permessi</h2><div class="sub">Richieste, motivazioni e stato di approvazione</div></div><button class="btn orange" onclick="openLeave()">+ Nuova richiesta</button></div>
<div class="panel"><div class="panel-head"><h3>Registro richieste</h3></div><div class="table-wrap" id="leaveTable"></div></div>
</section>
<section id="payroll" class="view">
<div class="page-title"><div><h2>Simulatore busta paga</h2><div class="sub">Stima del netto dipendente e del costo complessivo aziendale</div></div><div class="actions"><button class="btn orange" onclick="downloadSimulatorPdf()">Scarica PDF</button><button class="btn light" id="pdfAllBtnPayroll" style="display:none" onclick="downloadAllEstrattiPdf()">Scarica PDF tutti</button><button class="btn light" onclick="window.print()">Stampa</button></div></div>
<div class="panel"><div class="panel-head"><h3>Reparto</h3></div>
<div class="actions">
<button class="btn light" type="button" id="deptBtnUfficio" onclick="setPayrollDept('Dipendente Ufficio')">Dipendente Ufficio</button>
<button class="btn light" type="button" id="deptBtnCaf" onclick="setPayrollDept('Dipendente CAF')">Dipendente CAF</button>
<button class="btn orange" type="button" id="deptBtnRete" onclick="setPayrollDept('Rete Vendita')">Rete Vendita</button>
</div>
<p class="note" id="deptNote">Rete Vendita: selezionare consulente e mese di riferimento.</p>
<div class="form-grid">
<div class="field"><label>Nome dipendente / consulente</label><select id="deptEmployee" onchange="loadDeptEmployee()"><option value="">Seleziona nome</option></select></div>
<div class="field"><label>Ruolo (automatico)</label><input id="deptRole" readonly placeholder="—"></div>
<div class="field"><label>Mese simulazione</label><input id="deptMonth" type="month" onchange="loadObjectives();calcRete();renderDeptHours()"></div>
</div></div>
<div class="panel" id="retePanel"><div class="panel-head"><h3>Rete Vendita — calcolo provvigioni</h3><span class="pill orange" id="reteTotalPill">Totale € 0</span></div>
<div class="rete-layout" id="reteLayout">
<div class="rete-inputs">
<div class="obj-table" id="objectivesTable" style="display:none"><h4>Obiettivi mensili</h4>
<div class="table-wrap"><table><thead><tr><th>Reparto</th><th>Obiettivo</th></tr></thead><tbody>
<tr class="obj-group" id="objGroupPers" style="display:none"><th colspan="2">Personale (Local)</th></tr>
<tr class="obj-pers-row" style="display:none"><td>Utility personale</td><td><input class="obj-in" id="objPersUtility" type="number" min="0" step="1" placeholder="Imposta" oninput="saveObjectives();calcRete()"></td></tr>
<tr class="obj-pers-row" style="display:none"><td>Extra Utility personale</td><td><input class="obj-in" id="objPersEu" type="number" min="0" step="1" placeholder="Imposta" oninput="saveObjectives();calcRete()"></td></tr>
<tr class="obj-pers-row" style="display:none"><td>Card personale</td><td><input class="obj-in" id="objPersCard" type="number" min="0" step="1" placeholder="Imposta" oninput="saveObjectives();calcRete()"></td></tr>
<tr class="obj-group" id="objGroupRete" style="display:none"><th colspan="2">Rete</th></tr>
<tr><td>Utility</td><td><input class="obj-in" id="objUtility" type="number" min="0" step="1" placeholder="Imposta" oninput="saveObjectives();calcRete()"></td></tr>
<tr><td>Extra Utility</td><td><input class="obj-in" id="objEu" type="number" min="0" step="1" placeholder="Imposta" oninput="saveObjectives();calcRete()"></td></tr>
<tr><td>Card totali</td><td><input class="obj-in" id="objCard" type="number" min="0" step="1" placeholder="Imposta" oninput="saveObjectives();calcRete()"></td></tr>
</tbody></table></div></div>

<div id="localPersonalFields" style="display:none">
<div class="local-part-head"><span style="font-size:16px;font-weight:900;text-transform:uppercase;letter-spacing:.6px;opacity:1">1 · Personale</span><span class="obj-label">Numeri fatti</span></div>
<div class="obj-rows">
<div class="obj-row" id="secPersUtility"><label>Utility</label><div class="obj-pair" style="grid-template-columns:1fr"><div class="field"><label for="rPersGettoni">Fatto</label><input id="rPersGettoni" type="number" min="0" step="1" placeholder="0" oninput="calcRete()"></div></div><span class="objective-flag" id="flagPersUtility" hidden>✓ Obiettivo centrato</span></div>
<div class="obj-row" id="secPersExtraUtility"><label>Extra Utility</label><div class="obj-pair" style="grid-template-columns:1fr"><div class="field"><label for="rPersEu">Fatto</label><input id="rPersEu" type="number" min="0" step="1" placeholder="0" oninput="calcRete()"></div></div><span class="objective-flag" id="flagPersExtraUtility" hidden>✓ Obiettivo centrato</span></div>
<div class="obj-row" id="secPersCard"><label>Card</label><div class="obj-pair" style="grid-template-columns:1fr"><div class="field"><label for="rPersCard">Fatto</label><input id="rPersCard" type="number" min="0" step="1" placeholder="0" oninput="calcRete()"></div></div><span class="objective-flag" id="flagPersCard" hidden>✓ Obiettivo centrato</span></div>
</div>
</div>
<div class="local-part-head" id="localTeamHead" style="display:none"><span style="font-size:16px;font-weight:900;text-transform:uppercase;letter-spacing:.6px;opacity:1">2 · Rete</span><span class="obj-label">Obiettivo</span></div>
<div class="obj-rows" id="ufficiObjWrap" style="display:none"><div class="obj-row"><label for="rUfficiObj">Uffici a obiettivo</label><input id="rUfficiObj" type="number" min="0" step="1" placeholder="0" oninput="calcRete()"><span class="objective-flag" id="flagUfficiObj" hidden>✓ Obiettivo centrato</span></div></div>
<div class="obj-rows" id="bonusVarWrap" style="display:none"><div class="obj-row"><label for="rBonusVar">Bonus variabile €</label><input id="rBonusVar" type="number" min="0" step="50" placeholder="0" oninput="calcRete()"></div></div>
<div class="sim-section" id="secUtility">
<div class="sim-section-head"><h4>Utility</h4><span class="objective-flag" id="flagUtility" hidden>✓ Obiettivo centrato</span></div>
<div class="form-grid" style="grid-template-columns:repeat(2,minmax(0,1fr))">
<div class="field"><label>Contratti gettonati</label><input id="rCtr" type="number" min="0" step="1" placeholder="0" oninput="calcRete()"></div>
</div>
</div>
<div class="sim-section" id="secExtraUtility">
<div class="sim-section-head"><h4>Extra Utility</h4><span class="objective-flag" id="flagExtraUtility" hidden>✓ Obiettivo centrato</span></div>
<div class="form-grid" style="grid-template-columns:repeat(2,minmax(0,1fr))">
<div class="field"><label>Prodotti</label><input id="rEu" type="number" min="0" step="1" placeholder="0" oninput="calcRete()"></div>
</div></div>
<div class="sim-section" id="secCard">
<div class="sim-section-head"><h4>Card</h4><span class="objective-flag" id="flagCard" hidden>✓ Obiettivo centrato</span></div>
<div class="form-grid">
<div class="field"><label>Silver</label><input id="rCardSilver" type="number" min="0" step="1" placeholder="0" oninput="calcRete()"></div>
<div class="field"><label>Gold</label><input id="rCardGold" type="number" min="0" step="1" placeholder="0" oninput="calcRete()"></div>
<div class="field"><label>Platinum</label><input id="rCardPlatinum" type="number" min="0" step="1" placeholder="0" oninput="calcRete()"></div>
<div class="field"><label>Business</label><input id="rCardBusiness" type="number" min="0" step="1" placeholder="0" oninput="calcRete()"></div>
</div></div>
</div>
<aside class="bonus-rail" id="bonusRail" hidden aria-live="polite"></aside>
<div class="rete-results">
<div class="table-wrap"><table><tbody id="reteBreakdown"></tbody></table></div>
</div>
</div></div>
<div class="panel" id="hoursPanel" style="display:none"><div class="panel-head"><h3>Calendario ore, ferie e permessi</h3><span class="pill" id="hoursTotalPill">0 h nel mese</span></div>
<p class="note">Seleziona il dipendente e assegna le ore fatte quel giorno, oppure ferie/permesso. Compaiono anche nel Calendario aziendale e in Dashboard e alimentano la busta paga del mese.</p>
<form id="deptHoursForm" class="attendance-form"><div><label>Data</label><input id="dhDate" type="date" required></div><div><label>Tipo</label><select id="dhType"><option>Ore lavorate</option><option>Ferie</option><option>Permesso</option><option>Malattia</option></select></div><div><label>Ore</label><input id="dhHours" type="number" min="0.5" max="24" step="0.5" required placeholder="4"></div><button class="btn orange" type="submit">Registra</button></form><div id="deptMonthTotals" class="note" style="margin-top:10px"></div>
<div id="deptHoursList" class="note" style="margin-top:12px">Nessuna ora registrata nel mese.</div></div>
<div class="panel" id="commissionPanel" style="display:none"><div class="panel-head"><h3>Provvigioni per ruolo</h3><div class="actions"><button class="btn light small" type="button" id="commissionToggle" onclick="toggleCommissions()">Apri</button><button class="btn orange small" type="button" id="commissionSave" style="display:none" onclick="saveCommissions()">Salva modifiche</button></div></div><div id="commissionBody" style="display:none">
<p class="note">Valori dal piano compensi completo e dal riepilogo fissi/bonus, piramide a salire (Family in basso, PRES in alto). Gettone Utility = tariffa base del ruolo: Enel, Fastweb e RID hanno gettoni diversi nel piano, il totale Utility è sui gettoni pagati inseriti. DV: Extra Utility non prevista nel piano DV, tariffa 0 modificabile qui. Modifica e premi Salva: il calcolo li usa subito.</p>
<div class="table-wrap" id="commissionTable"></div><div id="commissionStatus" class="note"></div></div></div>

<div id="payrollParamsPanel" style="display:none"><div class="panel"><div class="panel-head"><h3>Busta paga CCNL nazionale</h3><span class="pill" id="ccnlDeptPill">Dipendente Ufficio</span></div><p class="note">Contratto nazionale: scegli ruolo, CCNL e ore al giorno (4, 5 o 6). Ore lavorate e ferie del mese si prendono dal calendario sopra; puoi correggerle qui. Il lordo è quello full-time (8 ore): a 4/5/6 ore viene riproporzionato in automatico.</p>
<div class="form-grid">
<div class="field"><label>Dipendente</label><select id="pEmployee" onchange="loadPayrollEmployee()"><option value="">Inserimento manuale</option></select></div><div class="field"><label>Ruolo</label><select id="pRole" onchange="calculatePayroll()"><option>Operatore telefonico</option><option>Supervisore</option><option>Segretaria</option><option>Dipendente CAF</option></select></div><div class="field"><label>CCNL</label><select id="pCcnl" onchange="calculatePayroll()"><option>CCNL Commercio</option><option>CCNL Studi Professionali</option><option>CCNL Telecomunicazioni</option><option>Altro CCNL nazionale</option></select></div><div class="field"><label>Ore al giorno</label><select id="pDailyHours" onchange="calculatePayroll()"><option value="4">4 ore/giorno</option><option value="5">5 ore/giorno</option><option value="6" selected>6 ore/giorno</option><option value="8">8 ore/giorno (full time)</option></select></div><div class="field"><label>Giorni lavorativi mese</label><input id="pWorkDays" type="number" min="1" max="31" step="1" value="22" oninput="calculatePayroll()"></div><div class="field"><label>Ore lavorate mese</label><input id="pWorkedHours" type="number" min="0" step="0.5" placeholder="Dal calendario" oninput="calculatePayroll()"></div><div class="field"><label>Ferie mese (ore)</label><input id="pVacationHours" type="number" min="0" step="0.5" placeholder="Dal calendario" oninput="calculatePayroll()"></div><div class="field"><label>Permessi mese (ore)</label><input id="pPermitHours" type="number" min="0" step="0.5" placeholder="Dal calendario" oninput="calculatePayroll()"></div>
<div class="field"><label>Lordo mensile full-time 8 ore (€) *</label><input id="pGross" type="number" min="0" step="0.01" value="1800" oninput="calculatePayroll()"></div>
<div class="field"><label>Mensilità annue</label><select id="pMonths" onchange="calculatePayroll()"><option value="12">12</option><option value="13" selected>13</option><option value="14">14</option></select></div>
<div class="field"><label>Contributi dipendente (%)</label><input id="pEmployeeRate" type="number" min="0" max="100" step="0.01" value="9.19" oninput="calculatePayroll()"></div>
<div class="field"><label>Aliquota IRPEF effettiva stimata (%)</label><input id="pTaxRate" type="number" min="0" max="100" step="0.01" value="15" oninput="calculatePayroll()"></div>
<div class="field"><label>Addizionali regionali/comunali stimate (%)</label><input id="pLocalRate" type="number" min="0" max="100" step="0.01" value="1.5" oninput="calculatePayroll()"></div>
<div class="field"><label>Contributi a carico azienda (%)</label><input id="pEmployerRate" type="number" min="0" max="100" step="0.01" value="30" oninput="calculatePayroll()"></div>
<div class="field"><label>INAIL stimato (%)</label><input id="pInailRate" type="number" min="0" max="100" step="0.01" value="1" oninput="calculatePayroll()"></div>
<div class="field"><label>Accantonamento TFR (%)</label><input id="pTfrRate" type="number" min="0" max="100" step="0.01" value="7.41" oninput="calculatePayroll()"></div>
</div>
<p class="note">Le aliquote sono modificabili e servono per una stima preliminare. Il calcolo non applica ancora in modo analitico scaglioni IRPEF, detrazioni, trattamento integrativo, imponibili specifici, agevolazioni o regole del singolo CCNL.</p>
</div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(210px,1fr))">
<div class="card"><div class="kpi-label">Netto mensile stimato</div><div class="kpi" id="pNetMonthly">—</div><div class="kpi-note">Importo indicativo al dipendente</div></div><div class="card"><div class="kpi-label">Lordo mese riproporzionato</div><div class="kpi" id="pGrossMonth">—</div><div class="kpi-note" id="pPartTimeNote">—</div></div><div class="card"><div class="kpi-label">Costo azienda mese</div><div class="kpi" id="pCostMonthly">—</div><div class="kpi-note">Lordo + contributi azienda + INAIL + TFR</div></div>
</div><div class="panel"><div class="panel-head"><h3>Voci busta paga del mese</h3></div><div class="table-wrap"><table><tbody id="pBreakdown"></tbody></table></div><p class="note">Simulazione indicativa da contratto nazionale, non cedolino ufficiale: livello, scatti, detrazioni e addizionali reali vanno confermati dal consulente del lavoro.</p></div></div>
</section>
<section id="dataTools" class="view">
<div class="page-title"><div><h2>Importazione / Esportazione</h2><div class="sub">Archivio completo AILCAF e caricamento massivo dipendenti</div></div></div>
<div class="panel"><div class="panel-head"><h3>Esportazione Excel</h3></div><p class="note">Scegli il periodo, il ruolo oppure combina entrambi i filtri. “Tutti i ruoli” e “Tutto il periodo” esportano l’archivio completo.</p><div class="form-grid"><div class="field"><label>Periodo</label><select id="exportPeriod" onchange="toggleExportDates()"><option value="all">Tutto il periodo</option><option value="month">Mese corrente</option><option value="quarter">Ultimi 3 mesi</option><option value="year">Anno corrente</option><option value="custom">Periodo personalizzato</option></select></div><div class="field"><label>Ruolo</label><select id="exportRole"><option value="">Tutti i ruoli</option></select></div><div class="field" id="exportFromWrap" style="display:none"><label>Dal</label><input id="exportFrom" type="date"></div><div class="field" id="exportToWrap" style="display:none"><label>Al</label><input id="exportTo" type="date"></div></div><div class="actions" style="margin-top:12px"><button class="btn orange" type="button" onclick="exportAllData()">Esporta Excel</button><button class="btn light" type="button" onclick="exportBackupJSON()">Backup completo JSON</button></div><div class="note" id="exportFilterSummary"></div></div>
<div class="panel"><div class="panel-head"><h3>Importazione massiva dipendenti</h3></div><p class="note">Carica un file Excel (.xlsx) o CSV compilato con il modello AILCAF. L'importazione aggiunge i dipendenti senza sovrascrivere quelli già presenti; codice fiscale o email duplicati vengono saltati.</p><div class="actions"><button class="btn light" type="button" onclick="downloadEmployeeTemplate()">Scarica modello Excel</button><label class="btn orange" for="employeeImportFile" style="cursor:pointer">Seleziona file da importare</label><input id="employeeImportFile" type="file" accept=".xlsx,.xls,.csv" style="display:none" onchange="importEmployeesMassive(event)"></div><div id="importResult" class="note" style="margin-top:12px"></div></div>
</section>
<section id="calendar" class="view">
<div class="page-title"><div><h2>Calendario aziendale</h2><div class="sub">Ferie, permessi, malattie e altre assenze registrate</div></div><div class="actions"><button class="btn light" onclick="changeMonth(-1)">‹</button><button class="btn light" onclick="goToday()">Oggi</button><button class="btn light" onclick="changeMonth(1)">›</button></div></div>
<div class="panel"><div class="panel-head"><h3 id="calendarMonthLabel">Calendario</h3><span class="note">Le richieste in attesa sono evidenziate in arancione</span></div><div id="calendarGrid" class="calendar-grid"></div></div>
<div class="panel"><div class="panel-head"><h3>Richieste del periodo</h3><select id="calendarFilter" class="search" onchange="renderCalendar()"><option value="">Tutti gli stati</option><option>In attesa</option><option>Approvata</option><option>Rifiutata</option></select></div><div id="calendarList" class="table-wrap"></div></div>
</section>
<section id="personal" class="view">
<div class="page-title"><div><h2>Area personale</h2><div class="sub">Vista personale del dipendente: calendario e richieste</div></div></div>
<div class="panel"><div class="field"><label>Seleziona dipendente per visualizzare l’anteprima</label><select id="personalEmployee" onchange="renderPersonal()"><option value="">Seleziona dipendente</option></select></div><p class="note">Anteprima funzionale dell’area personale. L’accesso riservato con credenziali individuali e i permessi effettivi richiedono l’attivazione dell’autenticazione lato server.</p></div>
<div id="personalContent"><div class="empty">Seleziona un dipendente per visualizzare la sua area personale.</div></div>
</section>
<section id="documents" class="view">
<div class="page-title"><div><h2>Archivio documentale</h2><div class="sub">Registro dei documenti associati ai dipendenti</div></div><button class="btn orange" onclick="openDocument()">+ Registra documento</button></div>
<div class="panel"><div class="panel-head"><h3>Archivio per dipendente</h3></div><div class="table-wrap" id="documentTable"></div><p class="note">I file sono associati al dipendente e scaricabili da questa schermata.</p></div>
</section>
<div class="footer">AILCAF · Gestionale Risorse Umane</div>
</div>

<div class="modal" id="employeeModal"><div class="modal-box"><div class="modal-head"><h3 id="employeeModalTitle">Nuovo dipendente</h3><button class="close" onclick="closeModal('employeeModal')">Chiudi</button></div>
<form id="employeeForm"><input type="hidden" id="eId"><div class="form-grid">
<div class="field"><label>Nome *</label><input id="eName" required></div><div class="field"><label>Cognome *</label><input id="eSurname" required></div><div class="field"><label>Codice fiscale</label><input id="eTax"></div>
<div class="field"><label>Email personale / aziendale</label><input id="eEmail" type="email" autocomplete="email" placeholder="nome@ailcaf.ai"></div><div class="field"><label>Cellulare personale</label><input id="ePhone" type="tel" autocomplete="tel" placeholder="Es. 333 1234567"></div>
<div class="field"><label>Indirizzo</label><input id="eAddress" placeholder="Via/Piazza e nome della strada"></div>
<div class="field"><label>Numero civico</label><input id="eCivic" placeholder="Es. 25/A"></div>
<div class="field"><label>CAP</label><input id="eCap" inputmode="numeric" maxlength="5" pattern="[0-9]{5}" title="Inserisci un CAP di 5 cifre" placeholder="Es. 00100"></div>
<div class="field"><label>Città</label><input id="eCity"></div>
<div class="field"><label>Provincia</label><input id="eProvince" maxlength="2" minlength="2" placeholder="Es. RM"></div>
<div class="field"><label>Ufficio di competenza</label><select id="eOffice" onchange="fillOfficeContacts(true)"><option value="">Da assegnare</option><option>Direzione / Rete nazionale</option><option>Roma Tiburtina</option><option>Roma2 Morena</option><option>Roma3</option><option>Palestrina</option><option>Narni</option><option>Viterbo</option><option>Cinisello / Milano1</option><option>Curno / Bergamo</option><option>Brindisi</option><option>Bari</option><option>Pulsano</option><option>Grottaglie</option><option>Giugliano</option><option>Lecce</option><option>Corigliano</option></select></div><div class="field"><label>Cellulare ufficio</label><input id="eOfficePhone" type="tel" placeholder="Cellulare della sede"></div><div class="field"><label>Email ufficio</label><input id="eOfficeEmail" type="email" placeholder="sede@ailcaf.ai"></div><div class="field wide"><label>Indirizzo ufficio</label><input id="eOfficeAddress" readonly placeholder="Si compila dall'ufficio scelto"></div>
<div class="field"><label>Reparto / Area aziendale *</label><select id="eArea" required><option value="">Seleziona reparto</option><option>Dipendente Ufficio</option><option>Dipendente CAF</option><option>Rete Vendita</option><option>Centralino e Backoffice</option><option>Rete</option></select></div>
<div class="field"><label>Ruolo aziendale *</label><select id="eRole" required onchange="syncAreaFromRole()">
<option value="">Seleziona ruolo</option>
<optgroup label="Dipendente Ufficio"><option>Operatore telefonico</option><option>Supervisore</option><option>Segretaria</option></optgroup><optgroup label="Centralino e Backoffice"><option>Centralinista</option><option>Operatore Call Center</option><option>Responsabile Centralino</option><option>Addetto Back Office</option><option>Responsabile Back Office</option><option>HR</option><option>Amministrazione</option></optgroup>
<optgroup label="Rete Vendita — piramide a salire (dal più basso al più alto)"><option>Family Advisor</option><option>Dipendente CAF</option><option>Local Manager</option><option>Regional Manager</option><option>Direttore Sviluppo Rete (DS Rete)</option><option>Direttore Sviluppo CAF (DS CAF)</option><option>Direttore Commerciale Utility (DC Utility)</option><option>Direttore Sviluppo Extra Utility (DS Extra Utility)</option><option>Direttore Commerciale Extra Utility (DC Extra Utility)</option><option>Direttore Commerciale CAF (DC CAF)</option><option>Direttrice CAF</option><option>Direttore Vendite (DV)</option><option>Direttore Generale (DG)</option><option>Presidente (PRES)</option></optgroup>
<optgroup label="Altri ruoli"><option>Team Leader</option><option>Assistant Manager</option><option>Direttore Generale</option><option>Direttore Commerciale CAF</option><option>Direttore Commerciale Extrautility</option><option>Direttore Commerciale Utility</option><option>Direttore Sviluppo Rete</option><option>Direttore Sviluppo CAF</option><option>Direttore Vendite</option><option>Direttore Commerciale</option><option>Dipendente Ufficio</option></optgroup>
</select></div>
<div class="field"><label>Profilo di accesso *</label><select id="eAccess" required><option value="">Seleziona profilo</option><option>Super Admin</option><option>Admin</option><option>Programmatore</option><option>HR</option><option>Supervisor</option><option>Dipendente</option></select></div>
<div class="field"><label>Data assunzione / inizio rapporto</label><input id="eStart" type="date"></div>
<div class="field"><label>Tipologia ctr</label><select id="eContractType"><option value="">Seleziona tipologia</option><option>Co.co.co.</option><option>CCNL</option></select></div><div class="field"><label>Durata ctr</label><select id="eDurationType" onchange="toggleEmployeeDuration()"><option value="">Seleziona durata</option><option>Indeterminato</option><option>Determinato</option></select></div>
<div class="field" id="employeeMonthsField" style="display:none"><label>Durata in mesi *</label><input id="eMonths" type="number" min="1" max="120" step="1" placeholder="Es. 6" oninput="updateEmployeeEndDate()"></div>
<div class="field"><label>Data fine contratto</label><input id="eEnd" type="date" readonly></div>
<div class="field"><label>CCNL / Inquadramento</label><input id="eLevel" placeholder="Es. Commercio, livello 4"></div>
<div class="field"><label>RAL (€)</label><input id="eRal" type="number" min="0" step="100"></div>
<div class="field"><label>Ore al giorno (CCNL)</label><select id="eDailyHours"><option value="">Seleziona</option><option value="4">4 ore/giorno</option><option value="5">5 ore/giorno</option><option value="6">6 ore/giorno</option><option value="8">8 ore/giorno (full time)</option></select></div><div class="field"><label>Ore settimanali</label><input id="eHours" type="number" min="0" max="60"></div>
<div class="field"><label>Stato</label><select id="eStatus"><option>Attivo</option><option>In prova</option><option>Sospeso</option><option>Licenziato</option></select></div>
<div class="field wide"><label>Note</label><textarea id="eNotes" rows="2"></textarea></div></div><div class="actions"><button class="btn" type="submit">Salva dipendente</button><button class="btn light" type="button" onclick="closeModal('employeeModal')">Annulla</button></div></form></div></div>

<div class="modal" id="contractModal"><div class="modal-box"><div class="modal-head"><h3>Nuovo contratto</h3><button class="close" onclick="closeModal('contractModal')">Chiudi</button></div>
<form id="contractForm"><div class="form-grid"><div class="field"><label>Dipendente *</label><select id="cEmployee" required></select></div><div class="field"><label>Tipologia ctr *</label><select id="cType" required><option value="">Seleziona tipologia</option><option>Co.co.co.</option><option>CCNL</option></select></div><div class="field"><label>Durata ctr *</label><select id="cDurationType" required onchange="toggleContractDuration()"><option value="">Seleziona durata</option><option>Indeterminato</option><option>Determinato</option></select></div><div class="field" id="contractMonthsField" style="display:none"><label>Durata in mesi *</label><input id="cMonths" type="number" min="1" max="120" step="1" placeholder="Es. 6" oninput="updateContractEndDate()"></div><div class="field"><label>CCNL / Inquadramento</label><input id="cLevel" placeholder="Es. commercio, livello 4"></div><div class="field"><label>Data inizio</label><input id="cStart" type="date" onchange="updateContractEndDate()"></div><div class="field"><label>Data fine</label><input id="cEnd" type="date" readonly></div><div class="field"><label>RAL (€)</label><input id="cRal" type="number" min="0" step="100"></div><div class="field"><label>Ore settimanali</label><input id="cHours" type="number" min="0" max="60"></div><div class="field"><label>Stato</label><select id="cStatus"><option>Attivo</option><option>In scadenza</option><option>Concluso</option></select></div></div><div class="actions"><button class="btn" type="submit">Salva contratto</button></div></form></div></div>

<div class="modal" id="leaveModal"><div class="modal-box"><div class="modal-head"><h3>Nuova richiesta</h3><button class="close" onclick="closeModal('leaveModal')">Chiudi</button></div>
<form id="leaveForm"><div class="form-grid"><div class="field"><label>Dipendente *</label><select id="lEmployee" required></select></div><div class="field"><label>Tipo richiesta</label><select id="lType"><option>Ferie</option><option>Permesso</option><option>Malattia</option><option>ROL</option><option>Congedo</option></select></div><div class="field"><label>Stato</label><select id="lStatus"><option>In attesa</option><option>Approvata</option><option>Rifiutata</option></select></div><div class="field"><label>Dal *</label><input id="lFrom" type="date" required></div><div class="field"><label>Al *</label><input id="lTo" type="date" required></div><div class="field"><label>Giornate / ore</label><input id="lQuantity" placeholder="Es. 2 giorni / 4 ore"></div><div class="field wide"><label>Motivazione / note</label><textarea id="lNotes" rows="2"></textarea></div></div><div class="actions"><button class="btn" type="submit">Registra richiesta</button></div></form></div></div>

<div class="modal" id="documentModal"><div class="modal-box"><div class="modal-head"><h3>Registra documento</h3><button class="close" onclick="closeModal('documentModal')">Chiudi</button></div>
<form id="documentForm"><div class="form-grid"><div class="field"><label>Dipendente *</label><select id="dEmployee" required></select></div><div class="field"><label>Tipo documento</label><select id="dType"><option>Contratto</option><option>Documento identità</option><option>Codice fiscale</option><option>Busta paga</option><option>Certificato</option><option>Altro</option></select></div><div class="field"><label>Data documento</label><input id="dDate" type="date"></div><div class="field wide"><label>Nome / riferimento documento *</label><input id="dName" required placeholder="Es. Contratto firmato 2026"></div><div class="field wide"><label>Allega file (PDF, Word o immagine)</label><input id="dFile" type="file" accept=".pdf,.doc,.docx,.jpg,.jpeg,.png"></div><div class="field wide"><label>Note</label><textarea id="dNotes" rows="2"></textarea></div></div><div class="actions"><button class="btn" type="submit">Registra documento</button></div></form></div></div>

<script src="https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/jspdf@2.5.1/dist/jspdf.umd.min.js"></script>
<script>
const KEY='homeadvisor_hr_v1';
let db=JSON.parse(localStorage.getItem(KEY)||'{"employees":[],"contracts":[],"leaves":[],"documents":[]}');
db.attendance=db.attendance||[];
function save(){localStorage.setItem(KEY,JSON.stringify(db));renderAll();if(window.ailcafPersistEmployees)window.ailcafPersistEmployees().catch(e=>console.error('Sincronizzazione dipendenti:',e))}
function esc(v){return String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function showView(id){document.querySelectorAll('.view').forEach(x=>x.classList.toggle('active',x.id===id));document.querySelectorAll('nav button').forEach(x=>x.classList.toggle('active',x.dataset.view===id));renderAll()}
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>showView(b.dataset.view));
function openModal(id){document.getElementById(id).classList.add('open')}
function closeModal(id){document.getElementById(id).classList.remove('open')}
function empName(id){let e=db.employees.find(x=>x.id===id);return e?e.name+' '+e.surname:'Dipendente non presente'}
function isFired(e){return !!e&&['Licenziato','Cessato'].includes(e.status)}
function activeEmployees(){return db.employees.filter(e=>!isFired(e))}
function setEmployeeStatus(id,st){let e=db.employees.find(x=>x.id===id);if(!e)return;if(st==='Licenziato'&&!confirm('Segnare '+e.surname+' '+e.name+' come LICENZIATO? Verrà nascosto ed escluso da calcoli, simulatore e dashboard.'))return;e.status=st;save()}
function options(id){document.getElementById(id).innerHTML='<option value="">Seleziona dipendente</option>'+activeEmployees().map(e=>'<option value="'+e.id+'">'+esc(e.surname+' '+e.name)+'</option>').join('')}
function syncAreaFromRole(){let role=document.getElementById('eRole').value;let central=['Operatore telefonico','Supervisore','Segretaria','Centralinista','Operatore Call Center','Responsabile Centralino','Addetto Back Office','Responsabile Back Office','HR','Amministrazione','Dipendente Ufficio'];document.getElementById('eArea').value=central.includes(role)?'Dipendente Ufficio':role==='Dipendente CAF'?'Dipendente CAF':(role?'Rete Vendita':'')}
function toggleEmployeeDuration(){let fixed=eDurationType.value==='Determinato';employeeMonthsField.style.display=fixed?'block':'none';eMonths.required=fixed;if(!fixed){eMonths.value='';eEnd.value=''}}
function updateEmployeeEndDate(){let start=eStart.value;let months=parseInt(eMonths.value,10);if(eDurationType.value!=='Determinato'||!start||!months||months<1){eEnd.value='';return}let d=new Date(start+'T12:00:00');let day=d.getDate();d.setDate(1);d.setMonth(d.getMonth()+months);let last=new Date(d.getFullYear(),d.getMonth()+1,0).getDate();d.setDate(Math.min(day,last));eEnd.value=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
function openEmployee(id){document.getElementById('employeeForm').reset();document.getElementById('eId').value='';document.getElementById('employeeModalTitle').textContent=id?'Modifica dipendente':'Nuovo dipendente';if(id){let e=db.employees.find(x=>x.id===id);if(!e)return;ensureOfficeOption(e.office||'');for(let [k,v] of Object.entries({eName:e.name,eSurname:e.surname,eTax:e.tax,eEmail:e.email,ePhone:e.phone,eAddress:e.address,eCivic:e.civic,eCap:e.cap,eCity:e.city,eProvince:e.province,eOffice:e.office,eOfficePhone:e.officePhone,eOfficeEmail:e.officeEmail,eOfficeAddress:e.officeAddress,eArea:e.area,eRole:e.role,eAccess:e.access,eStart:e.start,eContractType:e.contractType,eDurationType:e.durationType,eMonths:e.months,eEnd:e.end,eLevel:e.level,eRal:e.ral,eDailyHours:e.dailyHours,eHours:e.hours,eStatus:e.status,eNotes:parseAccountNotes(e.notes).text,eId:e.id}))document.getElementById(k).value=v||'';fillOfficeContacts(false)}toggleEmployeeDuration();updateEmployeeEndDate();openModal('employeeModal')}
function toggleContractDuration(){let fixed=document.getElementById('cDurationType').value==='Determinato';let field=document.getElementById('contractMonthsField');let months=document.getElementById('cMonths');field.style.display=fixed?'block':'none';months.required=fixed;if(!fixed){months.value='';document.getElementById('cEnd').value=''}}
function updateContractEndDate(){let start=document.getElementById('cStart').value;let months=parseInt(document.getElementById('cMonths').value,10);if(document.getElementById('cDurationType').value!=='Determinato'||!start||!months||months<1){document.getElementById('cEnd').value='';return}let d=new Date(start+'T12:00:00');let day=d.getDate();d.setDate(1);d.setMonth(d.getMonth()+months);let last=new Date(d.getFullYear(),d.getMonth()+1,0).getDate();d.setDate(Math.min(day,last));document.getElementById('cEnd').value=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
function openContract(){if(!db.employees.length){alert('Inserisci prima un dipendente.');return}options('cEmployee');document.getElementById('contractForm').reset();openModal('contractModal')}
function openLeave(){if(!db.employees.length){alert('Inserisci prima un dipendente.');return}options('lEmployee');document.getElementById('leaveForm').reset();openModal('leaveModal')}
function openDocument(){if(!db.employees.length){alert('Inserisci prima un dipendente.');return}options('dEmployee');document.getElementById('documentForm').reset();openModal('documentModal')}
function money(v){return new Intl.NumberFormat('it-IT',{style:'currency',currency:'EUR'}).format(Number.isFinite(v)?v:0)}
db.rolePayroll=db.rolePayroll||{};
function payrollParams(){return {gross:pGross.value,months:pMonths.value,employeeRate:pEmployeeRate.value,taxRate:pTaxRate.value,localRate:pLocalRate.value,employerRate:pEmployerRate.value,inailRate:pInailRate.value,tfrRate:pTfrRate.value}}
function applyPayrollParams(p){if(!p)return;pGross.value=p.gross??pGross.value;pMonths.value=p.months??pMonths.value;pEmployeeRate.value=p.employeeRate??pEmployeeRate.value;pTaxRate.value=p.taxRate??pTaxRate.value;pLocalRate.value=p.localRate??pLocalRate.value;pEmployerRate.value=p.employerRate??pEmployerRate.value;pInailRate.value=p.inailRate??pInailRate.value;pTfrRate.value=p.tfrRate??pTfrRate.value;calculatePayroll()}
function loadPayrollEmployee(){let e=db.employees.find(x=>x.id===pEmployee.value);if(!e)return;const pr=document.getElementById('pRole');if(pr&&[...pr.options].some(o=>o.value===e.role))pr.value=e.role;const pd=document.getElementById('pDailyHours');if(pd&&e.dailyHours)pd.value=e.dailyHours;if(e.ral&&Number(e.ral)>0){pGross.value=(Number(e.ral)/Number(pMonths.value)).toFixed(2)}else if(e.contractType){pGross.value='';}calculatePayroll()}
function calculatePayroll(){
 const el=id=>document.getElementById(id); if(!el('pGross'))return;
 const grossFT=Math.max(0,Number(pGross.value)||0),months=Number(pMonths.value)||12;
 const daily=Number(el('pDailyHours')?.value)||8, pct=daily/8;
 const days=Math.max(1,Number(el('pWorkDays')?.value)||22);
 const contractHours=daily*days;
 const worked=el('pWorkedHours')?.value!==''&&el('pWorkedHours')?.value!=null?Math.max(0,Number(el('pWorkedHours').value)||0):contractHours;
 const ferie=Math.max(0,Number(el('pVacationHours')?.value)||0),permessi=Math.max(0,Number(el('pPermitHours')?.value)||0);
 const hourly=contractHours?grossFT*pct/contractHours:0;
 const grossMonth=grossFT*pct;
 const annual=grossMonth*months;
 const emp=annual*(Number(pEmployeeRate.value)||0)/100;
 const taxable=Math.max(0,annual-emp);
 const tax=taxable*(Number(pTaxRate.value)||0)/100,local=taxable*(Number(pLocalRate.value)||0)/100;
 const net=annual-emp-tax-local;
 const employer=annual*(Number(pEmployerRate.value)||0)/100,inail=annual*(Number(pInailRate.value)||0)/100,tfr=annual*(Number(pTfrRate.value)||0)/100;
 const cost=annual+employer+inail+tfr;
 const set=(id,v)=>{const e=el(id);if(e)e.textContent=v};
 set('pNetMonthly',money(net/months));set('pNetAnnual',money(net));set('pCostMonthly',money(cost/12));set('pCostAnnual',money(cost));set('pGrossAnnual',money(annual));set('pEmployeeContrib',money(emp));set('pTax',money(tax));set('pLocal',money(local));set('pEmployerContrib',money(employer));set('pInail',money(inail));set('pTfr',money(tfr));
 set('pGrossMonth',money(grossMonth));set('pPartTimeNote',daily+' ore/giorno · '+Math.round(pct*100)+'% di full-time · '+contractHours+' h contratto/mese');
 const role=el('pRole')?.value||'',ccnl=el('pCcnl')?.value||'';
 const rows=[['Ruolo / CCNL',role+' · '+ccnl],['Ore contratto mese',contractHours+' h ('+daily+' h × '+days+' giorni)'],['Ore lavorate mese',worked+' h'],['Ferie mese',ferie+' h · '+money(ferie*hourly)+' (retribuite, incluse nel lordo)'],['Permessi mese',permessi+' h · '+money(permessi*hourly)+' (inclusi nel lordo)'],['Paga oraria lorda',money(hourly)],['Lordo mese',money(grossMonth)],['Contributi dipendente mese','− '+money(emp/months)],['IRPEF stimata mese','− '+money(tax/months)],['Addizionali stimate mese','− '+money(local/months)],['NETTO MESE',money(net/months)],['TFR accantonato mese',money(tfr/months)],['Costo azienda mese',money(cost/12)]];
 const bd=el('pBreakdown');if(bd)bd.innerHTML=rows.map(r=>'<tr><td>'+esc(r[0])+'</td><td style="text-align:right"><b>'+esc(r[1])+'</b></td></tr>').join('');
}
document.getElementById('employeeForm').onsubmit=e=>{e.preventDefault();if(eDurationType.value==='Determinato'&&(!eMonths.value||Number(eMonths.value)<1)){alert('Inserisci la durata del contratto in mesi.');return}updateEmployeeEndDate();let id=document.getElementById('eId').value;let isNew=!id;let obj={id:id||crypto.randomUUID(),name:eName.value.trim(),surname:eSurname.value.trim(),tax:eTax.value,email:eEmail.value.trim(),phone:ePhone.value.trim(),address:eAddress.value,civic:eCivic.value,cap:eCap.value,city:eCity.value,province:eProvince.value,office:eOffice.value,officePhone:eOfficePhone.value.trim(),officeEmail:eOfficeEmail.value.trim(),officeAddress:eOfficeAddress.value,area:eArea.value,role:eRole.value,access:eAccess.value,start:eStart.value,contractType:eContractType.value,durationType:eDurationType.value,months:eDurationType.value==='Determinato'?Number(eMonths.value):null,end:eEnd.value,level:eLevel.value,ral:eRal.value,dailyHours:eDailyHours.value,hours:eHours.value,status:eStatus.value,notes:writeAccountNotes(eNotes.value,employeeAccount(db.employees.find(x=>x.id===id)||{}))};let i=db.employees.findIndex(x=>x.id===id);if(i>=0)db.employees[i]=obj;else db.employees.push(obj);closeModal('employeeModal');save()};
document.getElementById('contractForm').onsubmit=e=>{e.preventDefault();if(cDurationType.value==='Determinato'&&(!cMonths.value||Number(cMonths.value)<1)){alert('Inserisci la durata del contratto in mesi.');return}updateContractEndDate();db.contracts.push({id:crypto.randomUUID(),employee:cEmployee.value,type:cType.value,durationType:cDurationType.value,months:cDurationType.value==='Determinato'?Number(cMonths.value):null,level:cLevel.value,start:cStart.value,end:cEnd.value,ral:cRal.value,hours:cHours.value,status:cStatus.value});closeModal('contractModal');save()};
document.getElementById('leaveForm').onsubmit=e=>{e.preventDefault();db.leaves.push({id:crypto.randomUUID(),employee:lEmployee.value,type:lType.value,status:lStatus.value,from:lFrom.value,to:lTo.value,quantity:lQuantity.value,notes:lNotes.value,created:new Date().toISOString()});closeModal('leaveModal');save()};
document.getElementById('documentForm').onsubmit=async e=>{e.preventDefault();const file=document.getElementById('dFile').files[0];let fileData=null,fileName='';if(file){if(file.size>1500000){alert('File troppo grande: massimo 1,5 MB in questa versione.');return}fileData=await new Promise((resolve,reject)=>{const reader=new FileReader();reader.onload=()=>resolve(reader.result);reader.onerror=reject;reader.readAsDataURL(file)});fileName=file.name}db.documents.push({id:crypto.randomUUID(),employee:dEmployee.value,type:dType.value,date:dDate.value,name:dName.value,notes:dNotes.value,fileData,fileName});closeModal('documentModal');save()};
function del(arr,id,label){if(!confirm('Eliminare '+label+'?'))return;if(arr==='employees'){let e=db.employees.find(x=>x.id===id);if(e){try{let t=JSON.parse(localStorage.getItem('ailcaf_hr_deleted')||'[]');t.push((e.name+'|'+e.surname).toLowerCase());localStorage.setItem('ailcaf_hr_deleted',JSON.stringify(t))}catch(_){}}if(window.ailcafDeleteEmployee)window.ailcafDeleteEmployee(id).catch(err=>alert('Eliminato qui, ma non dal database: '+err.message))}db[arr]=db[arr].filter(x=>x.id!==id);save()}
function status(s){let cl=s==='Attivo'||s==='Approvata'?'green':s==='In attesa'||s==='In prova'||s==='In scadenza'?'orange':s==='Rifiutata'||s==='Cessato'||s==='Licenziato'?'red':'';return '<span class="pill '+cl+'">'+esc(s)+'</span>'}
function renderEmployees(){let q=(document.getElementById('employeeSearch')?.value||'').toLowerCase();let showF=document.getElementById('showFired')?.checked;let rows=db.employees.filter(e=>(showF||!isFired(e))&&(()=>{const oc=officeContactsFor(e);return (e.name+' '+e.surname+' '+e.area+' '+e.role+' '+e.access+' '+e.office+' '+(e.phone||'')+' '+(e.email||'')+' '+oc.phone+' '+oc.email+' '+(e.status||'')).toLowerCase().includes(q)})()).sort((a,b)=>{const ia=ROLE_ORDER.indexOf(a.role),ib=ROLE_ORDER.indexOf(b.role);return (ia<0?99:ia)-(ib<0?99:ib)||(a.surname+a.name).localeCompare(b.surname+b.name,'it')});
 const contact=(v,type)=>v?'<a class="contact-link" href="'+type+':'+esc(String(v).replace(/\s/g,''))+'">'+esc(v)+'</a>':'<span class="note">da inserire</span>';
 document.getElementById('employeeTable').innerHTML=rows.length?'<table><thead><tr><th>Nome e cognome</th><th>Cellulare / Email</th><th>Ruolo</th><th>Ufficio di competenza</th><th>Contatti ufficio</th><th>Stato</th><th>Azioni</th></tr></thead><tbody>'+rows.map(e=>{const oc=officeContactsFor(e);return '<tr'+(isFired(e)?' style="opacity:.55"':'')+'><td><b>'+esc(e.surname+' '+e.name)+'</b>'+(isFired(e)?' <span class="pill red">Licenziato</span>':'')+'<br><span class="note">'+esc(e.area||'Rete Vendita')+' · '+esc(e.access||'Dipendente')+'</span></td><td>'+contact(e.phone,'tel')+'<br>'+contact(e.email,'mailto')+'</td><td>'+esc(e.role)+'</td><td><b>'+esc(e.office||'Da assegnare')+'</b>'+(oc.address?'<br><span class="note">'+esc(oc.address)+'</span>':'')+'</td><td>'+contact(oc.phone,'tel')+'<br>'+contact(oc.email,'mailto')+'</td><td>'+status(e.status)+'</td><td><div class="actions">'+(window.ailcafReadOnlyFull?'':'<button class="btn light small" onclick="openEmployee(&quot;'+e.id+'&quot;)">Modifica</button>'+(!isFired(e)&&(ROLE_ORDER.includes(e.role)||['Admin','Super Admin'].includes(e.access))&&!window.ailcafReadOnlyFull?'<button class="btn orange small" onclick="sendCredentials(&quot;'+e.id+'&quot;)">Invia credenziali</button>':'')+(isFired(e)?'<button class="btn light small" onclick="setEmployeeStatus(&quot;'+e.id+'&quot;,&quot;Attivo&quot;)">Riattiva</button>':'<button class="btn light small" onclick="setEmployeeStatus(&quot;'+e.id+'&quot;,&quot;Licenziato&quot;)">Licenzia</button>')+'<button class="btn danger small" onclick="del(&quot;employees&quot;,&quot;'+e.id+'&quot;,&quot;dipendente&quot;)">Elimina</button>')+'</div></td></tr>'}).join('')+'</tbody></table>':'<div class="empty">Nessun dipendente trovato. Usa “Aggiungi dipendente” per iniziare.</div>'}
function renderContracts(){let el=document.getElementById('contractTable');el.innerHTML=db.contracts.length?'<table><thead><tr><th>Dipendente</th><th>Tipologia</th><th>Inquadramento</th><th>Inizio / Fine</th><th>RAL</th><th>Stato</th><th></th></tr></thead><tbody>'+db.contracts.map(c=>'<tr><td>'+esc(empName(c.employee))+'</td><td>'+esc(c.type)+'</td><td>'+esc(c.level)+'</td><td>'+esc(c.start)+' / '+esc(c.end)+'</td><td>'+ (c.ral?'€ '+esc(c.ral):'—')+'</td><td>'+status(c.status)+'</td><td><button class="btn danger small" onclick="del(&quot;contracts&quot;,&quot;'+c.id+'&quot;,&quot;contratto&quot;)">Elimina</button></td></tr>').join('')+'</tbody></table>':'<div class="empty">Nessun contratto registrato.</div>'}
function renderLeaves(){let el=document.getElementById('leaveTable');el.innerHTML=db.leaves.length?'<table><thead><tr><th>Dipendente</th><th>Tipo</th><th>Periodo</th><th>Quantità</th><th>Stato</th><th>Azioni</th></tr></thead><tbody>'+db.leaves.map(l=>'<tr><td>'+esc(empName(l.employee))+'</td><td>'+esc(l.type)+'</td><td>'+esc(l.from)+' → '+esc(l.to)+'</td><td>'+esc(l.quantity)+'</td><td>'+status(l.status)+'</td><td><div class="actions"><button class="btn light small" onclick="setLeave(&quot;'+l.id+'&quot;,&quot;Approvata&quot;)">Approva</button><button class="btn light small" onclick="setLeave(&quot;'+l.id+'&quot;,&quot;Rifiutata&quot;)">Rifiuta</button><button class="btn danger small" onclick="del(&quot;leaves&quot;,&quot;'+l.id+'&quot;,&quot;richiesta&quot;)">Elimina</button></div></td></tr>').join('')+'</tbody></table>':'<div class="empty">Nessuna richiesta registrata.</div>'}
function setLeave(id,s){let l=db.leaves.find(x=>x.id===id);if(l){l.status=s;save()}}
function downloadDataUrl(data,name){if(!data){alert('Nessun file allegato.');return}const a=document.createElement('a');a.href=data;a.download=name||'documento';document.body.appendChild(a);a.click();a.remove()}
function makePdf(title,lines,fileName){if(!window.jspdf?.jsPDF){alert('Generatore PDF non caricato. Ricarica la pagina.');return null}const doc=new window.jspdf.jsPDF();doc.setFont('helvetica','bold');doc.setFontSize(18);doc.setTextColor(23,63,112);doc.text('AILCAF',18,20);doc.setFontSize(14);doc.text(title,18,32);doc.setFont('helvetica','normal');doc.setFontSize(10);let y=44;lines.forEach(([k,v])=>{const wrapped=doc.splitTextToSize(String(k)+': '+String(v??'—'),174);if(y+wrapped.length*6>280){doc.addPage();y=20}doc.text(wrapped,18,y);y+=wrapped.length*6+3});doc.save(fileName);return doc}
function renderDocuments(){let el=document.getElementById('documentTable');el.innerHTML='<table><thead><tr><th>Dipendente</th><th>Documenti</th><th>Contratti</th><th>Buste paga</th></tr></thead><tbody>'+activeEmployees().map(e=>{const docs=db.documents.filter(d=>d.employee===e.id&&!['Busta paga','Contratto'].includes(d.type));const contracts=db.contracts.filter(c=>c.employee===e.id);const pays=db.documents.filter(d=>d.employee===e.id&&d.type==='Busta paga');const list=(arr,kind)=>arr.length?arr.map(x=>'<div style="margin:5px 0">'+esc(x.name||kind+' '+(x.start||x.date||''))+(x.fileData?' <button class="btn light small" onclick="downloadDataUrl(\''+x.fileData+'\',\''+esc(x.fileName||x.name||'documento')+'\')">Scarica</button>':'')+(kind==='Contratto'?' <button class="btn light small" onclick="downloadContractPdf(\''+x.id+'\')">Scarica PDF</button>':'')+'</div>').join(''):'<span class="note">—</span>';return '<tr><td><b>'+esc(e.surname+' '+e.name)+'</b></td><td>'+list(docs,'Documento')+'</td><td>'+list(contracts,'Contratto')+'</td><td>'+list(pays,'Busta paga')+'</td></tr>'}).join('')+'</tbody></table>'}
function downloadContractPdf(id){const c=db.contracts.find(x=>x.id===id);if(!c)return;const e=db.employees.find(x=>x.id===c.employee);makePdf('Riepilogo contratto',[['Dipendente',e?e.name+' '+e.surname:''],['Tipologia',c.type],['Durata',c.durationType],['Inquadramento',c.level],['Inizio',c.start],['Fine',c.end],['RAL',c.ral],['Ore settimanali',c.hours],['Stato',c.status]],'Contratto.pdf')}
function generatePayrollPdf(){const id=document.getElementById('pEmployee').value;if(!id){alert('Seleziona il dipendente prima di generare la busta paga.');return}const e=db.employees.find(x=>x.id===id);const lines=[['Dipendente',e.name+' '+e.surname],['Codice fiscale',e.tax],['Periodo',new Date().toLocaleDateString('it-IT',{month:'long',year:'numeric'})],['Lordo mensile',pGross.value+' €'],['Mensilità',pMonths.value],['Netto mensile stimato',document.getElementById('pNetMonthly').textContent],['Nota','Simulazione indicativa, non cedolino ufficiale.']];const pdf=makePdf('Simulazione busta paga',lines,'Busta_paga_'+e.surname+'.pdf');if(!pdf)return;db.documents.push({id:crypto.randomUUID(),employee:id,type:'Busta paga',date:new Date().toISOString().slice(0,10),name:'Busta paga simulata - '+new Date().toLocaleDateString('it-IT',{month:'long',year:'numeric'}),notes:'Simulazione indicativa, non cedolino ufficiale.',fileData:pdf.output('datauristring'),fileName:'Busta_paga_'+e.surname+'.pdf'});save();alert('PDF archiviato nella scheda documentale di '+e.name+' '+e.surname+'.')}
// ===== Reparti, ruoli, provvigioni, simulatore Rete Vendita =====
const ROLE_ORDER=['Family Advisor','Dipendente CAF','Local Manager','Regional Manager','Direttore Sviluppo Rete (DS Rete)','Direttore Sviluppo CAF (DS CAF)','Direttore Commerciale Utility (DC Utility)','Direttore Sviluppo Extra Utility (DS Extra Utility)','Direttore Commerciale Extra Utility (DC Extra Utility)','Direttore Commerciale CAF (DC CAF)','Direttrice CAF','Direttore Vendite (DV)','Direttore Generale (DG)','Presidente (PRES)'];
// Valori dal piano compensi completo + riepilogo fissi/bonus Family/Local.
// Reparti: DC/DS CAF solo Card; DC/DS Extra Utility solo Extra Utility; DC Utility/DS Rete solo Utility;
// Local, Family, Regional, DV, DG, PRES su tutto (Utility + Extra Utility + Card).
const DEFAULT_COMMISSIONS={
 'Family Advisor':{fisso:700,soglia:51,fissoSopra:900,utility:6,utilitySopra:9,eu:50,euObj:50,cardSilver:10,cardGold:15,cardPlatinum:20,cardBusiness:25},
 'Dipendente CAF':{fisso:0,soglia:0,fissoSopra:0,utility:0,utilitySopra:0,eu:0,euObj:0,cardSilver:10,cardGold:15,cardPlatinum:20,cardBusiness:25},
 'Local Manager':{fisso:700,soglia:101,fissoSopra:900,utility:2.5,utilitySopra:5,eu:10,euObj:10,cardSilver:5,cardGold:6,cardPlatinum:7,cardBusiness:8},
 'Regional Manager':{fisso:1000,soglia:1500,fissoSopra:1500,utility:1.5,utilitySopra:3,eu:5,euObj:5,cardSilver:3,cardGold:3,cardPlatinum:3,cardBusiness:3},
 'Direttore Sviluppo Rete (DS Rete)':{fisso:2000,soglia:0,fissoSopra:2000,utility:1.5,utilitySopra:1.5,eu:0,euObj:0,cardSilver:0,cardGold:0,cardPlatinum:0,cardBusiness:0},
 'Direttore Sviluppo CAF (DS CAF)':{fisso:1500,soglia:0,fissoSopra:1500,utility:0,utilitySopra:0,eu:0,euObj:0,cardSilver:4,cardGold:4,cardPlatinum:4,cardBusiness:4},
 'Direttore Commerciale Utility (DC Utility)':{fisso:2500,soglia:0,fissoSopra:2500,utility:2,utilitySopra:2,eu:0,euObj:0,cardSilver:0,cardGold:0,cardPlatinum:0,cardBusiness:0},
 'Direttore Sviluppo Extra Utility (DS Extra Utility)':{fisso:1500,soglia:0,fissoSopra:1500,utility:0,utilitySopra:0,eu:20,euObj:40,cardSilver:0,cardGold:0,cardPlatinum:0,cardBusiness:0},
 'Direttore Commerciale Extra Utility (DC Extra Utility)':{fisso:2500,soglia:0,fissoSopra:2500,utility:0,utilitySopra:0,eu:20,euObj:40,cardSilver:0,cardGold:0,cardPlatinum:0,cardBusiness:0},
 'Direttore Commerciale CAF (DC CAF)':{fisso:2500,soglia:0,fissoSopra:2500,utility:0,utilitySopra:0,eu:0,euObj:0,cardSilver:7,cardGold:7,cardPlatinum:7,cardBusiness:7},
 'Direttrice CAF':{fisso:0,soglia:0,fissoSopra:0,utility:0,utilitySopra:0,eu:0,euObj:0,cardSilver:0,cardGold:0,cardPlatinum:0,cardBusiness:0},
 'Direttore Vendite (DV)':{fisso:1500,soglia:0,fissoSopra:1500,utility:1.5,utilitySopra:1.5,eu:0,euObj:0,cardSilver:3,cardGold:3,cardPlatinum:3,cardBusiness:3},
 'Direttore Generale (DG)':{fisso:5000,soglia:0,fissoSopra:5000,utility:5,utilitySopra:5,eu:15,euObj:15,cardSilver:5,cardGold:5,cardPlatinum:5,cardBusiness:5},
 'Presidente (PRES)':{fisso:1500,soglia:0,fissoSopra:1500,utility:1.5,utilitySopra:1.5,eu:8,euObj:8,cardSilver:3,cardGold:3,cardPlatinum:3,cardBusiness:3}
};
db.commissions=db.commissions||{};
if(!localStorage.getItem('ailcaf_hr_commissions_v3')){db.commissions={};localStorage.setItem('ailcaf_hr_commissions_v3','1');}
ROLE_ORDER.forEach(r=>{db.commissions[r]=Object.assign({},DEFAULT_COMMISSIONS[r],db.commissions[r]||{})});
// Fissi direttori (Damiano 30/12): Direttori Sviluppo 1.500 €, Direttori Commerciali 2.500 €, tutti i reparti.
// Correzione una tantum anche sulle provvigioni già salvate nel browser, senza toccare le altre modifiche.
if(!localStorage.getItem('ailcaf_hr_commissions_v4')){
 ['Direttore Sviluppo CAF (DS CAF)','Direttore Sviluppo Extra Utility (DS Extra Utility)'].forEach(r=>{db.commissions[r].fisso=1500;db.commissions[r].fissoSopra=1500});
 db.commissions['Direttore Sviluppo Rete (DS Rete)'].fisso=2000;db.commissions['Direttore Sviluppo Rete (DS Rete)'].fissoSopra=2000;
 ['Direttore Commerciale Utility (DC Utility)','Direttore Commerciale Extra Utility (DC Extra Utility)','Direttore Commerciale CAF (DC CAF)'].forEach(r=>{db.commissions[r].fisso=2500;db.commissions[r].fissoSopra=2500});
 localStorage.setItem('ailcaf_hr_commissions_v4','1');localStorage.setItem(KEY,JSON.stringify(db));
}
// Matteo Cinti DS Rete: fisso 2.000 € (Damiano 30/12); gli altri DS restano 1.500 €.
if(!localStorage.getItem('ailcaf_hr_commissions_v5')){
 db.commissions['Direttore Sviluppo Rete (DS Rete)'].fisso=2000;db.commissions['Direttore Sviluppo Rete (DS Rete)'].fissoSopra=2000;
 localStorage.setItem('ailcaf_hr_commissions_v5','1');localStorage.setItem(KEY,JSON.stringify(db));
}
let payrollDept='Rete Vendita';
function deptOf(e){
 if(!e)return payrollDept;
 if(e.area==='Dipendente Ufficio'||e.area==='Dipendente CAF'||e.area==='Rete Vendita')return e.area;
 if(e.role==='Dipendente CAF'||e.role==='Direttrice CAF')return 'Dipendente CAF';
 if(ROLE_ORDER.includes(e.role)||e.area==='Rete')return 'Rete Vendita';
 return 'Dipendente Ufficio';
}
function setPayrollDept(d){
 payrollDept=d;
 document.getElementById('deptBtnUfficio').className='btn '+(d==='Dipendente Ufficio'?'orange':'light');
 document.getElementById('deptBtnCaf').className='btn '+(d==='Dipendente CAF'?'orange':'light');
 document.getElementById('deptBtnRete').className='btn '+(d==='Rete Vendita'?'orange':'light');
 document.getElementById('retePanel').style.display=d==='Rete Vendita'?'':'none';
 document.getElementById('hoursPanel').style.display=d==='Rete Vendita'?'none':'';
 const pp=document.getElementById('payrollParamsPanel');if(pp)pp.style.display=d==='Rete Vendita'?'none':'';
 document.getElementById('deptNote').textContent=d==='Rete Vendita'
  ?'Rete Vendita: selezionare consulente e mese di riferimento.'
  :d==='Dipendente CAF'?'Dipendente CAF: contratto nazionale, assegna ore lavorate e ferie del mese nel calendario, busta paga CCNL sotto.':'Dipendente Ufficio (Operatore telefonico, Supervisore, Segretaria): CCNL a 4, 5 o 6 ore al giorno, assegna le ore fatte ogni giorno, busta paga nazionale sotto.';const pill=document.getElementById('ccnlDeptPill');if(pill)pill.textContent=d;const pr2=document.getElementById('pRole');if(pr2&&d==='Dipendente CAF')pr2.value='Dipendente CAF';
 refreshDeptEmployees();loadDeptEmployee();
}
function refreshDeptEmployees(){
 const sel=document.getElementById('deptEmployee');if(!sel)return;const cur=sel.value;
 const list=activeEmployees().filter(e=>deptOf(e)===payrollDept).sort((a,b)=>{const ia=ROLE_ORDER.indexOf(a.role),ib=ROLE_ORDER.indexOf(b.role);return (ia<0?99:ia)-(ib<0?99:ib)||(a.surname+a.name).localeCompare(b.surname+b.name,'it')});
 sel.innerHTML='<option value="">Seleziona nome</option>'+list.map(e=>'<option value="'+e.id+'">'+esc(e.surname+' '+e.name)+' · '+esc(e.role||'')+'</option>').join('');
 if(list.some(e=>e.id===cur))sel.value=cur;
}
function loadDeptEmployee(){
 const e=db.employees.find(x=>x.id===document.getElementById('deptEmployee').value);
 document.getElementById('deptRole').value=e?(e.role||''):'';
 const isLocal=!!(e&&e.role==='Local Manager');document.getElementById('localPersonalFields').style.display=isLocal?'':'none';
 const teamHead=document.getElementById('localTeamHead');const isRegional=!!(e&&e.role==='Regional Manager');
 teamHead.style.display=(isLocal||isRegional)?'':'none';
 teamHead.innerHTML='<span style="font-size:16px;font-weight:900;text-transform:uppercase;letter-spacing:.6px;opacity:1">'+(isLocal?'2 · Rete':'Rete')+'</span><span class="obj-label">Numeri fatti</span>';
 const role=e?e.role:'';const showObj=['Family Advisor','Local Manager','Regional Manager','Dipendente CAF'].includes(role);
 const ot=document.getElementById('objectivesTable');if(ot)ot.style.display=showObj?'':'none';
 document.querySelectorAll('.obj-pers-row').forEach(r=>r.style.display=isLocal?'':'none');
 const ogp=document.getElementById('objGroupPers');if(ogp)ogp.style.display=isLocal?'':'none';
 const ogr=document.getElementById('objGroupRete');if(ogr)ogr.style.display=isLocal?'':'none';
 if(e){const p=document.getElementById('pEmployee');if(p){p.value=e.id;loadPayrollEmployee();}}
 loadObjectives();fillSimulatorFromProduction(e);calcRete();renderDeptHours();
}
//CALC_START
// Obiettivi mensili: impostati manualmente, nessun valore predefinito.
function objectivesFor(role,inp){
 const o=(inp&&inp.obj)||{};const pick=v=>(+v>0?+v:0);
 return {utility:pick(o.utility),eu:pick(o.eu),card:pick(o.card),persUtility:pick(o.persUtility),persEu:pick(o.persEu),persCard:pick(o.persCard)};
}
function computeRete(role,inp,comm){
 const c=comm[role]||{fisso:0,soglia:0,fissoSopra:0,utility:0,utilitySopra:0,eu:0,euObj:0,cardSilver:0,cardGold:0,cardPlatinum:0,cardBusiness:0};
 const ctr=+inp.ctr||0,gettoni=+inp.gettoni||0,eu=+inp.eu||0,uff=+inp.ufficiObj||0,incasso=+inp.incasso||0;
 const cards={Silver:+inp.cardSilver||0,Gold:+inp.cardGold||0,Platinum:+inp.cardPlatinum||0,Business:+inp.cardBusiness||0};
 const cardTot=cards.Silver+cards.Gold+cards.Platinum+cards.Business;
 const eur=v=>'€ '+(Math.round(v*100)/100).toLocaleString('it-IT',{minimumFractionDigits:2,maximumFractionDigits:2});
 const rep=['Dipendente CAF','Direttore Sviluppo CAF (DS CAF)','Direttore Commerciale CAF (DC CAF)'].includes(role)?{Utility:false,'Extra Utility':false,Card:true}
  :role.includes('Extra Utility')?{Utility:false,'Extra Utility':true,Card:false}
  :['Direttore Sviluppo Rete (DS Rete)','Direttore Commerciale Utility (DC Utility)'].includes(role)?{Utility:true,'Extra Utility':false,Card:false}
  :{Utility:true,'Extra Utility':true,Card:true};
 const isLocal=role==='Local Manager';const obj=objectivesFor(role,inp);
 const rows=[];let total=0,group=0,section=0;
 const add=(label,amount)=>{amount=Math.round(amount*100)/100;rows.push([label,amount]);total+=amount;group+=amount;section+=amount};
 const sep=label=>{rows.push([label,null]);group=0};
 const subGroup=label=>{if(group>0)rows.push(['Subtotale '+label,Math.round(group*100)/100]);group=0};
 const bonuses=[];
 const addBonus=(label,amount)=>bonuses.push([label,amount]);
 // --- Local Manager, sezione 1: Personale ---
 if(isLocal){
  const pg=+inp.persGettoni||0,pe=+inp.persEu||0,pc=+inp.persCard||0;
  sep('1 · Personale');section=0;
  const pgRate=(obj.persUtility&&pg>=obj.persUtility)?9:6;if(pg>0)add('Utility personale — '+pg+' × '+eur(pgRate),pg*pgRate);
  if(pe>0)add('Extra Utility personale — '+pe+' × '+eur(50),pe*50);
  if(pc>0)add('Card personale — '+pc+' × '+eur(10),pc*10);
  const persHit=[obj.persUtility&&pg>=obj.persUtility?'Utility':null,obj.persEu&&pe>=obj.persEu?'EU':null,obj.persCard&&pc>=obj.persCard?'Card':null].filter(Boolean);
  if(persHit.length===3)add('Bonus obiettivo personale 3 su 3 — '+persHit.join('+')+' centrati',300);
  else if(persHit.length===2)add('Bonus obiettivo personale 2 su 3 — '+persHit.join('+')+' centrati',200);
  if(obj.persCard&&pc>=obj.persCard)add('Bonus Card personale — obiettivo '+obj.persCard+' Card raggiunto',100);
  if(pe>=Math.min(3,obj.persEu||3))add('Bonus EU personale — obiettivo prodotti raggiunto',100);
  if(section>0)rows.push(['Subtotale Personale',Math.round(section*100)/100]);group=0;
  sep('2 · Rete');section=0;
 }
 // --- Fisso ---
 let fisso=c.fisso||0,fissoWhy='fisso mensile da piano compensi';
 if(isLocal){const hit=obj.utility&&ctr>=obj.utility;fisso=!hit?700:(ctr>=251?1200:ctr>=201?1000:900);fissoWhy=ctr+' contratti rete'+(obj.utility?', obiettivo '+obj.utility+' → '+(hit?'obiettivo centrato':'obiettivo non raggiunto'):', obiettivo non impostato');}
 else if(c.soglia&&obj.utility){const up=ctr>=obj.utility;fisso=up?c.fissoSopra:c.fisso;fissoWhy=ctr+' contratti, obiettivo '+obj.utility+' → '+(up?'obiettivo centrato':'obiettivo non raggiunto');}
 sep('Fisso');
 if(fisso>0)add('Fisso — '+fissoWhy,fisso);
 else add('Fisso — non previsto per questo ruolo, solo provvigioni',0);
 if(!isLocal)subGroup('Fisso');
 // --- Utility ---
 if(rep.Utility){
  const uRate=isLocal?(ctr>=251?c.utilitySopra:c.utility):(c.soglia&&obj.utility&&ctr>=obj.utility)?c.utilitySopra:c.utility;
  const tier=isLocal?(ctr>=251?'scaglione 251+ contratti rete':'scaglione 0–250 contratti rete')
   :role==='Family Advisor'?(obj.utility?(ctr>=obj.utility?'obiettivo '+obj.utility+' centrato':'sotto obiettivo '+obj.utility):'obiettivo non impostato')
   :role==='Regional Manager'?(obj.utility?(ctr>=obj.utility?'obiettivo '+obj.utility+' centrato':'sotto obiettivo '+obj.utility):'obiettivo non impostato'):'tariffa base del ruolo';
  sep('Utility (luce / gas / telefonia)');
  if(gettoni>0)add('Gettoni pagati '+gettoni+' × '+eur(uRate)+' ('+tier+(gettoni!==ctr?'; contratti caricati '+ctr:'')+')',gettoni*uRate);
  if(!isLocal)subGroup('Utility');
 }
 // --- Extra Utility ---
 if(rep['Extra Utility']){
  let euRate=c.eu||0,euWhy='tariffa del ruolo';
  if(role==='Family Advisor'){euRate=(obj.eu&&eu>=obj.eu)?(c.eu||50):0;euWhy=(obj.eu&&eu>=obj.eu)?'obiettivo '+obj.eu+' prodotti centrato':(obj.eu?'sotto obiettivo '+obj.eu+' prodotti: € 0 a prodotto':'obiettivo Extra Utility non impostato: € 0 a prodotto');}
  if(isLocal){euRate=eu>=20?20:eu>=10?15:eu>=5?10:0;euWhy='scaglione '+(eu>=20?'20+':eu>=10?'10–19':eu>=5?'5–9':'0–4 prodotti: € 0 a prodotto');}
  if(role==='Regional Manager'){euRate=eu>=20?10:eu>=10?7.5:eu>=5?5:0;euWhy='scaglione '+(eu>=20?'20+':eu>=10?'10–19':eu>=5?'5–9':'0–4 prodotti: € 0 a prodotto');}
  if(role.includes('Extra Utility')){euRate=uff>=6?(c.euObj||40):(c.eu||20);euWhy=uff>=6?'obiettivo uffici raggiunto':'obiettivo uffici non raggiunto';}
  if(role==='Direttore Vendite (DV)'&&!euRate)euWhy='tariffa non prevista nel piano DV (modificabile in tabella provvigioni)';
  sep('Extra Utility');
  if(eu>0)add('Prodotti venduti '+eu+' × '+eur(euRate)+' ('+euWhy+')',eu*euRate);
  if(!isLocal)subGroup('Extra Utility');
 }
 // --- Card ---
 if(rep.Card){
  sep('Card');
  const types=[['Silver',cards.Silver,c.cardSilver],['Gold',cards.Gold,c.cardGold],['Platinum',cards.Platinum,c.cardPlatinum],['Business',cards.Business,c.cardBusiness]];
  types.forEach(([t,n,r])=>{if(n>0)add('Card '+t+' — '+n+' × '+eur(r),n*r)});
  if(!isLocal)subGroup('Card');
 }
 // --- Bonus obiettivi ---
 if(role==='Family Advisor'){
  if(eu>=10)addBonus('Bonus EU — obiettivo 10 prodotti raggiunto',500);else if(eu>=5)addBonus('Bonus EU — obiettivo 5 prodotti raggiunto',200);else if(obj.eu&&eu>=obj.eu)addBonus('Bonus EU — obiettivo '+obj.eu+' prodotti raggiunto',100);
  if(cardTot>=30)addBonus('Bonus Card — obiettivo 30 Card raggiunto',300);else if(obj.card&&cardTot>=obj.card)addBonus('Bonus Card — obiettivo '+obj.card+' Card raggiunto',100);
  if(obj.utility&&ctr>=obj.utility&&eu>=obj.eu&&cardTot>=obj.card)addBonus('Bonus obiettivo completo Utility+EU+Card (o uno o l\'altro, non si somma con Utility+EU)',300);
  else if(obj.utility&&ctr>=obj.utility&&eu>=obj.eu)addBonus('Bonus obiettivo Utility+EU (o uno o l\'altro, non si somma con il completo)',200);
  if(ctr>=101)addBonus('Bonus CTR 101+ — obiettivo 101 contratti raggiunto',200);
 }
 if(isLocal){
  if(obj.utility&&ctr>=obj.utility&&eu>=obj.eu&&cardTot>=obj.card)addBonus('Bonus obiettivo Rete Utility+EU+Card centrato ('+obj.utility+' Utility + '+obj.eu+' EU + '+obj.card+' Card)',300);
  else if(obj.utility&&ctr>=obj.utility&&eu>=obj.eu)addBonus('Bonus obiettivo Rete Utility+EU centrato ('+obj.utility+' Utility + '+obj.eu+' EU)',200);
  if(cardTot>=100)addBonus('Bonus Card Local — obiettivo 100 Card raggiunto',500);else if(cardTot>=50)addBonus('Bonus Card Local — obiettivo 50 Card raggiunto',200);
  if(eu>=25)addBonus('Bonus EU Local — obiettivo 25 prodotti raggiunto',600);else if(eu>=15)addBonus('Bonus EU Local — obiettivo 15 prodotti raggiunto',300);else if(eu>=8)addBonus('Bonus EU Local — obiettivo 8 prodotti raggiunto',150);
 }
 if(role==='Direttore Commerciale Utility (DC Utility)'){const b=uff>=10?2000:uff>=7?1500:uff>=5?1000:0;if(b)addBonus('Bonus uffici a obiettivo — '+uff+' uffici',b);}
 if(role==='Direttore Sviluppo CAF (DS CAF)'){const b=uff>=10?1200:uff>=7?800:uff>=5?500:0;if(b)addBonus('Bonus uffici a obiettivo — '+uff+' uffici',b);}
 if(role==='Direttore Commerciale CAF (DC CAF)'){const b=uff>=10?1200:uff>=7?800:uff>=5?500:0;if(b)addBonus('Bonus uffici a obiettivo — '+uff+' uffici',b);}
 if(role.includes('Extra Utility')){const b=uff>=10?1500:uff>=7?800:uff>=6?500:0;if(b)addBonus('Bonus uffici a budget — '+uff+' uffici',b);}
 if((role==='Direttore Sviluppo Rete (DS Rete)'||role==='Regional Manager')&&(+inp.bonusVar||0)>0)addBonus('Bonus variabile mese su mese (500–2.000 € da piano)',Math.min(2000,Math.max(500,+inp.bonusVar)));
 if(role==='Regional Manager'){if(cardTot>=500)addBonus('Bonus Card — obiettivo 500 Card raggiunto',1000);else if(obj.card&&cardTot>=obj.card)addBonus('Bonus Card — obiettivo '+obj.card+' Card raggiunto',500);}
 if(bonuses.length){sep('Bonus obiettivo sbloccati');bonuses.forEach(([l,a])=>add(l,a));if(!isLocal)subGroup('Bonus');}
 if(isLocal&&section>0)rows.push(['Subtotale Rete',Math.round(section*100)/100]);
 return {rows,total:Math.round(total*100)/100,cardTot};
}
//CALC_END
function reteInputs(){const v=id=>Number(document.getElementById(id)?.value)||0;return{ctr:v('rCtr'),gettoni:v('rCtr'),eu:v('rEu'),cardSilver:v('rCardSilver'),cardGold:v('rCardGold'),cardPlatinum:v('rCardPlatinum'),cardBusiness:v('rCardBusiness'),persGettoni:v('rPersGettoni'),persEu:v('rPersEu'),persCard:v('rPersCard'),ufficiObj:v('rUfficiObj'),bonusVar:v('rBonusVar'),incasso:0,obj:{utility:v('objUtility'),eu:v('objEu'),card:v('objCard'),persUtility:v('objPersUtility'),persEu:v('objPersEu'),persCard:v('objPersCard')}}}
const OBJ_KEY='ailcaf_hr_objectives_v1';const OBJ_FIELDS={utility:'objUtility',eu:'objEu',card:'objCard',persUtility:'objPersUtility',persEu:'objPersEu',persCard:'objPersCard'};
function objectiveStoreKey(){const id=document.getElementById('deptEmployee')?.value||document.getElementById('deptRole')?.value||'';const month=document.getElementById('deptMonth')?.value||new Date().toISOString().slice(0,7);return id+'|'+month}
function saveObjectives(){try{const all=JSON.parse(localStorage.getItem(OBJ_KEY)||'{}');const o={};Object.entries(OBJ_FIELDS).forEach(([k,id])=>{o[k]=Number(document.getElementById(id)?.value)||0});all[objectiveStoreKey()]=o;localStorage.setItem(OBJ_KEY,JSON.stringify(all))}catch(e){}}
function loadObjectives(){const role=document.getElementById('deptRole')?.value||'';let saved=null;try{saved=(JSON.parse(localStorage.getItem(OBJ_KEY)||'{}'))[objectiveStoreKey()]}catch(e){}
 const vals=saved||{};Object.entries(OBJ_FIELDS).forEach(([k,id])=>{const el=document.getElementById(id);if(el)el.value=vals[k]>0?vals[k]:''})}
// Badge a destra: solo obiettivi effettivamente sbloccati, niente popup e niente se non raggiunti.
let shownBonusKeys=new Set();let shownFlags=new Set();
function badgeGroup(label){
 if(/Bonus EU|Bonus Extra Utility|EU personale/.test(label))return 'Extra Utility';
 if(/variabile/.test(label))return 'Obiettivo completo';
 if(/Bonus Card/.test(label))return 'Card';
 if(/Bonus Utility|Bonus CTR/.test(label))return 'Utility';
 return 'Obiettivo completo';
}
function unlockedBadges(role,inp,r){
 const c=db.commissions[role]||{};const ctr=+inp.ctr||0,uff=+inp.ufficiObj||0;const badges=[];const obj=objectivesFor(role,inp);
 const eur=v=>money(Number(v)||0);
 if(role==='Family Advisor'&&obj.utility&&ctr>=obj.utility)badges.push({key:'family-obj-'+obj.utility,group:'Utility',label:'Obiettivo '+obj.utility+' contratti centrato',detail:'Fisso sbloccato',amount:eur(c.fissoSopra),tag:'Fisso'});
 if(role==='Local Manager'&&obj.utility&&ctr>=obj.utility){const f=ctr>=251?1200:ctr>=201?1000:900;badges.push({key:'local-obj-'+obj.utility+'-'+f,group:'Utility',label:'Obiettivo rete '+obj.utility+' contratti centrato',detail:'Fisso sbloccato',amount:eur(f),tag:'Fisso'});}
 if(role==='Regional Manager'&&obj.utility&&ctr>=obj.utility)badges.push({key:'regional-obj-'+obj.utility,group:'Utility',label:'Obiettivo '+obj.utility+' contratti centrato',detail:'Fisso sbloccato',amount:eur(c.fissoSopra),tag:'Fisso'});
 const eu=+inp.eu||0,cardTot=r.cardTot||0;
 if(role==='Dipendente CAF'&&obj.card&&cardTot>=obj.card)badges.push({key:'dipcaf-card-'+obj.card,group:'Card',label:'Obiettivo '+obj.card+' Card centrato',detail:'Obiettivo Card centrato',amount:'✓',tag:'Obiettivo'});
 if(role==='Regional Manager'&&obj.eu&&eu>=obj.eu)badges.push({key:'regional-eu-'+obj.eu,group:'Extra Utility',label:'Obiettivo '+obj.eu+' prodotti EU centrato',detail:'Obiettivo sbloccato',amount:'✓',tag:'Obiettivo'});
 // Local personale: il badge nasce una sola volta dalla riga bonus sotto (niente badge duplicato).
 r.rows.forEach(([label,amount])=>{
  if(amount!==null&&amount>0&&label.startsWith('Bonus ')&&label!=='Bonus budget personale')
   badges.push({key:'row:'+label+':'+amount,group:badgeGroup(label),label:label.replace(/^Bonus /,''),detail:'Obiettivo sbloccato',amount:'+'+eur(amount),tag:'Bonus'});
 });
 return badges;
}
function repartiForRole(role){
 if(['Dipendente CAF','Direttore Sviluppo CAF (DS CAF)','Direttore Commerciale CAF (DC CAF)'].includes(role))return{Utility:false,'Extra Utility':false,Card:true};
 if(role.includes('Extra Utility'))return{Utility:false,'Extra Utility':true,Card:false};
 if(['Direttore Sviluppo Rete (DS Rete)','Direttore Commerciale Utility (DC Utility)'].includes(role))return{Utility:true,'Extra Utility':false,Card:false};
 return{Utility:true,'Extra Utility':true,Card:true};
}
function objectiveFlags(role,inp,r){
 const ctr=+inp.ctr||0,eu=+inp.eu||0,uff=+inp.ufficiObj||0,cardTot=r.cardTot||0;
 const pg=+inp.persGettoni||0,pe=+inp.persEu||0,pc=+inp.persCard||0;
 const top=['Direttore Vendite (DV)','Direttore Generale (DG)','Presidente (PRES)'].includes(role);
 const caf=['Dipendente CAF','Direttore Sviluppo CAF (DS CAF)','Direttore Commerciale CAF (DC CAF)'].includes(role);
 const obj=objectivesFor(role,inp);const rep=repartiForRole(role);
 return {
  Utility:!!(rep.Utility&&obj.utility&&ctr>=obj.utility),
  'Extra Utility':!!(rep['Extra Utility']&&obj.eu&&eu>=obj.eu),
  Card:!!(rep.Card&&obj.card&&cardTot>=obj.card),
  'Pers Utility':!!(role==='Local Manager'&&obj.persUtility&&pg>=obj.persUtility),
  'Pers Extra Utility':!!(role==='Local Manager'&&obj.persEu&&pe>=obj.persEu),
  'Pers Card':!!(role==='Local Manager'&&obj.persCard&&pc>=obj.persCard)
 };
}
function renderRoleSections(role){
 const uffWrap=document.getElementById('ufficiObjWrap'),varWrap=document.getElementById('bonusVarWrap');
 const hasUffici=['Direttore Commerciale Utility (DC Utility)','Direttore Sviluppo CAF (DS CAF)','Direttore Commerciale CAF (DC CAF)'].includes(role)||role.includes('Extra Utility');
 if(uffWrap)uffWrap.style.display=hasUffici?'':'none';
 if(varWrap)varWrap.style.display=(role==='Direttore Sviluppo Rete (DS Rete)'||role==='Regional Manager')?'':'none';
 const uffFlag=document.getElementById('flagUfficiObj');
 if(uffFlag){const uff=Number(document.getElementById('rUfficiObj')?.value)||0;uffFlag.hidden=!(hasUffici&&uff>=(role.includes('Extra Utility')?6:5));}
 const rep=role?repartiForRole(role):{Utility:true,'Extra Utility':true,Card:true};
 [['Utility','secUtility'],['Extra Utility','secExtraUtility'],['Card','secCard']].forEach(([name,secId])=>{
  const sec=document.getElementById(secId);
  if(sec)sec.hidden=!rep[name];
 });
}
function renderObjectiveFlags(flags){
 const hasRole=!!document.getElementById('deptRole')?.value;
 [['Utility','flagUtility','secUtility'],['Extra Utility','flagExtraUtility','secExtraUtility'],['Card','flagCard','secCard'],['Pers Utility','flagPersUtility','secPersUtility'],['Pers Extra Utility','flagPersExtraUtility','secPersExtraUtility'],['Pers Card','flagPersCard','secPersCard']].forEach(([name,flagId,secId])=>{
  const flag=document.getElementById(flagId),sec=document.getElementById(secId);if(!flag||!sec)return;
  const on=!!flags[name];
  const objId={'Utility':'objUtility','Extra Utility':'objEu','Card':'objCard','Pers Utility':'objPersUtility','Pers Extra Utility':'objPersEu','Pers Card':'objPersCard'}[name];
  const hasObj=objId?(Number(document.getElementById(objId)?.value)||0)>0:true;
  flag.hidden=!hasRole;
  flag.textContent=!hasObj?'Obiettivo non impostato':on?'✓ Obiettivo centrato':'✗ Obiettivo non centrato';
  flag.classList.toggle('not-centered',!on);
  flag.classList.toggle('is-new',on&&!shownFlags.has(name));
  sec.classList.toggle('centered',on);
 });
 shownFlags=new Set(Object.keys(flags).filter(k=>flags[k]));
}
function renderBonusBadges(badges){
 const rail=document.getElementById('bonusRail'),layout=document.getElementById('reteLayout');
 if(!rail||!layout)return;
 if(!badges.length){rail.hidden=true;rail.innerHTML='';layout.classList.remove('has-bonuses');shownBonusKeys=new Set();return}
 const fresh=badges.filter(b=>!shownBonusKeys.has(b.key));
 rail.hidden=false;layout.classList.add('has-bonuses');
 const badgeHtml=b=>'<div class="bonus-badge'+(fresh.includes(b)?' is-new':'')+'"'+(fresh.includes(b)?' style="animation-delay:'+(fresh.indexOf(b)*90)+'ms"':'')+'><div class="bonus-check" aria-hidden="true">✓</div><div class="bonus-text"><div class="bonus-label">'+esc(b.label)+'</div><div class="bonus-detail">'+esc(b.detail)+'</div></div><div class="bonus-amount"><small>'+esc(b.tag)+'</small>'+esc(b.amount)+'</div></div>';
 rail.innerHTML='<h4>Obiettivi sbloccati <span class="bonus-count">'+badges.length+'</span></h4>'
  +['Utility','Extra Utility','Card','Obiettivo completo'].map(group=>{
    const items=badges.filter(b=>b.group===group);
    return items.length?'<div class="bonus-group"><h5>'+esc(group)+'</h5>'+items.map(badgeHtml).join('')+'</div>':'';
  }).join('');
 shownBonusKeys=new Set(badges.map(b=>b.key));
}
function calcRete(){
 const role=document.getElementById('deptRole').value;
 const tb=document.getElementById('reteBreakdown');if(!tb)return;
 if(!role){tb.innerHTML='<tr><td class="note">Seleziona prima il nome: il ruolo e le provvigioni si caricano da soli.</td></tr>';document.getElementById('reteTotalPill').textContent='Totale € 0';renderBonusBadges([]);renderObjectiveFlags({});renderRoleSections('');return}
 const inp=reteInputs();const r=computeRete(role,inp,db.commissions);
 renderRoleSections(role);renderBonusBadges(unlockedBadges(role,inp,r));renderObjectiveFlags(objectiveFlags(role,inp,r));
 const visRows=r.rows.filter(([l,a],i)=>a!==null||r.rows.slice(i+1).some(([l2,a2])=>a2!==null&&!l2.startsWith('Subtotale'))&&!r.rows.slice(i+1).find(([l2,a2])=>a2===null||a2>0)?.[0]?.startsWith('Subtotale'));
 tb.innerHTML=visRows.map(([l,a])=>a===null?'<tr class="sim-sep"><th colspan="2">'+esc(l)+'</th></tr>':'<tr'+(l.startsWith('Subtotale')?' class="sim-subtotal"':'')+'><th>'+esc(l)+'</th><td style="text-align:right"><b>'+money(a)+'</b></td></tr>').join('')
  +'<tr><th style="font-size:15px">TOTALE '+esc(role)+'</th><td style="text-align:right;font-size:17px"><b>'+money(r.total)+'</b></td></tr>';
 document.getElementById('reteTotalPill').textContent='Totale '+money(r.total);
}
function renderCommissions(){
 const el=document.getElementById('commissionTable');if(!el)return;
 const fields=[['fisso','Fisso €'],['soglia','Soglia CTR'],['fissoSopra','Fisso sopra soglia €'],['utility','Utility €/gettone'],['utilitySopra','Utility sopra soglia €'],['eu','Extra Utility €'],['cardSilver','Card Silver €'],['cardGold','Card Gold €'],['cardPlatinum','Card Platinum €'],['cardBusiness','Card Business €']];
 el.innerHTML='<table><thead><tr><th>Ruolo</th>'+fields.map(f=>'<th>'+f[1]+'</th>').join('')+'</tr></thead><tbody>'
  +ROLE_ORDER.map(r=>'<tr><td><b>'+esc(r)+'</b></td>'+fields.map(f=>'<td><input style="min-width:76px;padding:7px" type="number" step="0.5" min="0" data-comm-role="'+esc(r)+'" data-comm-field="'+f[0]+'" value="'+(db.commissions[r][f[0]]??0)+'"></td>').join('')+'</tr>').join('')
  +'</tbody></table>';
}
function toggleCommissions(){const b=document.getElementById('commissionBody'),t=document.getElementById('commissionToggle'),sv=document.getElementById('commissionSave');const open=b.style.display==='none';b.style.display=open?'':'none';if(sv)sv.style.display=open?'':'none';t.textContent=open?'Chiudi':'Apri';if(open)renderCommissions()}
function saveCommissions(){
 document.querySelectorAll('[data-comm-role]').forEach(inp=>{
  const r=inp.dataset.commRole,f=inp.dataset.commField;
  db.commissions[r]=db.commissions[r]||{};db.commissions[r][f]=Number(inp.value)||0;
 });
 localStorage.setItem(KEY,JSON.stringify(db));
 document.getElementById('commissionStatus').textContent='✓ Modifiche salvate per tutti i ruoli.';
 calcRete();
}
function renderDeptHours(){
 const el=document.getElementById('deptHoursList');if(!el)return;
 const id=document.getElementById('deptEmployee').value;
 const month=document.getElementById('deptMonth').value||new Date().toISOString().slice(0,7);
 const rows=db.attendance.filter(x=>x.employee===id&&(x.date||'').startsWith(month)).sort((a,b)=>a.date.localeCompare(b.date));
 const sum=t=>rows.filter(x=>(x.type||'Ore lavorate')===t).reduce((a,x)=>a+(Number(x.hours)||0),0);
 const worked=sum('Ore lavorate'),ferie=sum('Ferie'),permessi=sum('Permesso'),malattia=sum('Malattia');
 document.getElementById('hoursTotalPill').textContent=worked.toLocaleString('it-IT')+' h lavorate · '+ferie.toLocaleString('it-IT')+' h ferie';
 const tot=document.getElementById('deptMonthTotals');if(tot)tot.innerHTML=id?('<b>Mese:</b> '+worked+' h lavorate · '+ferie+' h ferie · '+permessi+' h permessi'+(malattia?' · '+malattia+' h malattia':'')):'';
 el.innerHTML=!id?'Seleziona il nome per vedere le ore.':rows.length?rows.map(x=>esc(x.date)+' · '+esc(x.type||'Ore lavorate')+' · '+esc(x.hours)+' h').join('<br>'):'Nessuna ora registrata nel mese.';
 const setF=(fid,v)=>{const f=document.getElementById(fid);if(f)f.value=rows.length?v:''};
 setF('pWorkedHours',worked);setF('pVacationHours',ferie);setF('pPermitHours',permessi);
 if(payrollDept!=='Rete Vendita')calculatePayroll();
}
//SEED_START
// Uffici AILCAF noti (mappatura rete + elenco sedi): cellulare/email della sede, non personali.
const OFFICES=[
 {name:'Direzione / Rete nazionale',address:'',phone:'',email:''},
 {name:'Roma Tiburtina',address:'Via Tiburtina 1227, 00131 Roma',phone:'',email:''},
 {name:'Roma2 Morena',address:'Via Monasterace 1, 00118 Roma',phone:'',email:''},
 {name:'Roma3',address:'',phone:'',email:''},
 {name:'Palestrina',address:'Corso Pierluigi 91, 00036 Palestrina (RM)',phone:'3757953639',email:'palestrina@ailcaf.ai'},
 {name:'Narni',address:'Via Tuderte 36, 05035 Narni (TR)',phone:'3757953640',email:'narni@ailcaf.ai'},
 {name:'Viterbo',address:'Via Cavour 55, 01100 Viterbo',phone:'3757953913',email:'viterbo@ailcaf.ai'},
 {name:'Cinisello / Milano1',address:'Via Montesanto 86, 20092 Cinisello',phone:'3757953638',email:'milano1@ailcaf.ai'},
 {name:'Curno / Bergamo',address:'Via Lecco 79C, 24035 Curno',phone:'3757953934',email:'bergamo@ailcaf.ai'},
 {name:'Brindisi',address:'Via Orazio Flacco 14, 72100 Brindisi',phone:'3757954682',email:'brindisi@ailcaf.ai'},
 {name:'Bari',address:'Via Francesco Lattanzio 113, 70126 Bari',phone:'3757955197',email:'bari@ailcaf.ai'},
 {name:'Pulsano',address:'Via Vittorio Veneto 55, 74026 Pulsano (TA)',phone:'3757953607',email:'pulsano@ailcaf.ai'},
 {name:'Grottaglie',address:'Via Santa Maria in Campitelli 7, 74023 Grottaglie (TA)',phone:'3757953630',email:'grottaglie@ailcaf.ai'},
 {name:'Giugliano',address:'80014 Giugliano in Campania',phone:'3757953628',email:'giugliano@ailcaf.ai'},
 {name:'Lecce',address:'',phone:'',email:''},
 {name:'Corigliano',address:'Via Eritrea 8, 87064 Corigliano Rossano',phone:'',email:'corigliano@ailcaf.ai'}
];
const OFFICE_ALIASES={'Cinisello':'Cinisello / Milano1','Milano1':'Cinisello / Milano1','Curno':'Curno / Bergamo','Bergamo':'Curno / Bergamo','Morena':'Roma2 Morena','Roma 2 Morena':'Roma2 Morena'};
function officeByName(name){const n=OFFICE_ALIASES[name]||name;return OFFICES.find(o=>o.name===n)||null}
function officeContactsFor(e){const o=officeByName(e.office||'');return{phone:e.officePhone||(o?o.phone:''),email:e.officeEmail||(o?o.email:''),address:e.officeAddress||(o?o.address:'')}}
function ensureOfficeOption(name){const sel=document.getElementById('eOffice');if(!sel||!name)return;if(![...sel.options].some(o=>o.value===name)){const opt=document.createElement('option');opt.value=name;opt.textContent=name;sel.appendChild(opt)}}
function fillOfficeContacts(force){const sel=document.getElementById('eOffice');if(!sel)return;const o=officeByName(sel.value);const ph=document.getElementById('eOfficePhone'),em=document.getElementById('eOfficeEmail'),ad=document.getElementById('eOfficeAddress');if(!ph)return;if(force||!ph.value)ph.value=o?o.phone:'';if(force||!em.value)em.value=o?o.email:'';ad.value=o?o.address:''}
// Anagrafiche note: [nome,cognome,ruolo,ufficio di competenza,email,cellulare,note]
// Email/cellulare personali solo se noti: gli altri restano vuoti e modificabili, mai inventati.
const SEED_PEOPLE=[
 ['Enzo','Campagnuolo','Presidente (PRES)','Direzione / Rete nazionale','','',''],
 ['Mirko','Chiaravalloti','Direttore Generale (DG)','Direzione / Rete nazionale','m.chiaravalloti@ailcaf.ai','3349708042',''],
 ['Stefano','Girini','Direttore Vendite (DV)','Direzione / Rete nazionale','direttorevenditesg@gmail.com','',''],
 ['Damiano','Pichezzi','Direttore Commerciale CAF (DC CAF)','Roma Tiburtina','d.pichezzi@ailcaf.ai','3349208042',''],
 ['Nicolò','Lamberti','Direttore Commerciale Extra Utility (DC Extra Utility)','Direzione / Rete nazionale','','',''],
 ['Emanuele','Colaiacomo','Direttore Sviluppo Extra Utility (DS Extra Utility)','Direzione / Rete nazionale','','',''],
 ['Roberto','Partoini','Direttore Commerciale Utility (DC Utility)','Direzione / Rete nazionale','','',''],
 ['Carmela','Pizza','Direttore Sviluppo CAF (DS CAF)','Direzione / Rete nazionale','c.pizza@ailcaf.ai','',''],
 ['Matteo','Cinti','Direttore Sviluppo Rete (DS Rete)','Direzione / Rete nazionale','','',''],
 ['Francesca','Innocenti','Direttrice CAF','Direzione / Rete nazionale','nicolsrls@libero.it','','Dashboard completa e simulazione busta paga di tutti','Admin','Dipendente CAF'],
 ['Samuele','Galasso','Local Manager','Cinisello / Milano1','','',''],
 ['Ilenia','Benatti','Local Manager','Curno / Bergamo','','',''],
 ['Damiano','Danieli','Local Manager','Palestrina','','',''],
 ['Andreas','Patrascu','Local Manager','Narni','','',''],
 ['Letizia','Terzoli','Local Manager','Viterbo','','',''],
 ['Simone','Baia','Local Manager','Roma2 Morena','','',''],
 ['Alessandro','Galloni','Local Manager','Roma Tiburtina','','',''],
 ['Mirko','Mazzoni','Local Manager','Roma Tiburtina','','',''],
 ['Cloe','Caporello','Local Manager','','','','Ufficio da assegnare'],
 ['Davide','Iannotta','Local Manager','Brindisi','','',''],
 ['Angee','Novoa','Local Manager','Bari','','',''],
 ['Pasquale','Cucinelli','Local Manager','Pulsano','','',''],
 ['Patrizia','Bertone','Local Manager','Grottaglie','','',''],
 ['Giuseppe','Ciampi','Local Manager','Lecce','','',''],
 ['Salvatore','Esposito','Local Manager','Giugliano','','',''],
 ['Francesco','Calabro','Local Manager','Corigliano','','',''],
 ['Oscar','Iordache','Family Advisor','Curno / Bergamo','','','Responsabile: Ilenia Benatti'],
 ['Sabrina','Nejmi','Family Advisor','Curno / Bergamo','','','Responsabile: Ilenia Benatti'],
 ['Angela','Muscio','Family Advisor','Curno / Bergamo','','','Responsabile: Ilenia Benatti'],
 ['Claudio','Cappelli','Family Advisor','Viterbo','','','Responsabile: Letizia Terzoli'],
 ['Marco','Rinaldi','Family Advisor','Roma Tiburtina','','','Responsabile: Alessandro Galloni'],
 ['Gaetano','Ricci','Family Advisor','Roma Tiburtina','','','Responsabile: Alessandro Galloni'],
 ['Carola','Ortenzi','Family Advisor','Roma Tiburtina','','','Responsabile: Alessandro Galloni'],
 ['Elisa','Gandolfo','Family Advisor','Palestrina','','','Responsabile: Damiano Danieli'],
 ['Michael','Corrente','Family Advisor','Palestrina','','','Responsabile: Damiano Danieli'],
 ['Cristian','Baia','Family Advisor','Roma2 Morena','','','Responsabile: Simone Baia'],
 ['Matteo','Ferrara','Family Advisor','Lecce','','','Responsabile: Giuseppe Ciampi'],
 ['Graziana','Linoci','Family Advisor','Pulsano','','','Responsabile: Pasquale Cucinelli'],
 ['Angelo','Palumbo','Family Advisor','Pulsano','','','Responsabile: Graziana Linoci'],
 ['Gaia','Loforese','Family Advisor','Pulsano','','','Responsabile: Graziana Linoci'],
 ['Anna','Ferraro','Family Advisor','Giugliano','','','Responsabile: Salvatore Esposito'],
 ['Local Manager','Test','Local Manager','Roma Tiburtina','','','Anagrafica test'],
 ['Family Advisor','Test','Family Advisor','Roma Tiburtina','','','Anagrafica test - Responsabile: Local Manager Test']
];
function seedUuid(str){let h1=0x811c9dc5,h2=0x01000193;for(let i=0;i<str.length;i++){h1=Math.imul(h1^str.charCodeAt(i),0x01000193)>>>0;h2=Math.imul(h2+str.charCodeAt(i),0x85ebca6b)>>>0}const x=(n,l)=>n.toString(16).padStart(l,'0').slice(-l);return x(h1,8)+'-'+x(h2,4)+'-4'+x(h1^h2,3)+'-a'+x(h2^0x9e37,3)+'-'+x(h1,8)+x(h2,4)}
function ensureSeedEmployees(){
 if(localStorage.getItem('ailcaf_hr_seed_v6'))return 0;
 let changed=0;
 const aliases={'Enzo|':'Enzo|Campagnuolo','Stefano|':'Stefano|Girini','Carmen|Pizza':'Carmela|Pizza','Direttore Extra Utility':'Direttore Commerciale Extra Utility (DC Extra Utility)'};
 db.employees.forEach(e=>{const k=(e.name||'')+'|'+(e.surname||'');if(aliases[k]){const [n,sn]=aliases[k].split('|');e.name=n;e.surname=sn;changed++}if(aliases[e.role]){e.role=aliases[e.role];changed++}if(OFFICE_ALIASES[e.office]){e.office=OFFICE_ALIASES[e.office];changed++}});
 let deletedNames=[];try{deletedNames=JSON.parse(localStorage.getItem('ailcaf_hr_deleted')||'[]')}catch(_){}
 SEED_PEOPLE.forEach(([name,surname,role,office,email,phone,notes,access,area])=>{
  if(deletedNames.includes((name+'|'+surname).toLowerCase()))return;
  const o=officeByName(office);
  const found=db.employees.find(e=>(e.name||'').toLowerCase()===name.toLowerCase()&&(e.surname||'').toLowerCase()===surname.toLowerCase());
  if(found){
   if(found.role!==role){found.role=role;changed++}
   const seedArea=area||'Rete Vendita';if(found.area!==seedArea){found.area=seedArea;changed++}
   if(access&&found.access!==access){found.access=access;changed++}
   // Riempie solo i campi vuoti: mai sovrascrivere modifiche già fatte a mano.
   if(!found.office&&office){found.office=office;changed++}
   if(!found.email&&email){found.email=email;changed++}
   if(!found.phone&&phone){found.phone=phone;changed++}
   if(!found.notes&&notes){found.notes=notes;changed++}
   if(o&&found.office===office){
    if(!found.officePhone&&o.phone){found.officePhone=o.phone;changed++}
    if(!found.officeEmail&&o.email){found.officeEmail=o.email;changed++}
    if(!found.officeAddress&&o.address){found.officeAddress=o.address;changed++}
   }
   return;
  }
  db.employees.push({id:seedUuid(name+'|'+surname+'|'+role),name,surname,tax:'',email,phone,address:'',civic:'',cap:'',city:'',province:'',office,officePhone:o?o.phone:'',officeEmail:o?o.email:'',officeAddress:o?o.address:'',area:area||'Rete Vendita',role,access:access||'Dipendente',start:'',contractType:'',durationType:'Indeterminato',months:null,end:'',level:'',ral:'',hours:'',status:'Attivo',notes});
  changed++;
 });
 // Contatti ufficio anche per anagrafiche già presenti non in elenco seed.
 db.employees.forEach(e=>{const o=officeByName(e.office||'');if(!o)return;
  if(!e.officePhone&&o.phone){e.officePhone=o.phone;changed++}
  if(!e.officeEmail&&o.email){e.officeEmail=o.email;changed++}
  if(!e.officeAddress&&o.address){e.officeAddress=o.address;changed++}});
 localStorage.setItem('ailcaf_hr_seed_v6','1');
 localStorage.setItem('ailcaf_hr_seed_v5','1');
 localStorage.setItem('ailcaf_hr_seed_v4','1');
 localStorage.setItem('ailcaf_hr_seed_v3','1');
 localStorage.setItem('ailcaf_hr_seed_v2','1');
 if(changed)localStorage.setItem(KEY,JSON.stringify(db));
 return changed;
}
//SEED_END


function renderHoursDashboard(){
 const now=new Date(),ym=now.getFullYear()+'-'+String(now.getMonth()+1).padStart(2,'0');
 const firedIds=new Set(db.employees.filter(isFired).map(e=>e.id));const att=db.attendance.filter(x=>(x.date||'').startsWith(ym)&&!firedIds.has(x.employee));
 const leaves=db.leaves.filter(x=>(x.from||'').startsWith(ym)&&x.status==='Approvata'&&!firedIds.has(x.employee));
 const worked=att.reduce((a,x)=>a+(Number(x.hours)||0),0);
 const hoursOf=l=>{let q=String(l.quantity||'').match(/[0-9]+(?:[.,][0-9]+)?/);return q?Number(q[0].replace(',','.')):0};
 const vacation=leaves.filter(x=>x.type==='Ferie').reduce((a,x)=>a+hoursOf(x),0);
 const permissions=leaves.filter(x=>['Permesso','ROL'].includes(x.type)).reduce((a,x)=>a+hoursOf(x),0);
 document.getElementById('mWorked').textContent=worked.toLocaleString('it-IT')+' h';
 document.getElementById('mVacation').textContent=vacation.toLocaleString('it-IT')+' h';
 document.getElementById('mPermissions').textContent=permissions.toLocaleString('it-IT')+' h';
 const vals=[['Ore lavorate',worked],['Ferie approvate',vacation],['Permessi/ROL',permissions],['Malattia',leaves.filter(x=>x.type==='Malattia').reduce((a,x)=>a+hoursOf(x),0)]],max=Math.max(1,...vals.map(x=>x[1]));
 document.getElementById('hoursChart').innerHTML=vals.map(([n,v])=>'<div class="chart-row"><span>'+n+'</span><div class="chart-track"><div class="chart-fill" style="width:'+(v/max*100)+'%"></div></div><span class="chart-value">'+v.toLocaleString('it-IT')+' h</span></div>').join('');
 const sel=document.getElementById('aEmployee'),old=sel.value;sel.innerHTML='<option value="">Seleziona</option>'+activeEmployees().map(e=>'<option value="'+e.id+'">'+esc(e.surname+' '+e.name)+'</option>').join('');sel.value=activeEmployees().some(e=>e.id===old)?old:'';
 const recent=att.slice(-4).reverse();document.getElementById('attendanceRecent').innerHTML=recent.length?recent.map(x=>esc(empName(x.employee))+' · '+esc(x.date)+' · '+esc(x.hours)+' h').join('<br>'):'Nessuna registrazione inserita.';document.getElementById('attendanceRecentEmployees').innerHTML=recent.length?'<div class="table-wrap"><table><thead><tr><th>Dipendente</th><th>Data</th><th>Ore</th><th></th></tr></thead><tbody>'+recent.map(x=>'<tr><td>'+esc(empName(x.employee))+'</td><td>'+esc(x.date)+'</td><td>'+esc(x.hours)+' h</td><td><button class="btn danger small" type="button" onclick="deleteAttendance(\''+esc(x.id)+'\')" aria-label="Elimina registrazione ore">🗑</button></td></tr>').join('')+'</tbody></table></div>':'Nessuna registrazione inserita.';
}
function deleteAttendance(id){const record=db.attendance.find(x=>x.id===id);if(!record)return;if(!confirm('Vuoi eliminare questa registrazione di '+empName(record.employee)+' del '+record.date+' ('+record.hours+' ore)?'))return;if(!confirm('Conferma definitiva: la registrazione delle ore verrà eliminata. Procedere?'))return;db.attendance=db.attendance.filter(x=>x.id!==id);localStorage.setItem(KEY,JSON.stringify(db));renderHoursDashboard();}
document.getElementById('attendanceForm').onsubmit=e=>{e.preventDefault();db.attendance.push({id:crypto.randomUUID(),employee:aEmployee.value,date:aDate.value,hours:Number(aHours.value)});localStorage.setItem(KEY,JSON.stringify(db));e.target.reset();aDate.value=new Date().toISOString().slice(0,10);renderHoursDashboard();};


function refreshExportRoles(){const sel=document.getElementById('exportRole');if(!sel)return;const current=sel.value;const roles=[...new Set((db.employees||[]).map(e=>e.role).filter(Boolean))].sort((a,b)=>a.localeCompare(b,'it'));sel.innerHTML='<option value="">Tutti i ruoli</option>'+roles.map(r=>'<option value="'+esc(r)+'">'+esc(r)+'</option>').join('');sel.value=current}
function toggleExportDates(){const custom=exportPeriod.value==='custom';document.getElementById('exportFromWrap').style.display=custom?'':'none';document.getElementById('exportToWrap').style.display=custom?'':'none'}
function getExportRange(){const mode=document.getElementById('exportPeriod').value;const now=new Date();let from=null,to=new Date(now.getFullYear(),now.getMonth(),now.getDate(),23,59,59);if(mode==='month')from=new Date(now.getFullYear(),now.getMonth(),1);else if(mode==='quarter')from=new Date(now.getFullYear(),now.getMonth()-2,1);else if(mode==='year')from=new Date(now.getFullYear(),0,1);else if(mode==='custom'){const f=exportFrom.value,t=exportTo.value;if(!f||!t){alert('Seleziona entrambe le date del periodo.');return null}from=new Date(f+'T00:00:00');to=new Date(t+'T23:59:59');if(from>to){alert('La data “Dal” non può essere successiva alla data “Al”.');return null}}return {from,to,mode}}
function exportDateMatch(value,range){if(!range.from&&!range.to)return true;if(!value)return false;const d=new Date(String(value).slice(0,10)+'T12:00:00');return !isNaN(d)&&d>=range.from&&d<=range.to}
function exportOverlap(from,to,range){if(!range.from&&!range.to)return true;const a=from?new Date(String(from).slice(0,10)+'T12:00:00'):null;const b=to?new Date(String(to).slice(0,10)+'T12:00:00'):a;if(!a&&!b)return false;return (!range.from||!b||b>=range.from)&&(!range.to||!a||a<=range.to)}
function exportAllData(){
 if(!window.XLSX){alert('Libreria Excel non caricata. Ricarica la pagina e riprova.');return}
 const range=getExportRange();if(!range)return;
 const role=document.getElementById('exportRole').value;
 const employees=(db.employees||[]).filter(e=>!role||e.role===role);
 const ids=new Set(employees.map(e=>e.id));
 const pick=(key,fn)=>((db[key]||[]).filter(x=>ids.has(x.employee)&&fn(x)));
 const contracts=pick('contracts',x=>exportOverlap(x.start,x.end,range));
 const leaves=pick('leaves',x=>exportOverlap(x.from,x.to,range));
 const attendance=pick('attendance',x=>exportDateMatch(x.date,range));
 const documents=pick('documents',x=>exportDateMatch(x.date,range));
 const wb=XLSX.utils.book_new();
 const sheets=[['Dipendenti',employees],['Contratti',contracts],['Ferie_Permessi',leaves],['Presenze',attendance],['Documenti',documents]];
 sheets.forEach(([name,rows])=>{const data=rows.length?rows:[{}];XLSX.utils.book_append_sheet(wb,XLSX.utils.json_to_sheet(data),name)});
 const num=id=>Number(document.getElementById(id)?.value)||0;
 const months=num('pMonths')||13,empRate=num('pEmployeeRate'),taxRate=num('pTaxRate'),localRate=num('pLocalRate'),employerRate=num('pEmployerRate'),inailRate=num('pInailRate'),tfrRate=num('pTfrRate');
 const moneyExcel=n=>Math.round((Number(n)||0)*100)/100;
 const safeSheet=(name,idx)=>{let v=String(name||'Dipendente').replace(/[\\/?*\\[\\]:]/g,' ').trim().slice(0,24)||'Dipendente';return (v+'_'+idx).slice(0,31)};
 employees.forEach((e,idx)=>{
  const ec=contracts.filter(c=>c.employee===e.id),el=leaves.filter(l=>l.employee===e.id),ea=attendance.filter(x=>x.employee===e.id),ed=documents.filter(x=>x.employee===e.id);
  const ral=Number(e.ral)||Number(ec[0]?.ral)||0,gross=ral||0,empContrib=gross*empRate/100,tax=Math.max(0,gross-empContrib)*taxRate/100,local=Math.max(0,gross-empContrib)*localRate/100,net=gross-empContrib-tax-local,employer=gross*employerRate/100,inail=gross*inailRate/100,tfr=gross*tfrRate/100,cost=gross+employer+inail+tfr;
  const rows=[['SCHEDA PERSONALE E RIEPILOGO HR',''],['Nome e cognome',(e.name||'')+' '+(e.surname||'')],['Codice fiscale',e.tax||''],['Email',e.email||''],['Cellulare',e.phone||''],['Indirizzo',[e.address,e.civic,e.cap,e.city,e.province].filter(Boolean).join(', ')],['Ufficio di competenza',e.office||''],['Cellulare ufficio',officeContactsFor(e).phone],['Email ufficio',officeContactsFor(e).email],['Indirizzo ufficio',officeContactsFor(e).address],['Area',e.area||''],['Ruolo',e.role||''],['Profilo accesso',e.access||''],['Stato',e.status||''],['Data inizio rapporto',e.start||''],['Tipologia contratto',e.contractType||ec[0]?.type||''],['Durata contratto',e.durationType||ec[0]?.durationType||''],['Durata mesi',e.months||ec[0]?.months||''],['Data fine',e.end||ec[0]?.end||''],['CCNL / Inquadramento',e.level||ec[0]?.level||''],['RAL (€)',ral||''],['Ore settimanali',e.hours||ec[0]?.hours||''],['SIMULAZIONE STIPENDIO (stima su RAL annua)',''],['Mensilità annue',months],['Lordo annuo (€)',moneyExcel(gross)],['Contributi dipendente (€)',moneyExcel(empContrib)],['IRPEF stimata (€)',moneyExcel(tax)],['Addizionali stimate (€)',moneyExcel(local)],['Netto annuo stimato (€)',moneyExcel(net)],['Netto mensile medio (€)',moneyExcel(net/months)],['Contributi azienda (€)',moneyExcel(employer)],['INAIL stimato (€)',moneyExcel(inail)],['TFR stimato (€)',moneyExcel(tfr)],['Costo aziendale annuo (€)',moneyExcel(cost)],['Costo aziendale mensile medio (€)',moneyExcel(cost/12)],['PRESENZE / ORE LAVORATE',''],['Data','Ore lavorate','Note'],...ea.map(x=>[x.date||'',Number(x.hours)||0,x.notes||'']),['FERIE, PERMESSI E ASSENZE',''],['Tipo','Dal','Al','Quantità','Stato','Note'],...el.map(x=>[x.type||'',x.from||'',x.to||'',x.quantity||'',x.status||'',x.notes||'']),['DOCUMENTI ASSOCIATI',''],['Tipo','Nome documento','Data','Note'],...ed.map(x=>[x.type||'',x.name||'',x.date||'',x.notes||''])];
  const ws=XLSX.utils.aoa_to_sheet(rows);ws['!cols']=[{wch:32},{wch:30},{wch:18},{wch:20},{wch:18},{wch:38}];XLSX.utils.book_append_sheet(wb,ws,safeSheet((e.surname||'')+' '+(e.name||''),idx+1));
 });
 const periodLabel=range.mode==='all'?'Tutto il periodo':range.mode==='month'?'Mese corrente':range.mode==='quarter'?'Ultimi 3 mesi':range.mode==='year'?'Anno corrente':document.getElementById('exportFrom').value+'_'+document.getElementById('exportTo').value;
 XLSX.writeFile(wb,'AILCAF_Export_'+(role?role.replace(/[^a-z0-9]/gi,'_'):'Tutti_ruoli')+'_'+periodLabel.replace(/[^a-z0-9_-]/gi,'_')+'_'+new Date().toISOString().slice(0,10)+'.xlsx');
 document.getElementById('exportFilterSummary').textContent='Esportati '+employees.length+' dipendenti, '+contracts.length+' contratti, '+leaves.length+' richieste, '+attendance.length+' presenze e '+documents.length+' documenti.';
}
function exportBackupJSON(){
 const blob=new Blob([JSON.stringify(db,null,2)],{type:'application/json'});
 const url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='AILCAF_Backup_Completo_'+new Date().toISOString().slice(0,10)+'.json';a.click();URL.revokeObjectURL(url);
}
function downloadEmployeeTemplate(){
 if(!window.XLSX){alert('Libreria Excel non caricata. Ricarica la pagina e riprova.');return}
 const headers=['Nome','Cognome','Codice fiscale','Email','Cellulare','Indirizzo','Civico','CAP','Città','Provincia','Ufficio di competenza','Cellulare ufficio','Email ufficio','Area aziendale','Ruolo aziendale','Profilo accesso','Data inizio','Tipologia ctr','Durata ctr','Durata mesi','CCNL / Inquadramento','RAL','Ore settimanali','Stato','Note'];
 const wb=XLSX.utils.book_new();XLSX.utils.book_append_sheet(wb,XLSX.utils.aoa_to_sheet([headers]),'Dipendenti');XLSX.writeFile(wb,'AILCAF_Modello_Importazione_Dipendenti.xlsx');
}
async function importEmployeesMassive(event){
 const file=event.target.files&&event.target.files[0];if(!file)return;
 const out=document.getElementById('importResult');out.textContent='Lettura file in corso…';
 try{
  if(!window.XLSX)throw new Error('Libreria Excel non caricata. Ricarica la pagina.');
  const buf=await file.arrayBuffer();const wb=XLSX.read(buf,{type:'array'});const sheet=wb.Sheets['Dipendenti']||wb.Sheets[wb.SheetNames[0]];
  if(!sheet)throw new Error('Il file non contiene un foglio leggibile.');
  const rows=XLSX.utils.sheet_to_json(sheet,{defval:'',raw:false});
  if(!rows.length)throw new Error('Il foglio non contiene righe da importare.');
  const norm=o=>{const z={};Object.keys(o).forEach(k=>z[String(k).trim().toLowerCase()]=o[k]);return z};
  let added=0,skipped=0,invalid=0;
  rows.forEach(raw=>{
   const r=norm(raw),get=(...keys)=>{for(const k of keys){const v=r[k.toLowerCase()];if(v!==undefined&&String(v).trim()!=='')return String(v).trim()}return ''};
   const name=get('Nome'),surname=get('Cognome'),tax=get('Codice fiscale'),email=get('Email');
   if(!name||!surname){invalid++;return}
   if((tax&&db.employees.some(e=>(e.tax||'').toLowerCase()===tax.toLowerCase()))||(email&&db.employees.some(e=>(e.email||'').toLowerCase()===email.toLowerCase()))){skipped++;return}
   const duration=get('Durata ctr')||'Indeterminato',months=Number(get('Durata mesi'))||null;
   if(duration==='Determinato'&&(!months||months<1)){invalid++;return}
   db.employees.push({id:crypto.randomUUID(),name,surname,tax,email,phone:get('Cellulare','Telefono'),address:get('Indirizzo'),civic:get('Civico'),cap:get('CAP'),city:get('Città'),province:get('Provincia'),office:OFFICE_ALIASES[get('Ufficio di competenza','Sede')]||get('Ufficio di competenza','Sede'),officePhone:get('Cellulare ufficio'),officeEmail:get('Email ufficio'),officeAddress:(officeByName(get('Ufficio di competenza','Sede'))||{}).address||'',area:get('Area aziendale')||'Rete',role:get('Ruolo aziendale'),access:get('Profilo accesso')||'Dipendente',start:get('Data inizio'),contractType:get('Tipologia ctr'),durationType:duration,months:duration==='Determinato'?months:null,end:'',level:get('CCNL / Inquadramento'),ral:get('RAL'),hours:get('Ore settimanali'),status:get('Stato')||'Attivo',notes:get('Note')});
   added++;
  });
  localStorage.setItem(KEY,JSON.stringify(db));renderAll();out.textContent='Importazione completata: '+added+' aggiunti, '+skipped+' duplicati saltati, '+invalid+' righe non valide.';
 }catch(err){out.textContent='Importazione non riuscita: '+err.message}
 finally{event.target.value=''}
}
function renderDashboard(){kEmployees.textContent=activeEmployees().length;kContracts.textContent=db.contracts.filter(x=>x.status==='Attivo').length;kPending.textContent=db.leaves.filter(x=>x.status==='In attesa').length;kDocs.textContent=db.documents.length;recentLeave.innerHTML=db.leaves.length?'<table><tbody>'+db.leaves.slice(-5).reverse().map(l=>'<tr><td>'+esc(empName(l.employee))+'</td><td>'+esc(l.type)+'</td><td>'+esc(l.from)+' → '+esc(l.to)+'</td><td>'+status(l.status)+'</td></tr>').join('')+'</tbody></table>':'<div class="empty">Nessuna richiesta registrata.</div>';recentEmployees.innerHTML=activeEmployees().length?'<table><tbody>'+activeEmployees().slice(-5).reverse().map(e=>'<tr><td><b>'+esc(e.surname+' '+e.name)+'</b></td><td>'+esc(e.area||'Rete')+' · '+esc(e.role)+'</td><td>'+esc(e.office)+'</td><td>'+status(e.status)+'</td></tr>').join('')+'</tbody></table>':'<div class="empty">Nessun dipendente registrato.</div>'}
function renderAll(){renderHoursDashboard();refreshDeptEmployees();renderCommissions();renderDashboard();renderEmployees();renderContracts();renderLeaves();renderDocuments();renderCalendar();refreshExportRoles();let ps=document.getElementById("personalEmployee");if(ps){let pv=ps.value;ps.innerHTML='<option value="">Seleziona dipendente</option>'+activeEmployees().map(e=>'<option value="'+e.id+'">'+esc(e.surname+" "+e.name)+'</option>').join("");ps.value=pv}let sel=document.getElementById('pEmployee');if(sel){let val=sel.value;sel.innerHTML='<option value="">Inserimento manuale</option>'+activeEmployees().map(e=>'<option value="'+e.id+'">'+esc(e.surname+' '+e.name)+'</option>').join('');sel.value=val}}

let calendarCursor=new Date();calendarCursor.setDate(1);
function changeMonth(n){calendarCursor.setMonth(calendarCursor.getMonth()+n);renderCalendar()}
function goToday(){calendarCursor=new Date();calendarCursor.setDate(1);renderCalendar()}
function dateKey(d){return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
function renderCalendar(){
 const y=calendarCursor.getFullYear(),m=calendarCursor.getMonth(),first=new Date(y,m,1),start=new Date(y,m,1-first.getDay()),today=dateKey(new Date());
 document.getElementById('calendarMonthLabel').textContent=first.toLocaleDateString('it-IT',{month:'long',year:'numeric'});
 let html=['Dom','Lun','Mar','Mer','Gio','Ven','Sab'].map(x=>'<div class="calendar-day-head">'+x+'</div>').join('');
 for(let i=0;i<42;i++){let d=new Date(start);d.setDate(start.getDate()+i);let key=dateKey(d);let ev=db.leaves.filter(l=>l.from<=key&&l.to>=key);let hrs=db.attendance.filter(x=>x.date===key);html+='<div class="calendar-day '+(d.getMonth()!==m?'muted ':'')+(key===today?'today':'')+'"><b>'+d.getDate()+'</b>'+ev.map(l=>'<span class="calendar-event '+(l.status==='Approvata'?'approved':l.status==='Rifiutata'?'rejected':'')+'" title="'+esc(empName(l.employee)+' · '+l.type+' · '+l.status)+'">'+esc(empName(l.employee).split(' ')[0]+' · '+l.type)+'</span>').join('')+hrs.map(x=>'<span class="calendar-event approved" title="'+esc(empName(x.employee)+' · '+x.hours+' ore lavorate')+'">'+esc(empName(x.employee).split(' ')[0]+' · '+x.hours+'h')+'</span>').join('')+'</div>'}
 document.getElementById('calendarGrid').innerHTML=html;
 let filter=document.getElementById('calendarFilter')?.value||'',period=db.leaves.filter(l=>l.from<=dateKey(new Date(y,m+1,0))&&l.to>=dateKey(first)&&( !filter||l.status===filter));
 document.getElementById('calendarList').innerHTML=period.length?'<table><thead><tr><th>Dipendente</th><th>Tipo</th><th>Periodo</th><th>Stato</th></tr></thead><tbody>'+period.map(l=>'<tr><td>'+esc(empName(l.employee))+'</td><td>'+esc(l.type)+'</td><td>'+esc(l.from)+' → '+esc(l.to)+'</td><td>'+status(l.status)+'</td></tr>').join('')+'</tbody></table>':'<div class="empty">Nessuna richiesta nel mese selezionato.</div>';
}
function renderPersonal(){
 let id=document.getElementById('personalEmployee').value,el=document.getElementById('personalContent');
 const _pe=db.employees.find(x=>x.id===id);
 if(_pe&&ROLE_ORDER.includes(_pe.role)){startPersonalSession({id:_pe.id,name:_pe.name,surname:_pe.surname,role:_pe.role,office:_pe.office},employeeAccount(_pe),null);el.innerHTML='<div id="personalDash"></div>';renderPersonalDashboard(document.getElementById('personalDash'));return}
 if(!id){el.innerHTML='<div class="empty">Seleziona un dipendente per visualizzare la sua area personale.</div>';return}
 let e=db.employees.find(x=>x.id===id),leaves=db.leaves.filter(x=>x.employee===id);
 el.innerHTML='<div class="personal-card"><h3>'+esc(e.name+' '+e.surname)+'</h3><p class="note">'+esc(e.role)+' · '+esc(e.office||'Sede non indicata')+'</p><p><b>Contratto:</b> '+esc(e.contractType||'Non indicato')+' · <b>Stato:</b> '+esc(e.status||'')+'</p><button class="btn orange" onclick="openPersonalRequest()">+ Invia richiesta</button></div><div class="personal-card"><h3>Le mie richieste</h3>'+(leaves.length?'<div class="table-wrap"><table><thead><tr><th>Tipo</th><th>Periodo</th><th>Quantità</th><th>Stato</th></tr></thead><tbody>'+leaves.map(l=>'<tr><td>'+esc(l.type)+'</td><td>'+esc(l.from)+' → '+esc(l.to)+'</td><td>'+esc(l.quantity)+'</td><td>'+status(l.status)+'</td></tr>').join('')+'</tbody></table></div>':'<p class="note">Non hai ancora inviato richieste.</p>')+'</div>';
}
function openPersonalRequest(){
 let id=document.getElementById('personalEmployee').value;if(!id)return;
 options('lEmployee');document.getElementById('leaveForm').reset();document.getElementById('lEmployee').value=id;
 document.getElementById('lStatus').value='In attesa';openModal('leaveModal');
}

aDate.value=new Date().toISOString().slice(0,10);
document.getElementById('deptMonth').value=new Date().toISOString().slice(0,7);
document.getElementById('deptMonth').addEventListener('change',renderDeptHours);
document.getElementById('dhDate').value=new Date().toISOString().slice(0,10);
document.getElementById('deptHoursForm').onsubmit=e=>{e.preventDefault();const id=document.getElementById('deptEmployee').value;if(!id){alert('Seleziona prima il nome.');return}db.attendance.push({id:crypto.randomUUID(),employee:id,date:document.getElementById('dhDate').value,type:document.getElementById('dhType').value,hours:Number(document.getElementById('dhHours').value)});localStorage.setItem(KEY,JSON.stringify(db));renderAll();renderDeptHours();};

// ===== Account personali Rete: credenziali, produzione giornaliera, stipendio man mano =====
// Dati account+produzione salvati nelle note anagrafica Supabase con marcatore, testo note preservato.
const ACCOUNT_MARKER='[[AILCAF_ACCOUNT]]';
function parseAccountNotes(notes){
 const s=String(notes||'');const i=s.indexOf(ACCOUNT_MARKER);
 if(i<0)return{text:s.trim(),account:null};
 let account=null;try{account=JSON.parse(s.slice(i+ACCOUNT_MARKER.length))}catch(e){}
 return{text:s.slice(0,i).trim(),account};
}
function writeAccountNotes(notes,account){
 const{text}=parseAccountNotes(notes);
 return (text?text+'\n':'')+ACCOUNT_MARKER+JSON.stringify(account||{});
}
function employeeAccount(e){return parseAccountNotes(e&&e.notes).account||{}}
async function sha256Hex(text){
 const buf=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(text));
 return [...new Uint8Array(buf)].map(b=>b.toString(16).padStart(2,'0')).join('');
}
function slugUsername(e){
 const base=(e.name+'.'+e.surname).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9.]+/g,'.').replace(/^\.+|\.+$/g,'');
 let u=base||'agente',n=2;
 const taken=new Set(db.employees.filter(x=>x.id!==e.id).map(x=>employeeAccount(x).username).filter(Boolean));
 while(taken.has(u))u=base+(n++);
 return u;
}
function generatePassword(){
 const chars='ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789';
 const rnd=new Uint8Array(10);crypto.getRandomValues(rnd);
 return [...rnd].map(b=>chars[b%chars.length]).join('');
}
async function sendCredentials(id){
 const e=db.employees.find(x=>x.id===id);if(!e)return;
 const fullAccess=['Admin','Super Admin'].includes(e.access)||e.role==='Direttrice CAF';
 const isDirector=['Direttore Sviluppo Rete (DS Rete)','Direttore Sviluppo CAF (DS CAF)','Direttore Commerciale Utility (DC Utility)','Direttore Sviluppo Extra Utility (DS Extra Utility)','Direttore Commerciale Extra Utility (DC Extra Utility)','Direttore Commerciale CAF (DC CAF)','Direttore Vendite (DV)','Direttore Generale (DG)','Presidente (PRES)'].includes(e.role);
 if(!ROLE_ORDER.includes(e.role)&&!fullAccess){alert('Account personale disponibile per Family, Local, Regional e Direttori.');return}
 const existing=employeeAccount(e);
 if(existing.username&&!confirm('Rigenerare le credenziali di '+e.name+' '+e.surname+'? La vecchia password smetterà di funzionare.'))return;
 const username=existing.username||slugUsername(e);
 const password=generatePassword();
 const salt=[...crypto.getRandomValues(new Uint8Array(8))].map(b=>b.toString(16).padStart(2,'0')).join('');
 const hash=await sha256Hex(salt+':'+password);
 const account=Object.assign({},existing,{username,salt,hash,fullAccess,scope:fullAccess?'full':(isDirector?'rete':null),production:existing.production||{},objectives:existing.objectives||{}});
 e.notes=writeAccountNotes(e.notes,account);
 save();
 const link=location.origin+'/';
 const msg='Ciao '+e.name+', ecco le tue credenziali AILCAF.\nLink: '+link+'\nUsername: '+username+'\nPassword: '+password+'\n'+(fullAccess?'Entra per vedere la dashboard completa, anche Dipendenti CAF e Ufficio, e simulare la busta paga di tutti.':isDirector?'Entra per vedere dashboard e simulazione busta paga solo della tua rete.':'Entra ogni giorno e inserisci contratti, Extra Utility e Card fatti: lo stipendio si aggiorna da solo.');
 let box=document.getElementById('credentialsBox');
 if(!box){box=document.createElement('div');box.id='credentialsBox';box.className='panel';document.getElementById('employees').prepend(box)}
 const phone=String(e.phone||'').replace(/\D/g,'');
 box.innerHTML='<div class="panel-head"><h3>Credenziali '+esc(e.name+' '+e.surname)+'</h3><button class="btn light small" onclick="document.getElementById(\'credentialsBox\').remove()">Chiudi</button></div>'
  +'<p class="note">Username e password generati e salvati. Invia il messaggio all\'agente: la password non sarà più visibile.</p>'
  +'<textarea id="credentialsMsg" rows="6" style="width:100%;box-sizing:border-box;padding:12px;border:1px solid var(--line);border-radius:10px;font-size:15px">'+esc(msg)+'</textarea>'
  +'<div class="actions" style="margin-top:10px"><button class="btn orange" onclick="navigator.clipboard.writeText(document.getElementById(\'credentialsMsg\').value).then(()=>alert(\'Messaggio copiato\'))">Copia messaggio</button>'
  +(phone?'<a class="btn light" target="_blank" rel="noopener" href="https://wa.me/'+(phone.startsWith('39')?phone:'39'+phone)+'?text='+encodeURIComponent(msg)+'">Invia WhatsApp</a>':'')
  +(e.email?'<a class="btn light" href="mailto:'+esc(e.email)+'?subject='+encodeURIComponent('Credenziali AILCAF')+'&body='+encodeURIComponent(msg)+'">Invia email</a>':'')
  +'</div>';
 box.scrollIntoView({behavior:'smooth'});
}
let personalSession=null;
function prodFieldsForRole(role){
 const rep=repartiForRole(role);const fields=[];
 if(role==='Local Manager'){
  fields.push({group:'Personale',key:'persCtr',label:'Utility · Contratti gettonati'});
  fields.push({group:'Personale',key:'persEu',label:'Extra Utility · Prodotti'});
  fields.push({group:'Personale',key:'persCard',label:'Card · Totale'});
  fields.push({group:'Rete',key:'ctr',label:'Utility · Contratti gettonati'});
  fields.push({group:'Rete',key:'eu',label:'Extra Utility · Prodotti'});
  fields.push({group:'Rete',key:'cardSilver',label:'Card Silver'},{group:'Rete',key:'cardGold',label:'Card Gold'},{group:'Rete',key:'cardPlatinum',label:'Card Platinum'},{group:'Rete',key:'cardBusiness',label:'Card Business'});
  return fields;
 }
 if(rep.Utility)fields.push({group:'',key:'ctr',label:'Utility · Contratti gettonati'});
 if(rep['Extra Utility'])fields.push({group:'',key:'eu',label:'Extra Utility · Prodotti'});
 if(rep.Card)fields.push({group:'',key:'cardSilver',label:'Card Silver'},{group:'',key:'cardGold',label:'Card Gold'},{group:'',key:'cardPlatinum',label:'Card Platinum'},{group:'',key:'cardBusiness',label:'Card Business'});
 return fields;
}
function monthTotals(production,month){
 const t={ctr:0,gettoni:0,eu:0,cardSilver:0,cardGold:0,cardPlatinum:0,cardBusiness:0,persGettoni:0,persEu:0,persCard:0};
 Object.entries(production||{}).forEach(([date,en])=>{
  if(!date.startsWith(month))return;
  t.ctr+=+en.ctr||0;t.eu+=+en.eu||0;t.cardSilver+=+en.cardSilver||0;t.cardGold+=+en.cardGold||0;
  t.cardPlatinum+=+en.cardPlatinum||0;t.cardBusiness+=+en.cardBusiness||0;
  t.persGettoni+=+en.persCtr||0;t.persEu+=+en.persEu||0;t.persCard+=+en.persCard||0;
 });
 t.gettoni=t.ctr;return t;
}
function personalObjectives(role,month){
 const saved=(personalSession.objectives||{})[month]||{};
 const pick=(k)=>saved[k]>0?saved[k]:'';
 return{utility:pick('utility'),eu:pick('eu'),card:pick('card'),persUtility:pick('persUtility'),persEu:pick('persEu'),persCard:pick('persCard')};
}
function personalObjectiveGroups(){
 const s=personalSession,role=s.employee.role,month=s.month;
 const t=monthTotals(s.production,month),obj=personalObjectives(role,month);
 const saved=(s.objectives||{})[month]||{};
 const cardTot=t.cardSilver+t.cardGold+t.cardPlatinum+t.cardBusiness;
 const item=(label,done,target)=>({label,done:+done||0,target:+target||0});
 const pers={title:'Obiettivo personale',items:[]},rete={title:'Obiettivo di squadra',items:[]};
 if(role==='Local Manager'){
  pers.items=[item('Utility',t.persGettoni,obj.persUtility),item('Extra Utility',t.persEu,obj.persEu),item('Card',t.persCard,obj.persCard)];
  rete.items=[item('Utility',t.ctr+t.persGettoni,obj.utility),item('Extra Utility',t.eu+t.persEu,obj.eu),item('Card',cardTot+t.persCard,obj.card)];
 }else if(role==='Family Advisor'){
  pers.items=[item('Utility',t.ctr,obj.utility),item('Extra Utility',t.eu,obj.eu),item('Card',cardTot,obj.card)];
 }else if(role==='Regional Manager'){
  rete.items=[item('Utility',t.ctr,obj.utility),item('Extra Utility',t.eu,obj.eu),item('Card',cardTot,obj.card)];
 }else if(role==='Dipendente CAF'){
  pers.items=[item('Card',cardTot,obj.card)];
 }else{
  const rep=repartiForRole(role);
  if(rep.Utility)rete.items.push(item('Utility · Contratti gettonati',t.ctr,obj.utility));
  if(rep['Extra Utility'])rete.items.push(item('Extra Utility · Prodotti',t.eu,obj.eu));
  if(rep.Card)rete.items.push(item('Card',cardTot,obj.card));
  const hasUffici=['Direttore Commerciale Utility (DC Utility)','Direttore Sviluppo CAF (DS CAF)','Direttore Commerciale CAF (DC CAF)'].includes(role)||role.includes('Extra Utility');
  if(hasUffici)rete.items.push(item('Uffici a obiettivo',+saved.ufficiObj||0,role.includes('Extra Utility')?6:5));
 }
 return [pers,rete].filter(g=>g.items.length);
}
function objectiveGroupsHtml(){
 return '<div class="dash-obj-grid">'+personalObjectiveGroups().map(g=>
  '<div class="dash-obj-card"><h4>'+esc(g.title)+'</h4><div class="dash-obj-items">'+g.items.map(it=>{
   const pct=it.target>0?Math.min(100,Math.round(it.done/it.target*100)):0;
   const hit=it.target>0&&it.done>=it.target;
   const circ=2*Math.PI*40,off=circ*(1-pct/100);
   const flag=it.target>0?'<span class="obj-status'+(hit?'':' not')+'">'+(hit?'✓ Centrato':'✗ Non centrato')+'</span>':'';
   return '<div class="donut-wrap"><div class="donut"><svg width="96" height="96" viewBox="0 0 96 96">'
    +'<circle cx="48" cy="48" r="40" fill="none" stroke="#eef2f7" stroke-width="11"/>'
    +'<circle cx="48" cy="48" r="40" fill="none" stroke="'+(hit?'#16865b':'#f28c28')+'" stroke-width="11" stroke-linecap="round" stroke-dasharray="'+circ.toFixed(1)+'" stroke-dashoffset="'+off.toFixed(1)+'"/>'
    +'</svg><div class="donut-center"><b>'+it.done+(it.target>0?' / '+it.target:'')+'</b>'+(it.target>0?'<small>'+pct+'%</small>':'')+'</div></div>'
    +'<div class="donut-label">'+esc(it.label)+'</div>'+flag+'</div>';
  }).join('')+'</div></div>').join('')+'</div>';
}
function dashboardObjectivesHtml(){
 const s=personalSession,role=s.employee.role,month=s.month;
 const obj=personalObjectives(role,month);
 const saved=(s.objectives||{})[month]||{};
 const fixed=!!saved.fixed&&!s.objEditing;
 const dis=fixed?' disabled':'';
 const inp=k=>'<input class="obj-in" id="pobj_'+k+'" type="number" min="0" step="1" placeholder="Imposta" value="'+(obj[k]||'')+'"'+dis+'>';
 const row=(label,k)=>'<div class="estratto-row" style="grid-template-columns:118px 1fr"><span>'+esc(label)+'</span><div>'+inp(k)+'</div></div>';
 const box=(title,rows)=>'<div class="estratto-box"><h4>'+esc(title)+'</h4><div class="estratto-head" style="grid-template-columns:118px 1fr"><span></span><span>Obiettivo del mese</span></div>'+rows.join('')+'</div>';
 const boxes=[];
 if(role==='Local Manager'){
  boxes.push(box('Personale',[row('Utility','persUtility'),row('Extra Utility','persEu'),row('Card','persCard')]));
  boxes.push(box('Rete',[row('Utility','utility'),row('Extra Utility','eu'),row('Card','card')]));
 }else if(role==='Family Advisor'){
  boxes.push(box('Personale',[row('Utility','utility'),row('Extra Utility','eu'),row('Card','card')]));
 }else if(role==='Dipendente CAF'){
  boxes.push(box('Personale',[row('Card','card')]));
 }else if(role==='Regional Manager'){
  boxes.push(box('Rete',[row('Utility','utility'),row('Extra Utility','eu'),row('Card','card')]));
 }else{
  const rep=repartiForRole(role),rows=[];
  if(rep.Utility)rows.push(row('Utility','utility'));
  if(rep['Extra Utility'])rows.push(row('Extra Utility','eu'));
  if(rep.Card)rows.push(row('Card','card'));
  boxes.push(box('Rete',rows));
 }
 return '<h4 style="margin:14px 0 2px">Obiettivi mensili</h4>'
  +'<p class="note">'+(fixed?'Obiettivi confermati per il mese selezionato. Per apportare variazioni, utilizzare Modifica obiettivi.':'Inserire gli obiettivi mensili personali e di squadra.')+'</p>'
  +boxes.join('')
  +'<div class="dash-actions"><button class="btn orange" onclick="savePersonalObjectives()">Conferma obiettivi</button>'
  +'<button class="btn light" onclick="personalSession.objEditing=true;renderPersonalDashboard(document.getElementById(\'personalDash\'))">Modifica obiettivi</button></div>';
}
function renderPersonalDashboard(el){
 const s=personalSession;if(!s||!el)return;
 const today=dateKey(new Date());const month=s.month||today.slice(0,7);s.month=month;
 const date=s.date||today;s.date=date;
 const head='<div class="personal-card"><h3>'+esc(s.employee.name+' '+s.employee.surname)+'</h3>'
  +'<p class="note">'+esc(s.employee.role)+(s.employee.office?' · '+esc(s.employee.office):'')+'</p>';
 if(s.view!=='entry'){
  el.innerHTML=head
   +'<div class="dash-actions"><button class="btn orange" onclick="personalSession.entryMode=\'simula\';personalSession.simEntry=null;personalSession.view=\'entry\';renderPersonalDashboard(document.getElementById(\'personalDash\'))">Simula estratto</button>'
   +'<button class="btn orange" onclick="personalSession.entryMode=\'registra\';personalSession.simEntry=null;personalSession.view=\'entry\';renderPersonalDashboard(document.getElementById(\'personalDash\'))">Registra giornata</button>'
   +'<button class="btn light" onclick="downloadOwnEstrattoPdf()">Scarica PDF</button>'
   +(canDownloadAllPdf()?'<button class="btn light" onclick="downloadAllEstrattiPdf()">Scarica PDF tutti</button>':'')+'</div>'
   +'<div class="form-grid"><div class="field"><label>Mese</label><input id="pdMonth" type="month" value="'+month+'" onchange="personalSession.month=this.value;personalSession.objEditing=false;personalSession.date=this.value===\''+today.slice(0,7)+'\'?\''+today+'\':this.value+\'-01\';renderPersonalDashboard(document.getElementById(\'personalDash\'))"></div></div>'
   +'<p class="note" id="pdStatus"></p>'
   +objectiveGroupsHtml()
   +dashboardObjectivesHtml()
   +'<div id="pdSummary"></div></div>';
  renderPersonalSummary();return;
 }
 const entry=(s.entryMode==='simula'&&s.simEntry&&s.simDate===date)?s.simEntry:((s.production||{})[date]||{});
 const fields=prodFieldsForRole(s.employee.role);
 const obj=personalObjectives(s.employee.role,month);
 const role=s.employee.role;

 const hasUffici=['Direttore Commerciale Utility (DC Utility)','Direttore Sviluppo CAF (DS CAF)','Direttore Commerciale CAF (DC CAF)'].includes(role)||role.includes('Extra Utility');
 const hasVar=['Direttore Sviluppo Rete (DS Rete)','Regional Manager'].includes(role);
 const objIn=k=>'<input class="obj-in" id="pobj_'+k+'" type="number" min="0" step="1" placeholder="Imposta" value="'+(obj[k]||'')+'">';
 const dayIn=k=>'<input id="pd_'+k+'" type="number" min="0" step="1" placeholder="0" value="'+(entry[k]||'')+'">';
 const cardTypes='<div class="estratto-card-types">'+[['cardSilver','Silver'],['cardGold','Gold'],['cardPlatinum','Platinum'],['cardBusiness','Business']].map(([k,l])=>'<label>'+l+dayIn(k)+'</label>').join('')+'</div>';
 const isObj=false;
 const row=(label,objCell,dayCell)=>'<div class="estratto-row" style="grid-template-columns:118px 1fr"><span>'+esc(label)+'</span><div>'+(isObj?objCell:dayCell)+'</div></div>';
 const box=(title,rows)=>'<div class="estratto-box"><h4>'+esc(title)+'</h4><div class="estratto-head" style="grid-template-columns:118px 1fr"><span></span><span>'+(isObj?'Obiettivo del mese':'Giornaliero')+'</span></div>'+rows.join('')+'</div>';
 const boxes=[];
 if(role==='Local Manager'){
  boxes.push(box('Personale',[row('Utility',objIn('persUtility'),dayIn('persCtr')),row('Extra Utility',objIn('persEu'),dayIn('persEu')),row('Card',objIn('persCard'),dayIn('persCard'))]));
  boxes.push(box('Rete',[row('Utility',objIn('utility'),dayIn('ctr')),row('Extra Utility',objIn('eu'),dayIn('eu')),row('Card',objIn('card'),cardTypes)]));
 }else if(role==='Family Advisor'){
  boxes.push(box('Personale',[row('Utility',objIn('utility'),dayIn('ctr')),row('Extra Utility',objIn('eu'),dayIn('eu')),row('Card',objIn('card'),cardTypes)]));
 }else if(role==='Dipendente CAF'){
  boxes.push(box('Personale',[row('Card',objIn('card'),cardTypes)]));
 }else if(role==='Regional Manager'){
  const rows=[row('Utility',objIn('utility'),dayIn('ctr')),row('Extra Utility',objIn('eu'),dayIn('eu')),row('Card',objIn('card'),cardTypes)];
  if(s.view!=='objectives')rows.push(row('Bonus variabile €','—','<input id="pd_bonusVar" type="number" min="0" step="50" placeholder="0" value="'+(((s.objectives||{})[month]||{}).bonusVar||'')+'">'));
  boxes.push(box('Rete',rows));
 }else{
  const rep=repartiForRole(role),rows=[];
  if(rep.Utility)rows.push(row('Utility',objIn('utility'),dayIn('ctr')));
  if(rep['Extra Utility'])rows.push(row('Extra Utility',objIn('eu'),dayIn('eu')));
  if(rep.Card)rows.push(row('Card',objIn('card'),cardTypes));
  if(!isObj&&hasUffici)rows.push(row('Uffici a obiettivo','—','<input id="pd_ufficiObj" type="number" min="0" step="1" placeholder="0" value="'+(((s.objectives||{})[month]||{}).ufficiObj||'')+'">'));
  if(!isObj&&hasVar)rows.push(row('Bonus variabile €','—','<input id="pd_bonusVar" type="number" min="0" step="50" placeholder="0" value="'+(((s.objectives||{})[month]||{}).bonusVar||'')+'">'));
  boxes.push(box('Rete',rows));
 }
 const isSim=s.entryMode==='simula';
 const boxesHtml='<h4 style="margin:14px 0 2px">'+(isSim?'Simula estratto · simulazione libera, non salva':'Registra giornata · dettaglio caricato giornaliero')+'</h4>'+boxes.join('');
 el.innerHTML=head
  +'<div class="actions"><button class="btn light" onclick="personalSession.view=\'dashboard\';renderPersonalDashboard(document.getElementById(\'personalDash\'))">← Dashboard</button></div>'
  +'<div class="form-grid"><div class="field"><label>Mese</label><input id="pdMonth" type="month" value="'+month+'" onchange="personalSession.month=this.value;personalSession.date=this.value+\'-01\';renderPersonalDashboard(document.getElementById(\'personalDash\'))"></div>'
  +(isObj?'':'<div class="field"><label>Giorno</label><input id="pdDate" type="date" value="'+date+'" onchange="personalSession.date=this.value;personalSession.month=this.value.slice(0,7);renderPersonalDashboard(document.getElementById(\'personalDash\'))"></div>')+'</div>'
  +objectiveGroupsHtml()
  +boxesHtml
  +'<div class="actions" style="margin-top:12px">'+(isSim?'<button class="btn orange" onclick="simulatePersonalDay()">Calcola simulazione</button>':'<button class="btn orange" onclick="savePersonalDay()">Salva giornata</button>')+'<button class="btn light" onclick="downloadOwnEstrattoPdf()">Scarica PDF</button>'+(canDownloadAllPdf()?'<button class="btn light" onclick="downloadAllEstrattiPdf()">Scarica PDF tutti</button>':'')+'</div>'
  +'<p class="note" id="pdStatus"></p>'
  +'<div id="pdSummary"></div></div>';
 renderPersonalSummary();
}
function renderPersonalSummary(){
 const s=personalSession,el=document.getElementById('pdSummary');if(!s||!el)return;
 const month=s.month;
 const simProd=(s.entryMode==='simula'&&s.simEntry)?Object.assign({},s.production,{[s.simDate]:s.simEntry}):s.production;
 const totals=monthTotals(simProd,month);
 const objSaved=(s.objectives||{})[month]||{};
 const extra=(s.entryMode==='simula'&&s.simExtra)?s.simExtra:{};
 const inp=Object.assign({},totals,{ufficiObj:extra.ufficiObj!==undefined?extra.ufficiObj:(+objSaved.ufficiObj||0),bonusVar:extra.bonusVar!==undefined?extra.bonusVar:(+objSaved.bonusVar||0),obj:personalObjectives(s.employee.role,month)});
 const r=computeRete(s.employee.role,inp,db.commissions);
 const days=Object.entries(s.production||{}).filter(([d])=>d.startsWith(month)).sort();
 const dayText=en=>prodFieldsForRole(s.employee.role).filter(f=>+en[f.key]>0).map(f=>f.label.split('·').pop().trim()+' '+(+en[f.key])).join(' · ')||'—';
 el.innerHTML='<div class="card" style="margin-top:14px;text-align:center"><div class="kpi-label">'+((s.entryMode==='simula'&&s.simEntry)?'Simulazione libera — niente salvato':'Stipendio del mese finora')+'</div><div class="kpi" style="font-size:38px">'+money(r.total)+'</div>'
  +'<div class="kpi-note">Utility '+totals.ctr+' · Extra Utility '+totals.eu+' · Card '+r.cardTot+(s.employee.role==='Local Manager'?' · Personale '+totals.persGettoni+'/'+totals.persEu+'/'+totals.persCard:'')+'</div></div>'
  +'<h4 style="margin:16px 0 6px">Riepilogo provvigioni</h4><div class="table-wrap"><table><tbody>'
  +r.rows.filter(([l,a])=>a===null||a!==0).map(([l,a])=>a===null?'<tr class="sim-sep"><th colspan="2">'+esc(l)+'</th></tr>':'<tr'+(l.startsWith('Subtotale')?' class="sim-subtotal"':'')+'><th>'+esc(l)+'</th><td style="text-align:right"><b>'+money(a)+'</b></td></tr>').join('')
  +'<tr><th>TOTALE</th><td style="text-align:right"><b>'+money(r.total)+'</b></td></tr></tbody></table></div>'
  +'<h4 style="margin:16px 0 6px">Giornate inserite</h4>'
  +(days.length?'<div class="table-wrap"><table><tbody>'+days.map(([d,en])=>'<tr><td><b>'+esc(d.split('-').reverse().join('/'))+'</b></td><td>'+esc(dayText(en))+'</td><td style="text-align:right"><button class="btn light small" onclick="personalSession.date=\''+d+'\';personalSession.view=\'entry\';renderPersonalDashboard(document.getElementById(\'personalDash\'))">Modifica</button></td></tr>').join('')+'</tbody></table></div>':'<p class="note">Nessuna giornata inserita questo mese.</p>');
}
async function persistPersonal(){
 const s=personalSession;
 try{localStorage.setItem('ailcaf_personal_'+s.employee.id,JSON.stringify({production:s.production,objectives:s.objectives}))}catch(e){}
 if(s.creds){
  const res=await fetch('/api/personal/save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({username:s.creds.username,password:s.creds.password,production:s.production,objectives:s.objectives})});
  const data=await res.json().catch(()=>({}));
  if(!res.ok)throw new Error(data.error||'Salvataggio non riuscito');
  return;
 }
 const e=db.employees.find(x=>x.id===s.employee.id);
 if(e){const acc=Object.assign({},employeeAccount(e),{production:s.production,objectives:s.objectives});e.notes=writeAccountNotes(e.notes,acc);save();return}
 if(window.ailcafApi){
  const{data:row}=await window.ailcafApi.from('employees').select('notes').eq('id',s.employee.id).maybeSingle();
  const acc=Object.assign({},parseAccountNotes(row&&row.notes).account||{},{production:s.production,objectives:s.objectives});
  const{error}=await window.ailcafApi.from('employees').update({notes:writeAccountNotes(row&&row.notes,acc)}).eq('id',s.employee.id);
  if(error)throw error;
 }
}
async function savePersonalObjectives(){
 const s=personalSession;if(!s)return;
 const month=s.month;
 s.objectives=s.objectives||{};const obj=Object.assign({},s.objectives[month]||{});
 ['utility','eu','card','persUtility','persEu','persCard'].forEach(k=>{const el=document.getElementById('pobj_'+k);if(el)obj[k]=Number(el.value)||0});
 obj.fixed=1;s.objectives[month]=obj;s.objEditing=false;
 let msg='✓ Obiettivi confermati per il mese selezionato.';
 try{await persistPersonal()}
 catch(err){msg='Salvati su questo telefono, sincronizzazione non riuscita: '+(err.message||err)}
 s.view='dashboard';renderPersonalDashboard(document.getElementById('personalDash'));
 const st=document.getElementById('pdStatus');if(st)st.textContent=msg;
}
function simulatePersonalDay(){
 const s=personalSession;if(!s)return;
 const date=document.getElementById('pdDate').value||dateKey(new Date());
 s.date=date;s.month=date.slice(0,7);
 const entry={};
 prodFieldsForRole(s.employee.role).forEach(f=>{const v=Number(document.getElementById('pd_'+f.key)?.value)||0;if(v>0)entry[f.key]=v});
 s.simEntry=entry;s.simDate=date;
 const uff=document.getElementById('pd_ufficiObj'),bv=document.getElementById('pd_bonusVar');
 s.simExtra={};if(uff)s.simExtra.ufficiObj=Number(uff.value)||0;if(bv)s.simExtra.bonusVar=Number(bv.value)||0;
 renderPersonalDashboard(document.getElementById('personalDash'));
 const st=document.getElementById('pdStatus');if(st)st.textContent='Simulazione libera: niente salvato in dashboard.';
}
async function savePersonalDay(){
 const s=personalSession;if(!s)return;
 const date=document.getElementById('pdDate').value||dateKey(new Date());
 const month=date.slice(0,7);s.date=date;s.month=month;
 const entry={};
 prodFieldsForRole(s.employee.role).forEach(f=>{const v=Number(document.getElementById('pd_'+f.key)?.value)||0;if(v>0)entry[f.key]=v});
 s.production=s.production||{};
 if(Object.keys(entry).length)s.production[date]=entry;else delete s.production[date];
 s.objectives=s.objectives||{};const obj=Object.assign({},s.objectives[month]||{});
 ['utility','eu','card','persUtility','persEu','persCard'].forEach(k=>{const el=document.getElementById('pobj_'+k);if(el)obj[k]=Number(el.value)||0});
 const uff=document.getElementById('pd_ufficiObj');if(uff)obj.ufficiObj=Number(uff.value)||0;
 const bv=document.getElementById('pd_bonusVar');if(bv)obj.bonusVar=Number(bv.value)||0;
 s.objectives[month]=obj;
 const status=document.getElementById('pdStatus');if(status)status.textContent='Salvataggio…';
 let msg='✓ Giornata salvata. Totale aggiornato.';
 try{await persistPersonal()}
 catch(err){msg='Salvata su questo telefono, sincronizzazione non riuscita: '+(err.message||err)}
 renderPersonalDashboard(document.getElementById('personalDash'));
 const st2=document.getElementById('pdStatus');if(st2)st2.textContent=msg;
}
function startPersonalSession(employee,account,creds){
 let production=(account&&account.production)||{},objectives=(account&&account.objectives)||{};
 try{const local=JSON.parse(localStorage.getItem('ailcaf_personal_'+employee.id)||'null');
  if(local&&!Object.keys(production).length){production=local.production||production;objectives=local.objectives||objectives}}catch(e){}
 personalSession={employee,production,objectives,creds:creds||null,view:'dashboard',month:dateKey(new Date()).slice(0,7),date:dateKey(new Date())};
}
// Admin: il simulatore si riempie con la produzione del mese dell'agente selezionato.
function fillSimulatorFromProduction(e){
 if(!e||!ROLE_ORDER.includes(e.role))return;
 const acc=employeeAccount(e);const month=document.getElementById('deptMonth')?.value||dateKey(new Date()).slice(0,7);
 const t=monthTotals(acc.production||{},month);
 const set=(id,v)=>{const el=document.getElementById(id);if(el)el.value=v||''};
 set('rCtr',t.ctr);set('rEu',t.eu);set('rCardSilver',t.cardSilver);set('rCardGold',t.cardGold);
 set('rCardPlatinum',t.cardPlatinum);set('rCardBusiness',t.cardBusiness);
 set('rPersGettoni',t.persGettoni);set('rPersEu',t.persEu);set('rPersCard',t.persCard);
 const obj=(acc.objectives||{})[month]||{};
 set('rUfficiObj',obj.ufficiObj);set('rBonusVar',obj.bonusVar);
}


// ===== Scarica PDF estratto =====
// Damiano (admin/super admin) e Francesca (scope full) scaricano insieme
// gli estratti di tutti in un unico PDF; gli altri solo il proprio.
function canDownloadAllPdf(){
 if(['super_admin','admin'].includes(window.ailcafAppRole))return true;
 if(window.ailcafScope==='full')return true;
 if(personalSession&&personalSession.employee&&personalSession.employee.role==='Direttrice CAF')return true;
 return false;
}
function updatePdfAllButtons(){
 const b=document.getElementById('pdfAllBtnPayroll');
 if(b)b.style.display=canDownloadAllPdf()?'':'none';
}
function pdfMonthLabel(month){
 const d=new Date(month+'-01T12:00:00');
 return isNaN(d)?month:d.toLocaleDateString('it-IT',{month:'long',year:'numeric'});
}
function estrattoData(employee,production,objectives,month,sim){
 const saved=(objectives||{})[month]||{};
 const obj={utility:+saved.utility||0,eu:+saved.eu||0,card:+saved.card||0,persUtility:+saved.persUtility||0,persEu:+saved.persEu||0,persCard:+saved.persCard||0};
 const prod=sim?Object.assign({},production,{[sim.date]:sim.entry}):(production||{});
 const t=monthTotals(prod,month);
 const lines=[['Nome',employee.name+' '+employee.surname],['Ruolo',employee.role||'—'],['Ufficio',employee.office||'—'],['Mese',pdfMonthLabel(month)]];
 if(sim)lines.push(['Tipo','Simulazione libera — niente salvato']);
 let total=null;
 if(ROLE_ORDER.includes(employee.role)){
  const inp=Object.assign({},t,{ufficiObj:sim&&sim.extra&&sim.extra.ufficiObj!==undefined?sim.extra.ufficiObj:(+saved.ufficiObj||0),bonusVar:sim&&sim.extra&&sim.extra.bonusVar!==undefined?sim.extra.bonusVar:(+saved.bonusVar||0),obj});
  const r=computeRete(employee.role,inp,db.commissions);
  total=r.total;
  const objText=[obj.utility?'Utility '+obj.utility:'',obj.eu?'Extra Utility '+obj.eu:'',obj.card?'Card '+obj.card:'',obj.persUtility?'Utility personale '+obj.persUtility:'',obj.persEu?'Extra Utility personale '+obj.persEu:'',obj.persCard?'Card personale '+obj.persCard:''].filter(Boolean).join(' · ');
  lines.push(['Obiettivi del mese',objText||'Non impostati']);
  lines.push(['Numeri del mese','Utility '+t.ctr+' · Extra Utility '+t.eu+' · Card '+r.cardTot+(employee.role==='Local Manager'?' · Personale Utility '+t.persGettoni+' · Extra Utility '+t.persEu+' · Card '+t.persCard:'')]);
  lines.push(['Riepilogo provvigioni','']);
  r.rows.filter(([l,a])=>a===null||a!==0).forEach(([l,a])=>lines.push(a===null?[l,'']:[l,money(a)]));
  lines.push(['TOTALE',money(r.total)]);
 }else{
  lines.push(['Estratto','Per questo ruolo non è previsto il calcolo provvigioni Rete Vendita; la busta paga si simula dal Simulatore busta paga.']);
 }
 const days=Object.entries(prod||{}).filter(([d])=>d.startsWith(month)).sort();
 if(days.length){
  lines.push(['Giornate registrate','']);
  days.forEach(([d,en])=>{
   const txt=prodFieldsForRole(employee.role).filter(f=>+en[f.key]>0).map(f=>f.label+' '+(+en[f.key])).join(' · ')||'—';
   lines.push([d.split('-').reverse().join('/'),txt]);
  });
 }
 return {lines,total};
}
function buildEstrattoPdf(pages,fileName){
 if(!window.jspdf||!window.jspdf.jsPDF){alert('Generatore PDF non caricato. Ricarica la pagina.');return null}
 const doc=new window.jspdf.jsPDF();
 pages.forEach((page,idx)=>{
  if(idx>0)doc.addPage();
  doc.setFont('helvetica','bold');doc.setFontSize(18);doc.setTextColor(23,63,112);
  doc.text('AILCAF',18,20);
  doc.setFontSize(14);doc.setTextColor(30,30,30);
  doc.text(doc.splitTextToSize(page.title,174),18,32);
  doc.setFont('helvetica','normal');doc.setFontSize(10.5);
  let y=46;
  page.lines.forEach(([k,v])=>{
   const text=v===''||v===null||v===undefined?String(k):String(k)+': '+String(v);
   const wrapped=doc.splitTextToSize(text,174);
   if(y+wrapped.length*6>278){doc.addPage();y=20}
   if(v===''||v===null||v===undefined){doc.setFont('helvetica','bold');doc.text(wrapped,18,y);doc.setFont('helvetica','normal');}
   else doc.text(wrapped,18,y);
   y+=wrapped.length*6+3;
  });
 });
 doc.save(fileName);
 return doc;
}
function pdfFilePart(v){return String(v||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^A-Za-z0-9]+/g,'_').replace(/^_+|_+$/g,'')}
function downloadOwnEstrattoPdf(){
 const s=personalSession;if(!s){alert('Apri prima la tua dashboard.');return}
 const sim=(s.entryMode==='simula'&&s.simEntry)?{date:s.simDate,entry:s.simEntry,extra:s.simExtra}:null;
 const data=estrattoData(s.employee,s.production,s.objectives,s.month,sim);
 buildEstrattoPdf([{title:'Estratto '+(sim?'simulato ':'')+pdfMonthLabel(s.month),lines:data.lines}],
  'Estratto_'+pdfFilePart(s.employee.name)+'_'+pdfFilePart(s.employee.surname)+'_'+s.month+'.pdf');
}
function downloadSimulatorPdf(){
 const id=document.getElementById('deptEmployee')?.value;
 const e=(db.employees||[]).find(x=>x.id===id);
 const month=document.getElementById('deptMonth')?.value||dateKey(new Date()).slice(0,7);
 const role=document.getElementById('deptRole')?.value||(e?e.role:'');
 const employee=e||{name:'Simulazione',surname:'',role,office:''};
 let lines;
 if(payrollDept==='Rete Vendita'&&ROLE_ORDER.includes(role)){
  const inp=reteInputs();const r=computeRete(role,inp,db.commissions);
  lines=[['Nome',employee.name+' '+employee.surname],['Ruolo',role],['Ufficio',employee.office||'—'],['Mese',pdfMonthLabel(month)],['Tipo','Simulazione'],
   ['Numeri','Utility '+inp.ctr+' · Extra Utility '+inp.eu+' · Card '+r.cardTot+(role==='Local Manager'?' · Personale Utility '+inp.persGettoni+' · Extra Utility '+inp.persEu+' · Card '+inp.persCard:'')],
   ['Riepilogo provvigioni','']];
  r.rows.filter(([l,a])=>a===null||a!==0).forEach(([l,a])=>lines.push(a===null?[l,'']:[l,money(a)]));
  lines.push(['TOTALE',money(r.total)]);
 }else{
  const pe=(db.employees||[]).find(x=>x.id===document.getElementById('pEmployee')?.value);
  lines=[['Nome',pe?pe.name+' '+pe.surname:employee.name+' '+employee.surname],['Ruolo',document.getElementById('pRole')?.value||role],['Reparto',payrollDept],['Mese',pdfMonthLabel(month)],['Tipo','Simulazione busta paga'],
   ['Lordo mensile full-time',money(Number(document.getElementById('pGross')?.value)||0)],
   ['Netto mensile stimato',document.getElementById('pNetMonthly')?.textContent||'—'],
   ['Nota','Simulazione indicativa, non cedolino ufficiale.']];
 }
 buildEstrattoPdf([{title:'Estratto simulato '+pdfMonthLabel(month),lines}],
  'Estratto_'+pdfFilePart(employee.name)+'_'+pdfFilePart(employee.surname)+'_'+month+'.pdf');
}
function downloadAllEstrattiPdf(){
 if(!canDownloadAllPdf()){alert('Il PDF con tutti gli estratti è disponibile solo per Damiano e Francesca. Puoi scaricare il tuo estratto con Scarica PDF.');return}
 const payrollActive=document.querySelector('#payroll.active');
 const month=(payrollActive?(document.getElementById('deptMonth')?.value||''):'')||(personalSession&&personalSession.month)||document.getElementById('deptMonth')?.value||dateKey(new Date()).slice(0,7);
 const people=(db.employees||[]).filter(e=>!isFired(e)&&e.surname!=='Test')
  .sort((a,b)=>((ROLE_ORDER.indexOf(a.role)<0?99:ROLE_ORDER.indexOf(a.role))-(ROLE_ORDER.indexOf(b.role)<0?99:ROLE_ORDER.indexOf(b.role)))||String(a.surname).localeCompare(String(b.surname)));
 if(!people.length){alert('Nessun dipendente in anagrafica.');return}
 const pages=[];const summary=[];
 people.forEach(e=>{
  const own=personalSession&&personalSession.employee&&personalSession.employee.id===e.id;
  const acc=own?{production:personalSession.production,objectives:personalSession.objectives}:employeeAccount(e);
  const data=estrattoData(e,acc.production||{},acc.objectives||{},month,null);
  summary.push([e.surname+' '+e.name+' — '+e.role,data.total===null?'—':money(data.total)]);
  pages.push({title:'Estratto '+pdfMonthLabel(month)+' — '+e.name+' '+e.surname,lines:data.lines});
 });
 const cover={title:'Estratti '+pdfMonthLabel(month),lines:[['Dipendenti e agenti inclusi',people.length],['Licenziati','Esclusi'],['Riepilogo','']].concat(summary)};
 buildEstrattoPdf([cover].concat(pages),'Estratti_AILCAF_'+month+'.pdf');
}
updatePdfAllButtons();

renderAll();setPayrollDept('Rete Vendita');calculatePayroll();
</script>

<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.89.0/dist/umd/supabase.min.js" onerror="this.onerror=null;this.src='https://unpkg.com/@supabase/supabase-js@2.89.0/dist/umd/supabase.min.js'"></script>
<script>
(function(){
 const gate=document.getElementById("authGate"), form=document.getElementById("authForm");
 const errorBox=document.getElementById("authError"), submit=document.getElementById("authSubmit");
 const showError=(message)=>{errorBox.textContent=message;};
 let client=null;
 function initClient(){
  if(client)return client;
  if(!window.supabase||typeof window.supabase.createClient!=="function") throw new Error("Libreria di accesso non caricata. Ricarica la pagina.");
  client=window.supabase.createClient("https://shyvmcaanjsmqgcpgwhx.supabase.co","sb_publishable_LFT9s5zcLVA0DHRtr4eVcA_pMzY05kr");
  return client;
 }
 async function authorize(session){
  if(!session){document.body.classList.remove("auth-ok");gate.hidden=false;return false;}
  const api=initClient();
  const {data:profile,error}=await api.from("user_profiles").select("app_role,active,employee_id,area").eq("user_id",session.user.id).maybeSingle();
  if(error||!profile||profile.active!==true||!["super_admin","admin","programmatore","hr","supervisor","dipendente"].includes(profile.app_role)){
   await api.auth.signOut();
   document.body.classList.remove("auth-ok");gate.hidden=false;
   showError(profile&&!profile.active ? "Registrazione ricevuta: il Super Admin deve ancora attivare il tuo account." : "Account non autorizzato o ruolo non ancora abilitato.");
   return false;
  }
  const isSuperAdmin=profile.app_role==="super_admin";
  const isEmployee=profile.app_role==="dipendente";
  if(isEmployee){
   if(!profile.employee_id){await api.auth.signOut();showError("Account non associato a una scheda dipendente.");return false;}
   const {data:ownEmployee,error:ownError}=await api.from("employees").select("*").eq("id",profile.employee_id).maybeSingle();
   if(ownError||!ownEmployee){await api.auth.signOut();showError("Non è stato possibile caricare la tua anagrafica.");return false;}
   db.employees=[{id:ownEmployee.id,name:ownEmployee.first_name||"",surname:ownEmployee.last_name||"",tax:ownEmployee.tax_code||"",email:ownEmployee.email||"",phone:ownEmployee.phone||"",office:ownEmployee.site||"",officePhone:ownEmployee.office_phone||"",officeEmail:ownEmployee.office_email||"",officeAddress:(officeByName(ownEmployee.site||"")||{}).address||"",start:ownEmployee.hire_date||"",role:ownEmployee.job_title||"",area:ownEmployee.area||"",contractType:ownEmployee.contract_type||"",ral:"",status:ownEmployee.employment_status||"",address:ownEmployee.address||"",civic:ownEmployee.civic||"",cap:ownEmployee.postal_code||"",city:ownEmployee.city||"",province:ownEmployee.province||"",access:"Dipendente",durationType:ownEmployee.duration_type||"",months:ownEmployee.duration_months||null,end:ownEmployee.contract_end_date||"",hours:ownEmployee.weekly_hours||"",notes:""}];
   db.leaves=[];localStorage.setItem(KEY,JSON.stringify(db));
   document.querySelectorAll("nav button").forEach(b=>b.style.display=b.dataset.view==="personal"?"":"none");
   document.querySelectorAll("section.view").forEach(v=>v.style.display=v.id==="personal"?"":"none");
   const personalSelect=document.getElementById("personalEmployee");
   personalSelect.innerHTML='<option value="'+ownEmployee.id+'">La mia scheda</option>';personalSelect.value=ownEmployee.id;
   const panel=personalSelect.closest(".panel");if(panel)panel.style.display="none";
   document.querySelectorAll("#personalContent .personal-card").forEach(x=>x.remove());
   document.querySelector("#personal .sub").textContent="La tua area personale";
   document.querySelector("#personalContent").innerHTML='<div class="personal-card"><h3>'+esc(ownEmployee.first_name||"")+' '+esc(ownEmployee.last_name||"")+'</h3><p class="note">'+esc(ownEmployee.job_title||"")+' · '+esc(ownEmployee.site||"")+'</p><p><b>E-mail:</b> '+esc(ownEmployee.email||"")+'</p><p><b>Cellulare:</b> '+esc(ownEmployee.phone||"")+'</p><p><b>Ufficio di competenza:</b> '+esc(ownEmployee.site||"")+'</p><p><b>Contatti ufficio:</b> '+esc([ownEmployee.office_phone||(officeByName(ownEmployee.site||"")||{}).phone,ownEmployee.office_email||(officeByName(ownEmployee.site||"")||{}).email].filter(Boolean).join(' · '))+'</p><p><b>Area:</b> '+esc(ownEmployee.area||"")+'</p><p><b>Contratto:</b> '+esc(ownEmployee.contract_type||"Non indicato")+' · <b>Stato:</b> '+esc(ownEmployee.employment_status||"")+'</p></div><div id="personalDash"></div><div class="personal-card"><h3>Richieste ferie e permessi</h3><p class="note">La gestione delle richieste sarà attivata quando verrà completata la sincronizzazione sicura delle richieste HR.</p></div>';
   if(ROLE_ORDER.includes(ownEmployee.job_title||"")){startPersonalSession({id:ownEmployee.id,name:ownEmployee.first_name||"",surname:ownEmployee.last_name||"",role:ownEmployee.job_title||"",office:ownEmployee.site||""},parseAccountNotes(ownEmployee.notes).account||{},null);renderPersonalDashboard(document.getElementById("personalDash"));}
  }
  // Sincronizzazione iniziale anagrafica: il browser viene migrato solo se il database è vuoto.
  const employeeMapToDb=e=>({
   id:e.id,first_name:e.name||"",last_name:e.surname||"",tax_code:e.tax||null,phone:e.phone||null,email:e.email||null,
   site:e.office||null,office_phone:e.officePhone||null,office_email:e.officeEmail||null,hire_date:e.start||null,job_title:e.role||null,area:(["Centralino e Backoffice","call_center"].includes(e.area)?"call_center":"rete_caf"),contract_type:e.contractType||null,
   ral:e.ral!==""&&e.ral!=null?Number(e.ral):null,employment_status:({"Attivo":"attivo","In prova":"in_prova","Sospeso":"sospeso","Cessato":"cessato","Licenziato":"cessato","attivo":"attivo","in_prova":"in_prova","sospeso":"sospeso","cessato":"cessato"}[e.status]||"attivo"),address:[e.address,e.civic,e.postalCode||e.cap,e.city,e.province].filter(Boolean).join(", ")||null,
   civic:e.civic||null,postal_code:e.cap||null,city:e.city||null,province:e.province||null,access_profile:e.access||null,
   duration_type:e.durationType||null,duration_months:e.months?Number(e.months):null,contract_end_date:e.end||null,
   weekly_hours:e.hours!==""&&e.hours!=null?Number(e.hours):null,notes:e.notes||null
  });
  const employeeMapFromDb=e=>({
   id:e.id,name:e.first_name||"",surname:e.last_name||"",tax:e.tax_code||"",email:e.email||"",phone:e.phone||"",
   office:e.site||"",officePhone:e.office_phone||"",officeEmail:e.office_email||"",officeAddress:(officeByName(e.site||"")||{}).address||"",start:e.hire_date||"",role:e.job_title||"",area:e.area==="call_center"?"Centralino e Backoffice":"Rete",contractType:e.contract_type||"",
   ral:e.ral==null?"":String(e.ral),status:({"attivo":"Attivo","in_prova":"In prova","sospeso":"Sospeso","cessato":"Licenziato"}[e.employment_status]||"Attivo"),address:e.address||"",civic:e.civic||"",
   cap:e.postal_code||"",city:e.city||"",province:e.province||"",access:e.access_profile||"Dipendente",
   durationType:e.duration_type||"Indeterminato",months:e.duration_months||null,end:e.contract_end_date||"",
   hours:e.weekly_hours==null?"":String(e.weekly_hours),notes:e.notes||""
  });
  window.ailcafApi=api;window.ailcafAppRole=profile.app_role;if(typeof updatePdfAllButtons==="function")updatePdfAllButtons();window.ailcafUserEmail=session.user.email;{const cp=document.getElementById("commissionPanel");if(cp)cp.style.display=["super_admin","admin"].includes(profile.app_role)?"":"none";}
  window.ailcafApproveUser=async function(userId){
   const {error}=await api.from("user_profiles").update({active:true}).eq("user_id",userId);
   if(error)throw error;
   const el=document.getElementById("pendingRegistrationList");
   if(el)el.innerHTML='<p class="note">Account attivato. Aggiorna la pagina per vedere gli aggiornamenti.</p>';
  };
  window.ailcafDeleteEmployee=async function(id){if(!window.ailcafSupabaseReady)return;const {error}=await api.from("employees").delete().eq("id",id);if(error)throw error;};
  window.ailcafPersistEmployees=async function(){
   if(!window.ailcafSupabaseReady)return;
   if(!Array.isArray(db.employees)||!db.employees.length)return;
   const rows=db.employees.map(employeeMapToDb);
   let {error}=await api.from("employees").upsert(rows,{onConflict:"id"});
   if(error&&/office_phone|office_email/.test(error.message||'')){
    const stripped=rows.map(r=>{const x={...r};delete x.office_phone;delete x.office_email;return x});
    ({error}=await api.from("employees").upsert(stripped,{onConflict:"id"}));
   }
   if(error)throw error;
  };
  const {data:remoteEmployees,error:loadError}=await api.from("employees").select("*").order("created_at",{ascending:true});
  if(loadError)throw loadError;
  if((remoteEmployees||[]).length===0 && (db.employees||[]).length){
   const rows=db.employees.map(employeeMapToDb);
   let {error}=await api.from("employees").upsert(rows,{onConflict:"id"});
   if(error&&/office_phone|office_email/.test(error.message||'')){
    const stripped=rows.map(r=>{const x={...r};delete x.office_phone;delete x.office_email;return x});
    ({error}=await api.from("employees").upsert(stripped,{onConflict:"id"}));
   }
   if(error)throw error;
  }else if((remoteEmployees||[]).length){
   db.employees=remoteEmployees.map(employeeMapFromDb);
   localStorage.setItem(KEY,JSON.stringify(db));
   renderAll();
  }
  window.ailcafSupabaseReady=true;
  if(!isEmployee){try{const added=ensureSeedEmployees();if(added){renderAll();await window.ailcafPersistEmployees();}}catch(e){console.error('Seed anagrafiche:',e)}}
  if(isSuperAdmin){
   let pending=document.getElementById("pendingRegistrationPanel");
   if(!pending){
    pending=document.createElement("div");pending.id="pendingRegistrationPanel";pending.className="panel";
    pending.innerHTML='<div class="panel-head"><h3>Registrazioni in attesa di approvazione</h3></div><div id="pendingRegistrationList" class="note">Caricamento…</div>';
    const employeeView=document.getElementById("employees");employeeView.insertBefore(pending,employeeView.firstChild);
   }
   const {data:waiting,error:waitingError}=await api.from("user_profiles").select("user_id,employee_id,app_role,area").eq("active",false);
   const list=document.getElementById("pendingRegistrationList");
   if(waitingError)list.textContent="Impossibile caricare le registrazioni in attesa.";
   else if(!waiting.length)list.textContent="Nessuna registrazione in attesa.";
   else {
    const ids=waiting.map(x=>x.employee_id).filter(Boolean);
    const {data:people}=await api.from("employees").select("id,first_name,last_name,email").in("id",ids);
    list.innerHTML=waiting.map(p=>{const e=(people||[]).find(x=>x.id===p.employee_id);return '<div class="actions" style="justify-content:space-between;padding:10px 0;border-bottom:1px solid #eee"><span><b>'+((e?.first_name||"")+' '+(e?.last_name||""))+'</b> · '+(e?.email||"e-mail non trovata")+'</span><button class="btn orange small" onclick="ailcafApproveUser(\''+p.user_id+'\').then(()=>location.reload()).catch(e=>alert(e.message))">Approva accesso</button></div>'}).join("");
   }
  }
  gate.hidden=true;document.body.classList.add("auth-ok");
  document.getElementById("authUserLabel").textContent=session.user.email+" · "+({super_admin:"Super Admin",admin:"Admin",programmatore:"Programmatore",hr:"HR",supervisor:"Supervisor",dipendente:"Dipendente"}[profile.app_role]||profile.app_role);
  return true;
 }
 document.getElementById("showRegister").addEventListener("click",()=>{
  const panel=document.getElementById("registerPanel");panel.hidden=!panel.hidden;
  if(!panel.hidden)document.getElementById("registerEmail").focus();
 });
 document.getElementById("registerSubmit").addEventListener("click",async()=>{
  const button=document.getElementById("registerSubmit");
  const email=document.getElementById("registerEmail").value.trim().toLowerCase();
  const password=document.getElementById("registerPassword").value;
  showError("");
  if(!email||password.length<8){showError("Inserisci un'e-mail valida e una password di almeno 8 caratteri.");return;}
  button.disabled=true;button.textContent="Creazione account…";
  try{
   const api=initClient();
   const {data,error}=await api.auth.signUp({email,password,options:{emailRedirectTo:window.location.origin}});
   if(error)throw error;
   if(data.session){await api.auth.signOut();}
   showError("Richiesta inviata. Se l'e-mail è presente nell'anagrafica creata dal Super Admin, l'account verrà associato in attesa di attivazione. Controlla la posta per confermare l'indirizzo.");
  }catch(error){
   const msg=String(error&&error.message||error);
   if(msg.toLowerCase().includes("already registered"))showError("Questa e-mail risulta già registrata. Prova ad accedere o reimpostare la password.");
   else showError(msg);
  }finally{button.disabled=false;button.textContent="Crea account";}
 });
 form.addEventListener("submit",async function(event){
  event.preventDefault();
  submit.disabled=true;submit.textContent="Verifica in corso…";showError("");
  try{
   const api=initClient();
   let identity=document.getElementById("authIdentity").value.trim();
   const password=document.getElementById("authPassword").value;
   if(!identity.includes("@")&&identity.toLowerCase()!=="superadminailcaf"){
    const res=await fetch("/api/personal/login",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({username:identity.toLowerCase(),password})});
    const data=await res.json().catch(()=>({}));
    if(!res.ok)throw new Error(data.error||"Username o password non corrette");
    if(data.scope){
     window.ailcafReadOnlyFull=true;window.ailcafScope=data.scope;document.body.classList.add("scoped-readonly");
     if(Array.isArray(data.employees)){db.employees=data.employees;}
     db.contracts=[];db.leaves=[];db.documents=[];db.attendance=[];
     const allowed=data.scope==="full"?null:["dashboard","employees","payroll","personal"];
     document.querySelectorAll("nav button").forEach(b=>b.style.display=(!allowed||allowed.includes(b.dataset.view))?"":"none");
     document.querySelectorAll("section.view").forEach(v=>v.style.display=(!allowed||allowed.includes(v.id))?"":"none");
     const cp=document.getElementById("commissionPanel");if(cp)cp.style.display="none";
     startPersonalSession(data.employee,{production:data.production,objectives:data.objectives},{username:identity.toLowerCase(),password});
     const selPanel=document.getElementById("personalEmployee")?.closest(".panel");if(selPanel)selPanel.style.display="none";
     document.querySelector("#personal .sub").textContent="La tua dashboard";
     document.getElementById("personalContent").innerHTML='<div id="personalDash"></div>';
     renderAll();renderPersonalDashboard(document.getElementById("personalDash"));showView("dashboard");
     gate.hidden=true;document.body.classList.add("auth-ok");
     document.getElementById("authUserLabel").textContent=data.employee.name+" "+data.employee.surname+" · "+data.employee.role+(data.scope==="full"?" · Dashboard completa":" · Solo la tua rete");
     return;
    }
    startPersonalSession(data.employee,{production:data.production,objectives:data.objectives},{username:identity.toLowerCase(),password});
    document.querySelectorAll("nav button").forEach(b=>b.style.display=b.dataset.view==="personal"?"":"none");
    document.querySelectorAll("section.view").forEach(v=>v.style.display=v.id==="personal"?"":"none");
    document.getElementById("personal").classList.add("active");
    const selPanel=document.getElementById("personalEmployee")?.closest(".panel");if(selPanel)selPanel.style.display="none";
    document.querySelector("#personal .sub").textContent="La tua dashboard";
    document.getElementById("personalContent").innerHTML='<div id="personalDash"></div>';
    renderPersonalDashboard(document.getElementById("personalDash"));
    gate.hidden=true;document.body.classList.add("auth-ok");
    document.getElementById("authUserLabel").textContent=data.employee.name+" "+data.employee.surname+" · "+data.employee.role;
    return;
   }
   if(identity.toLowerCase()==="superadminailcaf") identity="Formazionehomeadvisor@gmail.com";
   const {data,error}=await api.auth.signInWithPassword({email:identity,password});
   if(error) throw error;
   await authorize(data.session);
  }catch(error){
   console.error("AiICAF login:",error);
   const msg=String(error&&error.message||error);
   if(msg.includes("Invalid login")) showError("Email o password non corrette.");
   else if(msg.includes("Failed to fetch")) showError("Connessione a Supabase non riuscita. Controlla la rete e riprova.");
   else showError(msg||"Accesso non riuscito. Riprova.");
  }finally{submit.disabled=false;submit.textContent="Accedi";}
 });
 document.getElementById("authLogout").addEventListener("click",async()=>{try{await initClient().auth.signOut();}finally{location.reload();}});
 try{
  const api=initClient();
  api.auth.getSession().then(({data,error})=>{if(error) throw error;return authorize(data.session);}).catch(e=>showError(e.message||"Impossibile verificare la sessione."));
 }catch(e){showError(e.message);}
})();
</script>


</body></html>
"""

@app.get("/")
def home():
    return render_template_string(HTML)


# --- Account personali Rete: login username/password generati in anagrafica ---
# Credenziali (hash) e produzione giornaliera vivono nelle note Supabase dell'anagrafica.
import hashlib
import json as _json
import urllib.parse
import urllib.request

_ACCOUNT_MARKER = "[[AILCAF_ACCOUNT]]"
_SUPABASE_URL = os.environ.get("SUPABASE_URL", "https://shyvmcaanjsmqgcpgwhx.supabase.co").rstrip("/")
_SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "sb_publishable_LFT9s5zcLVA0DHRtr4eVcA_pMzY05kr")


def _supabase_request(method, path, payload=None):
    req = urllib.request.Request(
        _SUPABASE_URL + "/rest/v1/" + path,
        method=method,
        data=_json.dumps(payload).encode() if payload is not None else None,
        headers={
            "apikey": _SUPABASE_KEY,
            "Authorization": "Bearer " + _SUPABASE_KEY,
            "Content-Type": "application/json",
            "Prefer": "return=representation",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as res:
        body = res.read().decode()
        return _json.loads(body) if body else None


def _parse_account(notes):
    s = str(notes or "")
    i = s.find(_ACCOUNT_MARKER)
    if i < 0:
        return s.strip(), {}
    try:
        return s[:i].strip(), _json.loads(s[i + len(_ACCOUNT_MARKER):])
    except Exception:
        return s[:i].strip(), {}


_SEED_PEOPLE = [['Enzo', 'Campagnuolo', 'Presidente (PRES)', 'Direzione / Rete nazionale', '', '', ''], ['Mirko', 'Chiaravalloti', 'Direttore Generale (DG)', 'Direzione / Rete nazionale', 'm.chiaravalloti@ailcaf.ai', '3349708042', ''], ['Stefano', 'Girini', 'Direttore Vendite (DV)', 'Direzione / Rete nazionale', 'direttorevenditesg@gmail.com', '', ''], ['Damiano', 'Pichezzi', 'Direttore Commerciale CAF (DC CAF)', 'Roma Tiburtina', 'd.pichezzi@ailcaf.ai', '3349208042', ''], ['Nicolò', 'Lamberti', 'Direttore Commerciale Extra Utility (DC Extra Utility)', 'Direzione / Rete nazionale', '', '', ''], ['Emanuele', 'Colaiacomo', 'Direttore Sviluppo Extra Utility (DS Extra Utility)', 'Direzione / Rete nazionale', '', '', ''], ['Roberto', 'Partoini', 'Direttore Commerciale Utility (DC Utility)', 'Direzione / Rete nazionale', '', '', ''], ['Carmela', 'Pizza', 'Direttore Sviluppo CAF (DS CAF)', 'Direzione / Rete nazionale', 'c.pizza@ailcaf.ai', '', ''], ['Matteo', 'Cinti', 'Direttore Sviluppo Rete (DS Rete)', 'Direzione / Rete nazionale', '', '', ''], ['Francesca', 'Innocenti', 'Direttrice CAF', 'Direzione / Rete nazionale', 'nicolsrls@libero.it', '', 'Dashboard completa e simulazione busta paga di tutti', 'Admin', 'Dipendente CAF'], ['Samuele', 'Galasso', 'Local Manager', 'Cinisello / Milano1', '', '', ''], ['Ilenia', 'Benatti', 'Local Manager', 'Curno / Bergamo', '', '', ''], ['Damiano', 'Danieli', 'Local Manager', 'Palestrina', '', '', ''], ['Andreas', 'Patrascu', 'Local Manager', 'Narni', '', '', ''], ['Letizia', 'Terzoli', 'Local Manager', 'Viterbo', '', '', ''], ['Simone', 'Baia', 'Local Manager', 'Roma2 Morena', '', '', ''], ['Alessandro', 'Galloni', 'Local Manager', 'Roma Tiburtina', '', '', ''], ['Mirko', 'Mazzoni', 'Local Manager', 'Roma Tiburtina', '', '', ''], ['Cloe', 'Caporello', 'Local Manager', '', '', '', 'Ufficio da assegnare'], ['Davide', 'Iannotta', 'Local Manager', 'Brindisi', '', '', ''], ['Angee', 'Novoa', 'Local Manager', 'Bari', '', '', ''], ['Pasquale', 'Cucinelli', 'Local Manager', 'Pulsano', '', '', ''], ['Patrizia', 'Bertone', 'Local Manager', 'Grottaglie', '', '', ''], ['Giuseppe', 'Ciampi', 'Local Manager', 'Lecce', '', '', ''], ['Salvatore', 'Esposito', 'Local Manager', 'Giugliano', '', '', ''], ['Francesco', 'Calabro', 'Local Manager', 'Corigliano', '', '', ''], ['Oscar', 'Iordache', 'Family Advisor', 'Curno / Bergamo', '', '', 'Responsabile: Ilenia Benatti'], ['Sabrina', 'Nejmi', 'Family Advisor', 'Curno / Bergamo', '', '', 'Responsabile: Ilenia Benatti'], ['Angela', 'Muscio', 'Family Advisor', 'Curno / Bergamo', '', '', 'Responsabile: Ilenia Benatti'], ['Claudio', 'Cappelli', 'Family Advisor', 'Viterbo', '', '', 'Responsabile: Letizia Terzoli'], ['Marco', 'Rinaldi', 'Family Advisor', 'Roma Tiburtina', '', '', 'Responsabile: Alessandro Galloni'], ['Gaetano', 'Ricci', 'Family Advisor', 'Roma Tiburtina', '', '', 'Responsabile: Alessandro Galloni'], ['Carola', 'Ortenzi', 'Family Advisor', 'Roma Tiburtina', '', '', 'Responsabile: Alessandro Galloni'], ['Elisa', 'Gandolfo', 'Family Advisor', 'Palestrina', '', '', 'Responsabile: Damiano Danieli'], ['Michael', 'Corrente', 'Family Advisor', 'Palestrina', '', '', 'Responsabile: Damiano Danieli'], ['Cristian', 'Baia', 'Family Advisor', 'Roma2 Morena', '', '', 'Responsabile: Simone Baia'], ['Matteo', 'Ferrara', 'Family Advisor', 'Lecce', '', '', 'Responsabile: Giuseppe Ciampi'], ['Graziana', 'Linoci', 'Family Advisor', 'Pulsano', '', '', 'Responsabile: Pasquale Cucinelli'], ['Angelo', 'Palumbo', 'Family Advisor', 'Pulsano', '', '', 'Responsabile: Graziana Linoci'], ['Gaia', 'Loforese', 'Family Advisor', 'Pulsano', '', '', 'Responsabile: Graziana Linoci'], ['Anna', 'Ferraro', 'Family Advisor', 'Giugliano', '', '', 'Responsabile: Salvatore Esposito'], ['Local Manager', 'Test', 'Local Manager', 'Roma Tiburtina', '', '', 'Anagrafica test'], ['Family Advisor', 'Test', 'Family Advisor', 'Roma Tiburtina', '', '', 'Anagrafica test - Responsabile: Local Manager Test']]

def _find_personal(username, password):
    # Account test Francesca richiesto da Damiano: funziona anche prima che
    # l'anagrafica venga materializzata dal primo login admin.
    if username == "francesca.innocenti":
        salt = "528f116b28ce2cec"
        digest = hashlib.sha256((salt + ":" + password).encode()).hexdigest()
        if digest == "8850f98ccfd6dc8df118e7e1c08126f0a4f3b7a85491a22c38d580d0c67c2aab":
            return ({
                "id": "francesca-innocenti-test",
                "first_name": "Francesca", "last_name": "Innocenti",
                "email": "nicolsrls@libero.it", "phone": "",
                "site": "Direzione / Rete nazionale", "job_title": "Direttrice CAF",
                "area": "caf", "access_profile": "Admin", "contract_type": "",
                "ral": None, "weekly_hours": None, "notes": "",
                "employment_status": "attivo",
            }, {"username": username, "salt": salt, "hash": digest,
                "fullAccess": True, "scope": "full", "production": {}, "objectives": {}})
    _TEST_ACCOUNTS = {
        "local.manager.test": ("92955d2a610a9ff1", "1cf8739de13b9aa16ffc17ce16dd101b30987077e5ac5f2db95bdbfe637b9acf", "local-manager-test", "Local Manager", "Test", "Local Manager"),
        "family.advisor.test": ("7c1069134d602741", "d9c381dc7530c7f394852eb931dbc3ab735fdd569573f2c1cf0729b98d9c21ff", "family-advisor-test", "Family Advisor", "Test", "Family Advisor"),
    }
    if username in _TEST_ACCOUNTS:
        salt, expected, tid, first, last, role = _TEST_ACCOUNTS[username]
        digest = hashlib.sha256((salt + ":" + password).encode()).hexdigest()
        if digest == expected:
            return ({
                "id": tid,
                "first_name": first, "last_name": last,
                "email": "", "phone": "",
                "site": "Roma Tiburtina", "job_title": role,
                "area": "rete", "access_profile": "Dipendente", "contract_type": "",
                "ral": None, "weekly_hours": None, "notes": "Anagrafica test",
                "employment_status": "attivo",
            }, {"username": username, "salt": salt, "hash": digest,
                "production": {}, "objectives": {}})
    rows = _supabase_request(
        "GET",
        "employees?select=id,first_name,last_name,email,phone,site,job_title,area,access_profile,contract_type,ral,weekly_hours,notes,employment_status&limit=1000",
    ) or []
    for row in rows:
        _, account = _parse_account(row.get("notes"))
        if account.get("username") != username:
            continue
        digest = hashlib.sha256((str(account.get("salt", "")) + ":" + password).encode()).hexdigest()
        if digest != account.get("hash"):
            return None, None
        if row.get("employment_status") == "cessato":
            return None, None
        return row, account
    return None, None


@app.post("/api/personal/login")
def personal_login():
    data = request.get_json(silent=True) or {}
    username = str(data.get("username", "")).strip().lower()
    password = str(data.get("password", ""))
    if not username or not password:
        return jsonify({"error": "Username o password mancanti"}), 400
    try:
        row, account = _find_personal(username, password)
    except Exception:
        return jsonify({"error": "Servizio non raggiungibile, riprova"}), 502
    if not row:
        return jsonify({"error": "Username o password non corrette"}), 401
    viewer_role = row.get("job_title") or ""
    director_roles = {
        "Direttore Sviluppo Rete (DS Rete)", "Direttore Sviluppo CAF (DS CAF)",
        "Direttore Commerciale Utility (DC Utility)",
        "Direttore Sviluppo Extra Utility (DS Extra Utility)",
        "Direttore Commerciale Extra Utility (DC Extra Utility)",
        "Direttore Commerciale CAF (DC CAF)",
        "Direttore Vendite (DV)", "Direttore Generale (DG)", "Presidente (PRES)",
    }
    # Francesca (Direttrice CAF/Admin): tutto, anche Dipendenti CAF e Ufficio.
    # Direttori da DS in su: dashboard e simulatore solo della loro rete.
    scope = "full" if (account.get("fullAccess") or viewer_role == "Direttrice CAF") else ("rete" if viewer_role in director_roles else None)
    payload = {
        "fullAccess": scope == "full",
        "scope": scope,
        "employee": {
            "id": row["id"],
            "name": row.get("first_name") or "",
            "surname": row.get("last_name") or "",
            "role": row.get("job_title") or "",
            "office": row.get("site") or "",
        },
        "production": account.get("production") or {},
        "objectives": account.get("objectives") or {},
    }
    if scope:
        rows = _supabase_request(
            "GET",
            "employees?select=id,first_name,last_name,email,phone,site,job_title,area,access_profile,contract_type,ral,weekly_hours,notes,employment_status&limit=1000",
        ) or []
        base_roles = {"Family Advisor", "Local Manager", "Regional Manager"}
        caf_directors = {"Direttore Sviluppo CAF (DS CAF)", "Direttore Commerciale CAF (DC CAF)"}
        top_roles = {"Direttore Vendite (DV)", "Direttore Generale (DG)", "Presidente (PRES)"}
        def _in_scope(r):
            if scope == "full" or r["id"] == row["id"]:
                return True
            role = r.get("job_title") or ""
            if role in base_roles:
                return True
            if viewer_role in caf_directors and role == "Dipendente CAF":
                return True
            if viewer_role in top_roles and role in director_roles:
                return True
            return False
        if not rows:
            rows = [{
                "id": "seed-" + str(i), "first_name": p[0], "last_name": p[1],
                "email": p[4] if len(p) > 4 else "", "phone": p[5] if len(p) > 5 else "",
                "site": p[3], "job_title": p[2],
                "area": "call_center" if (len(p) > 8 and p[8] == "Dipendente Ufficio") else "rete",
                "access_profile": p[7] if len(p) > 7 else "Dipendente",
                "contract_type": "", "ral": None, "weekly_hours": None,
                "notes": "", "employment_status": "attivo",
            } for i, p in enumerate(_SEED_PEOPLE)]
        employees = []
        for r in rows:
            if not _in_scope(r):
                continue
            _, acc = _parse_account(r.get("notes"))
            employees.append({
                "id": r["id"], "name": r.get("first_name") or "", "surname": r.get("last_name") or "",
                "tax": "", "email": r.get("email") or "", "phone": r.get("phone") or "",
                "office": r.get("site") or "", "officePhone": "", "officeEmail": "", "officeAddress": "",
                "area": "Dipendente Ufficio" if r.get("area") == "call_center" else ("Dipendente CAF" if r.get("job_title") in ("Dipendente CAF", "Direttrice CAF") else "Rete"),
                "role": r.get("job_title") or "", "access": r.get("access_profile") or "Dipendente",
                "contractType": r.get("contract_type") or "",
                "ral": "" if r.get("ral") is None else str(r.get("ral")),
                "hours": "" if r.get("weekly_hours") is None else str(r.get("weekly_hours")),
                "status": {"attivo": "Attivo", "in_prova": "In prova", "sospeso": "Sospeso", "cessato": "Licenziato"}.get(r.get("employment_status"), "Attivo"),
                "notes": _ACCOUNT_MARKER + _json.dumps({"production": acc.get("production") or {}, "objectives": acc.get("objectives") or {}}),
            })
        payload["employees"] = employees
    return jsonify(payload)


@app.post("/api/personal/save")
def personal_save():
    data = request.get_json(silent=True) or {}
    username = str(data.get("username", "")).strip().lower()
    password = str(data.get("password", ""))
    production = data.get("production")
    objectives = data.get("objectives")
    if not isinstance(production, dict) or not isinstance(objectives, dict):
        return jsonify({"error": "Dati non validi"}), 400
    try:
        row, account = _find_personal(username, password)
        if not row:
            return jsonify({"error": "Username o password non corrette"}), 401
        if row.get("id") in ("francesca-innocenti-test", "local-manager-test", "family-advisor-test"):
            return jsonify({"ok": True})
        text, _ = _parse_account(row.get("notes"))
        account = dict(account, production=production, objectives=objectives)
        notes = (text + "\n" if text else "") + _ACCOUNT_MARKER + _json.dumps(account)
        updated = _supabase_request(
            "PATCH",
            "employees?id=eq." + urllib.parse.quote(str(row["id"])),
            {"notes": notes},
        )
    except Exception:
        return jsonify({"error": "Salvataggio non riuscito, riprova"}), 502
    if not updated:
        return jsonify({"error": "Salvataggio non riuscito"}), 502
    return jsonify({"ok": True})


@app.get("/health")
def health():
    return jsonify({"status": "ok", "app": "AILCAF", "version": "scarica-pdf-estratto-tutti"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
