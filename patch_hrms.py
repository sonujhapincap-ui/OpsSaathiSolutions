#!/usr/bin/env python3
"""Usage: python3 patch_hrms.py original.html index.html
Converts the OpsSaathi HRMS page from the Claude-artifact database to Supabase.
Your logos and all other code are kept untouched."""
import sys

CDN = '<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js"></script>\n<script src="https://cdn.jsdelivr.net/npm/jspdf@2.5.1/dist/jspdf.umd.min.js"></script>\n<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>\n<script src="https://cdn.jsdelivr.net/npm/docx-preview@0.3.3/dist/docx-preview.min.js"></script>\n<script src="https://cdn.jsdelivr.net/npm/html2canvas@1.4.1/dist/html2canvas.min.js"></script>\n<script>\nconst LOGO='

NEW_INIT = r"""const SB_URL='https://yqxoqyexjgfesttjqjbo.supabase.co',SB_KEY='sb_publishable_Wi8UMz2YMBszf2CxYizRBQ_E9S5jugY';
const sb=supabase.createClient(SB_URL,SB_KEY,{auth:{persistSession:true,autoRefreshToken:true}});
const emailOf=i=>i.toLowerCase()+'@opssaathi.example.com',PW=p=>'ops-'+p;
const COLS=['employees','attendance','leaves','holidays','salary','payroll','profile','letters','paycfg','birthdays','regs','chats'],KEY={employees:'e',attendance:'a',leaves:'l',holidays:'h',salary:'s',payroll:'p',profile:'f',letters:'t',paycfg:'c',birthdays:'b',regs:'r',chats:'m'};
let SAL=[],PAY=[],PROF=[],LET=[],CFG=[],BDY=[],REG=[],ARAW=[],CHAT=[];
const SET={employees:x=>E=x,attendance:x=>{ARAW=x;mergeA()},leaves:x=>Lv=x,holidays:x=>H=x,salary:x=>SAL=x,payroll:x=>PAY=x,profile:x=>PROF=x,letters:x=>LET=x,paycfg:x=>CFG=x,birthdays:x=>BDY=x,regs:x=>{REG=x;mergeA()},chats:x=>CHAT=x};
let rows={employees:{},attendance:{},leaves:{},holidays:{},salary:{},payroll:{},profile:{},letters:{},paycfg:{},birthdays:{},regs:{},chats:{}},authed=false,authReady=false,showSetup=false,chan=null;
const push=n=>{SET[n](Object.keys(rows[n]).map(id=>Object.assign({id},rows[n][id])));ld[KEY[n]]=1};
async function loadAll(){for(const n of COLS){let from=0;const o={};for(;;){let q=sb.from('hrms_docs').select('id,data').eq('coll',n);if(n==='chats')q=q.or('updated_at.gte.'+new Date(Date.now()-30*864e5).toISOString()+',id.like.CFG_*');const r=await q.range(from,from+999);if(r.error)throw new Error(r.error.message);r.data.forEach(x=>o[x.id]=x.data);if(r.data.length<1000)break;from+=1000}rows[n]=o;push(n)}}
function listen(){if(chan)return;chan=sb.channel('hrms').on('postgres_changes',{event:'*',schema:'public',table:'hrms_docs'},p=>{const r=p.eventType==='DELETE'?p.old:p.new;if(!r||!rows[r.coll])return;if(p.eventType==='DELETE')delete rows[r.coll][r.id];else rows[r.coll][r.id]=r.data;push(r.coll);if(r.coll==='chats'&&chatLive())return;render()}).subscribe()}
const wr=(n,id)=>({
 async set(d){const r=await sb.from('hrms_docs').upsert({coll:n,id,data:d},{onConflict:'coll,id'});if(r.error)throw new Error(r.error.message);rows[n][id]=d;push(n);render()},
 async update(d){const nd=Object.assign({},rows[n][id]||{},d),r=await sb.from('hrms_docs').update({data:nd}).eq('coll',n).eq('id',id).select('id');if(r.error)throw new Error(r.error.message);if(!r.data||!r.data.length)throw new Error('Not permitted or record not found.');rows[n][id]=nd;push(n);render()},
 async delete(){const r=await sb.from('hrms_docs').delete().eq('coll',n).eq('id',id);if(r.error)throw new Error(r.error.message);delete rows[n][id];push(n);render()}});
db={collection:n=>({doc:id=>wr(n,id)})};
const activeCount=()=>E.filter(x=>x.role!=='superadmin'&&x.role!=='admin'&&coOf(x)===coOf(me)&&x.active!==false).length;
const limitOf=()=>{const a=emp(coOf(me));return a&&a.maxEmployees!=null?a.maxEmployees:null};
const limitTxt=()=>{const L=limitOf();return activeCount()+' active'+(L==null?' (no limit set)':' of '+L+' allowed')};
const limitMsg=L=>'Employee limit reached ('+L+'). Please contact the Super Admin to increase it.';
let editEmpId='';
const editEmpCard=()=>{const x=editEmpId&&emp(editEmpId);if(!x||x.role==='admin'||x.role==='superadmin'||coOf(x)!==coOf(me))return '';
 const mg=E.filter(y=>(y.role==='manager'||y.role==='admin')&&y.active!==false&&coOf(y)===coOf(me)&&y.id!==x.id);
 return '<div class="card"><h2>Edit employee: '+esc(x.name)+' ('+esc(x.id)+')</h2><div class="row">'+fld('Name','ee_n','text','value="'+esc(x.name)+'"')+fld('Department','ee_d','text','value="'+esc(x.dept||'')+'"')+fld('Branch Name','ee_b','text','list="brl" value="'+esc(x.branch||'')+'"')+fld('Joining date','ee_j','date','value="'+esc(x.joined||x.created||'')+'"')+'<div><label for="ee_r">Role</label><select id="ee_r"><option value="employee"'+(x.role==='employee'?' selected':'')+'>Employee</option><option value="manager"'+(x.role==='manager'?' selected':'')+'>Manager</option></select></div><div><label for="ee_m">Reporting manager</label><select id="ee_m"><option value="">- None (Admin approves) -</option>'+mg.map(y=>'<option value="'+esc(y.id)+'"'+(x.managerId===y.id?' selected':'')+'>'+esc(y.name)+' ('+esc(y.id)+')</option>').join('')+'</select></div></div>'+salForm('es_',SAL.find(s=>s.empId===x.id))+'<p class="mut">Changing the joining date changes the leave balance calculation. The employee ID cannot be changed. Use Reset PIN to change a PIN.</p><p class="row"><button data-a="saveEmp">Save changes</button><button class="s" data-a="closeEmp">Cancel</button></p><div class="err" id="er5"></div></div>'};
async function fn(body){const r=await sb.functions.invoke('hrms-admin',{body});if(r.error){let m=r.error.message;try{const j=await r.error.context.json();if(j&&j.error)m=j.error}catch(e){}return m}return r.data&&r.data.error?r.data.error:''}
async function start(id){offlineMode=false;me={id};authed=true;ld={e:0,a:0,l:0,h:0};render(1);
 try{await loadAll();applyQueueOverlay();listen();await offSave('');await syncPunches();await autoPayroll()}
 catch(e){if(isNet(e)&&offLoad(id)&&enterOffline(id,'')){note='No internet connection. You can still punch in and out; your punches will sync automatically.';render(1);return}
  note='Database error: '+(e.message||e);COLS.forEach(n=>ld[KEY[n]]=1)}render(1)}
async function doLogout(){offlineMode=false;offlinePin='';me=null;authed=false;if(chan){try{sb.removeChannel(chan)}catch(e){}chan=null}try{await sb.auth.signOut()}catch(e){}rows={employees:{},attendance:{},leaves:{},holidays:{},salary:{},payroll:{},profile:{},letters:{},paycfg:{},birthdays:{},regs:{},chats:{}};E=[];A=[];Lv=[];H=[];SAL=[];PAY=[];PROF=[];LET=[];CFG=[];BDY=[];REG=[];ARAW=[];CHAT=[];ld={e:0,a:0,l:0,h:0}}
const pinCard=()=>'<div class="card"><h2>Change my PIN</h2><div class="row">'+fld('New PIN (min 4)','cp_p','password')+'<div><button data-a="changePin">Change</button></div></div><div class="err" id="cp_m"></div></div>';
(async()=>{
  $('root').addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(b&&!b.disabled)act[b.dataset.a](b.dataset)});
  $('root').addEventListener('change',e=>{if(e.target.id==='calm'){calMonth=e.target.value;render(1)}else if(/^(ns_|es_)st$/.test(e.target.id||''))salSwitch(e.target.id.slice(0,3))});
  $('root').addEventListener('keydown',e=>{if(e.target.id==='chatin'&&e.key==='Enter'&&!e.shiftKey){e.preventDefault();act.chatSend({})}});
  $('root').addEventListener('input',e=>{if(e.target.id==='chatq'){const l=$('chatlist');if(l)l.innerHTML=chatListHtml(e.target.value)}{const m=/^(ns_|es_)(mctc|sc_)/.exec(e.target.id||'');if(m)salSum(m[1])}});
  $('root').addEventListener('focusout',()=>setTimeout(()=>{if(dirty&&!formBusy()&&!/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName))render(1)},50));
  sb.auth.onAuthStateChange(ev=>{if(ev==='SIGNED_OUT'&&authed)setTimeout(()=>doLogout().then(()=>render(1)),0)});
  try{const s=(await sb.auth.getSession()).data.session;if(s&&s.user&&s.user.email){authReady=true;await start(s.user.email.split('@')[0].toUpperCase());return}}catch(e){}
  if(navigator.onLine===false)note='You are offline. If you have logged in on this device before, enter your ID and PIN to punch in or out. Your punches will sync when the internet is back.';
  authReady=true;render(1)
})();
"""

NEW_GATE = r"""  if(offlineMode&&me&&authed){R.innerHTML=offlineView();return}
  if(!authReady||(authed&&!(ld.e&&ld.a&&ld.l&&ld.h))){R.innerHTML='<p class="mut">Loading…</p>';return}
  if(!authed)me=null;
  if(me){const x=emp(me.id);if(!x||x.active===false){me=null;authed=false;note='Your account is inactive or not set up. Contact your Admin.';doLogout()}else me=x}
  if(!me){R.innerHTML=showSetup?setup():login();return}
"""

NEW_ACTS = r""" async setup(){const n=$('sn').value.trim(),i=$('si').value.trim().toUpperCase(),p=$('sp').value,k=$('sk').value.trim();if(!n||!i||p.length<4||!k)return er('Enter name, ID, PIN (min 4) and the setup key.');
  er('Creating...');const m=await fn({action:'bootstrap',name:n,id:i,pin:p,key:k});if(m)return er(m);showSetup=false;note='Super Admin created. Please log in.';render(1)},
 async login(){const i=$('li').value.trim().toUpperCase(),p=$('lp').value;note='';if(!i||!p)return er('Enter ID and PIN.');if(navigator.onLine===false)return offlineLogin(i,p);er('Signing in...');
  let r;try{r=await withTimeout(sb.auth.signInWithPassword({email:emailOf(i),password:PW(p)}),10000)}catch(e){r={error:e}}
  if(r.error){if(isNet(r.error)){if(offLoad(i))return offlineLogin(i,p);return er('Cannot reach the server. Please check your internet connection.')}return er('Invalid ID or PIN.')}
  tab='day';await start(i);if(authed&&!offlineMode)offSave(p)},
 async logout(){await doLogout();render(1)},
 showSetup(){showSetup=true;note='';render(1)},
 hideSetup(){showSetup=false;render(1)},
 async changePin(){const p=$('cp_p').value,m=$('cp_m');if(p.length<4){m.textContent='PIN must be at least 4 characters.';return}const r=await sb.auth.updateUser({password:PW(p)});m.textContent=r.error?r.error.message:'PIN changed.';if(!r.error){$('cp_p').value='';offSave(p)}},
 editEmp(d){editEmpId=d.i;render(1)},
 closeEmp(){editEmpId='';render(1)},
 async saveEmp(){const x=emp(editEmpId),m=$('er5');if(me.role!=='admin'||!x||x.role==='admin'||x.role==='superadmin'||coOf(x)!==me.id)return;
  const n=$('ee_n').value.trim(),r=$('ee_r').value,mg=$('ee_m').value,j=$('ee_j').value;
  if(!n){m.textContent='Name is required.';return}
  if(!j){m.textContent='Joining date is required.';return}
  if(!['employee','manager'].includes(r))return;
  if(mg===x.id){m.textContent='A person cannot report to themselves.';return}
  if(x.role==='manager'&&r==='employee'&&E.some(y=>y.managerId===x.id&&y.active!==false)){m.textContent='This manager still has people reporting to them. Change their reporting manager first.';return}
  const S=readSal('es_');if(typeof S==='string'){m.textContent=S;return}
  m.textContent='Saving...';
  try{await db.collection('employees').doc(x.id).update({name:n,dept:$('ee_d').value.trim(),branch:$('ee_b').value.trim(),joined:j,role:r,managerId:mg});const ex=SAL.find(s=>s.empId===x.id);if(S&&S.keep){}else if(S)await db.collection('salary').doc(x.id).set(salDoc(x.id,S));else if(ex)await db.collection('salary').doc(x.id).delete();note=S?ctcNote(S).trim():'';editEmpId='';render(1)}catch(e){m.textContent=e.message}},
 pm(d){payMonth=d.m;render(1)},
 async genPay(d){const ym=d.m;if(me.role!=='admin'||!prevMonths(6).includes(ym))return;
  const lwf=$('pr_lwf').checked,list=CE().filter(e=>(e.role==='employee'||e.role==='manager')&&e.active!==false&&SAL.some(s=>s.empId===e.id));
  if(!list.length)return er('No employee has a salary structure yet. Add it from Employees, then Edit.');
  if(PAY.some(p=>p.month===ym&&p.co===me.id)&&!confirm('Payroll for '+monthName(ym)+' already exists. Regenerate and overwrite it?'))return;
  er('Generating...');let n=0;
  try{for(const e of list){const r=payCalc(e,ym,lwf);if(r){await db.collection('payroll').doc(e.id+'_'+ym).set(r);n++}}}catch(e){return er('Could not save payroll: '+e.message)}
  payMonth=ym;note='Payroll for '+monthName(ym)+' generated for '+n+' employees.';render(1)},
 payCsv(d){const rs=PAY.filter(p=>p.month===d.m&&p.co===me.id).sort((a,b)=>String(a.empName).localeCompare(String(b.empName)));if(!rs.length)return er('No payroll for this month yet. Generate it first.');
  const nms=k=>{const o=[];rs.forEach(p=>payLines(p)[k].forEach(x=>{if(o.indexOf(x[0])<0)o.push(x[0])}));return o},en=nms('earn'),dn=nms('ded'),rn=nms('er'),g=(p,k,n)=>{const x=payLines(p)[k].find(y=>y[0]===n);return x?x[1]:''};
  const r=[['Employee ID','Name','Department','Branch','Month','Days in month','Paid days','Loss of pay days','Gross (full month)'].concat(en,['Gross earned'],dn,['Total deductions','Net pay'],rn,['Monthly CTC'])];
  rs.forEach(p=>r.push([p.empId,p.empName,p.dept,p.branch,p.month,p.calDays,p.paidDays,p.lopDays,p.grossFull].concat(en.map(n=>g(p,'earn',n)),[p.gross],dn.map(n=>g(p,'ded',n)),[p.totalDed,p.net],rn.map(n=>g(p,'er',n)),[p.ctcMonthly])));save('Payroll_'+d.m+'.csv',r)},
 slip(d){const p=PAY.find(x=>x.id===d.i);if(!p)return;if(!(window.jspdf&&window.jspdf.jsPDF)){note='The PDF library could not load. Check your internet connection and refresh.';render(1);return}
  try{slipPdf(p).save('Payslip_'+p.empId+'_'+p.month+'.pdf')}catch(e){note='Could not create the PDF: '+e.message;render(1)}},
 editProf(d){editProfId=d.i;render(1)},
 closeProf(){editProfId='';render(1)},
 async saveProf(){const x=emp(editProfId),m=$('er6');if(me.role!=='admin'||!x||x.role==='admin'||x.role==='superadmin'||coOf(x)!==me.id)return;
  const P=readProf('epf_');if(typeof P==='string'){m.textContent=P;return}if(!P){m.textContent='Nothing to save yet.';return}
  m.textContent='Saving and uploading...';
  try{await storeProf(x.id,P);editProfId='';note='Profile saved for '+x.name+'.';render(1)}catch(e){m.textContent=e.message}},
 async viewDoc(d){const w=window.open('','_blank'),r=await sb.storage.from('hrms-docs').createSignedUrl(d.i,120);
  if(r.error||!r.data){if(w)w.close();note='Could not open the document: '+(r.error?r.error.message:'not found');render(1);return}
  if(w)w.location.href=r.data.signedUrl;else window.location.href=r.data.signedUrl},
 async saveMyProf(){if(me.role==='admin'||me.role==='superadmin')return;const m=$('er7');
  const P=readProf('mpf_');if(typeof P==='string'){m.textContent=P;return}if(!P){m.textContent='Nothing to save yet.';return}
  m.textContent='Saving and uploading...';
  try{const old=PROF.find(y=>y.empId===me.id),ob=(old&&old.bank)||{},nb=P.f.bank||{},ask=['name','acc','ifsc','branch'].some(k=>(nb[k]||'')!==(ob[k]||''))&&['name','acc','ifsc','branch'].some(k=>nb[k]);
   await storeProf(me.id,P);note=ask?'Your profile was saved. Your bank details change was sent to your Admin for approval.':'Your profile was saved.';render(1)}catch(e){m.textContent=e.message}},
 dropFailed(){qSave(qLoad().filter(x=>!x.err));render(1)},
 async cancelBank(){const cur=rows.profile[me.id];if(!cur||!cur.pendingBank)return;const nd=Object.assign({},cur);delete nd.pendingBank;nd.updated=new Date().toISOString();nd.updatedBy=me.id;
  try{await db.collection('profile').doc(me.id).set(nd);note='Your bank details change request was cancelled.';render(1)}catch(e){note=e.message;render(1)}},
 async bankDec(d){const cur=rows.profile[d.i];if(me.role!=='admin'||!cur||!cur.pendingBank||cur.co!==me.id)return;
  const rm=($('bk_'+d.i)||{value:''}).value.trim();
  if(d.s==='Rejected'&&!rm){note='Please type a short reason in the Remark box before rejecting.';render(1);return}
  const nd=Object.assign({},cur),pb=nd.pendingBank;delete nd.pendingBank;
  if(d.s==='Approved')nd.bank={name:pb.name||'',acc:pb.acc||'',ifsc:pb.ifsc||'',branch:pb.branch||''};
  nd.bankNote={status:d.s,at:new Date().toISOString(),by:me.id,remark:rm};nd.updated=new Date().toISOString();nd.updatedBy=me.id;
  try{await db.collection('profile').doc(d.i).set(nd);note='Bank details change '+d.s.toLowerCase()+' for '+nm(d.i)+'.';render(1)}catch(e){note=e.message;render(1)}},
"""

NEW_CSS = r"""@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
:root{--bg:#f3f2ff;--card:rgba(255,255,255,.84);--tx:#1d1a3b;--mut:#66638c;--ac:#6d5dfc;--grad:linear-gradient(135deg,#6366f1 0%,#8b5cf6 55%,#d946ef 100%);--bd:rgba(109,93,252,.16);--th:rgba(109,93,252,.09);--hov:rgba(109,93,252,.06);--ok:#059669;--er:#e11d48;--wn:#d97706;--sh:0 12px 32px -14px rgba(76,64,200,.32),0 2px 6px rgba(76,64,200,.06);--bgimg:radial-gradient(900px 520px at 6% -6%,rgba(139,92,246,.24),transparent 60%),radial-gradient(800px 480px at 100% 0%,rgba(34,211,238,.2),transparent 55%),radial-gradient(700px 520px at 50% 112%,rgba(236,72,153,.15),transparent 60%);box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0a0e1f;--card:rgba(22,27,54,.74);--tx:#eaeefc;--mut:#98a2cc;--ac:#8b8cff;--bd:rgba(255,255,255,.09);--th:rgba(139,140,255,.13);--hov:rgba(139,140,255,.08);--ok:#34d399;--er:#fb7185;--wn:#fbbf24;--sh:0 16px 38px -16px rgba(0,0,0,.75);--bgimg:radial-gradient(900px 520px at 6% -6%,rgba(99,102,241,.38),transparent 60%),radial-gradient(800px 480px at 100% 0%,rgba(14,165,233,.24),transparent 55%),radial-gradient(700px 520px at 50% 112%,rgba(217,70,239,.22),transparent 60%);color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0a0e1f;--card:rgba(22,27,54,.74);--tx:#eaeefc;--mut:#98a2cc;--ac:#8b8cff;--bd:rgba(255,255,255,.09);--th:rgba(139,140,255,.13);--hov:rgba(139,140,255,.08);--ok:#34d399;--er:#fb7185;--wn:#fbbf24;--sh:0 16px 38px -16px rgba(0,0,0,.75);--bgimg:radial-gradient(900px 520px at 6% -6%,rgba(99,102,241,.38),transparent 60%),radial-gradient(800px 480px at 100% 0%,rgba(14,165,233,.24),transparent 55%),radial-gradient(700px 520px at 50% 112%,rgba(217,70,239,.22),transparent 60%);color-scheme:dark}
html{scroll-padding-top:env(safe-area-inset-top,0px)}
body{margin:0;min-height:100vh;background-color:var(--bg);background-image:var(--bgimg);background-attachment:fixed;color:var(--tx);font:15px/1.55 'Plus Jakarta Sans',system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased}
main{max-width:1080px;margin:0 auto;padding:18px 14px 56px}
h1{font-size:22px;margin:0;font-weight:800;letter-spacing:-.02em;background:var(--grad);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent}
h2{font-size:17px;margin:0 0 12px;font-weight:700;letter-spacing:-.01em;display:flex;align-items:center;gap:9px}
h2::before{content:"";flex:none;width:9px;height:9px;border-radius:50%;background:var(--grad);box-shadow:0 0 0 4px rgba(139,92,246,.2)}
.mut{color:var(--mut);font-size:13px}
.card{position:relative;overflow:hidden;background:var(--card);-webkit-backdrop-filter:blur(14px) saturate(140%);backdrop-filter:blur(14px) saturate(140%);border:1px solid var(--bd);border-radius:18px;padding:18px;margin-bottom:16px;box-shadow:var(--sh);animation:rise .45s ease both}
.card::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:var(--grad)}
.card[style*="max-width"]{box-shadow:0 34px 70px -24px rgba(99,102,241,.5),var(--sh)}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px}
label{display:block;font-size:12.5px;font-weight:600;color:var(--mut);letter-spacing:.02em;margin:0 0 5px}
input[type=checkbox]{width:auto;accent-color:var(--ac)}
.logo{background:#fff;border-radius:12px;padding:4px;height:50px;width:auto;box-shadow:0 6px 16px -6px rgba(0,0,0,.35)}
.brand{display:flex;align-items:center;gap:14px}
input,select,textarea{width:100%;box-sizing:border-box;padding:10px 12px;border:1px solid var(--bd);border-radius:12px;background:rgba(127,127,170,.08);color:var(--tx);font:inherit;transition:border-color .15s,box-shadow .15s,background .15s}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--ac);background:rgba(127,127,170,.04);box-shadow:0 0 0 4px rgba(124,108,252,.22)}
button{background:var(--grad);color:#fff;border:0;border-radius:12px;padding:10px 16px;font-family:inherit;font-weight:600;font-size:14px;cursor:pointer;box-shadow:0 10px 20px -10px rgba(99,102,241,.85);transition:transform .15s,box-shadow .15s,filter .15s,background .15s}
button:hover{transform:translateY(-1px);filter:brightness(1.08)}
button:active{transform:translateY(0)}
button:focus-visible{outline:3px solid rgba(124,108,252,.5);outline-offset:2px}
button.s{background:transparent;color:var(--ac);border:1px solid var(--bd);box-shadow:none}
button.s:hover{background:var(--th);border-color:var(--ac);filter:none}
button.g{background:linear-gradient(135deg,#10b981,#059669);box-shadow:0 10px 20px -10px rgba(5,150,105,.85)}
button.r{background:linear-gradient(135deg,#fb7185,#e11d48);box-shadow:0 10px 20px -10px rgba(225,29,72,.85)}
button:disabled{opacity:.45;cursor:default;transform:none;filter:none;box-shadow:none}
.bar{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:16px;padding:12px 16px;background:var(--card);-webkit-backdrop-filter:blur(14px) saturate(140%);backdrop-filter:blur(14px) saturate(140%);border:1px solid var(--bd);border-radius:18px;box-shadow:var(--sh)}
.tabs{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:16px;padding:6px;background:var(--card);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border:1px solid var(--bd);border-radius:16px;box-shadow:var(--sh)}
.tabs button{border-radius:11px;padding:8px 15px}
.tabs button.s{background:transparent;color:var(--mut);border:1px solid transparent}
.tabs button.s:hover{color:var(--ac);background:var(--th);border-color:transparent}
.card .tabs{padding:0;background:transparent;border:0;box-shadow:none;-webkit-backdrop-filter:none;backdrop-filter:none}
.tw{overflow-x:auto;border:1px solid var(--bd);border-radius:14px}
table{border-collapse:collapse;width:100%;font-size:13px;white-space:nowrap}
th,td{padding:9px 12px;border-bottom:1px solid var(--bd);text-align:left}
th{background:var(--th);font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--mut)}
tr:last-child td{border-bottom:0}
tr:hover td{background:var(--hov)}
.k{position:relative;border:1px solid var(--bd);border-radius:16px;padding:14px 16px;background:linear-gradient(160deg,var(--th),transparent 70%)}
.k b{display:block;font-size:28px;font-weight:800;letter-spacing:-.02em;margin-top:2px}
.p{color:var(--wn)}.ap{color:var(--ok)}.rj{color:var(--er)}
.err{color:var(--er);font-size:13px;font-weight:600;margin-top:8px}
a{color:var(--ac);font-weight:600}
details{margin-top:12px;border:1px dashed var(--bd);border-radius:14px;padding:2px 14px 14px}
summary{cursor:pointer;font-weight:700;color:var(--ac);padding:10px 0}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:end}.row>div{flex:1;min-width:140px}
@media (max-width:560px){main{padding:12px 10px 48px}.card{padding:14px;border-radius:16px}h1{font-size:19px}}
@media (prefers-reduced-motion:reduce){.card{animation:none}button{transition:none}}
table.cal{table-layout:fixed;width:100%;white-space:normal}
table.cal th{padding:0 2px 6px;background:transparent;border:0;text-align:center}
table.cal .wd{display:block;background:var(--th);color:var(--ac);border-radius:8px;padding:4px 0;font-size:12px;font-weight:600;letter-spacing:0;text-transform:none}
table.cal td{height:64px;padding:4px 3px;border:1px solid var(--bd);vertical-align:top;text-align:center;white-space:normal}
table.cal td.tod{background:rgba(250,204,21,.18)}
.cd{display:block;text-align:right;font-size:14px;font-weight:600;color:var(--tx);padding-right:3px}
.cb{display:block;margin-top:4px;padding:2px 0;border-radius:6px;font-size:11px;font-weight:700;line-height:1.3;overflow:hidden}
.k_g{background:rgba(5,150,105,.16);color:var(--ok)}.k_r{background:rgba(225,29,72,.14);color:var(--er)}
.k_b{background:rgba(59,130,246,.16);color:#2563eb}.k_bt{color:#2563eb}
.k_h{background:rgba(245,158,11,.22);color:var(--wn)}.k_ht{color:var(--wn)}
.k_p{background:rgba(139,92,246,.16);color:var(--ac)}.k_pt{color:var(--ac)}
.k_o{background:rgba(249,115,22,.16);color:#ea580c}.k_n{color:var(--mut);font-weight:600}
.cs{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 18px;padding:10px 12px;margin-top:10px;border-radius:12px;background:var(--th);font-weight:700;font-size:14px}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .k_b,:root:not([data-theme="light"]) .k_bt{color:#7aa2ff}:root:not([data-theme="light"]) .k_o{color:#fb923c}}
:root[data-theme="dark"] .k_b,:root[data-theme="dark"] .k_bt{color:#7aa2ff}:root[data-theme="dark"] .k_o{color:#fb923c}
.bi{display:flex;align-items:center;gap:10px;padding:9px 2px;border-bottom:1px solid var(--bd)}.bi:last-child{border-bottom:0}
.bn{flex:1;font-weight:700;min-width:0;overflow-wrap:anywhere}
.cb.bt{display:inline-block;margin:0;padding:3px 10px;font-size:12px;white-space:nowrap}
@media (max-width:560px){table.cal td{height:56px;padding:3px 1px}.cd{font-size:13px;padding-right:2px}.cb{font-size:10px;margin-top:3px}.cs{font-size:13px;gap:4px 12px}}
"""

PAY_JS = r"""const mny=n=>Number(n||0).toLocaleString('en-IN',{minimumFractionDigits:2,maximumFractionDigits:2});
const monthName=ym=>{const a=ym.split('-').map(Number);return new Date(a[0],a[1]-1,1).toLocaleString('en-IN',{month:'long',year:'numeric'})};
const prevMonths=n=>{const o=[],d=new Date();d.setDate(1);for(let i=0;i<n;i++){d.setMonth(d.getMonth()-1);o.push(d.getFullYear()+'-'+pad(d.getMonth()+1))}return o};
let payMonth='';
const SALF=[['ctc','CTC (yearly)'],['ih','In-hand salary'],['pfe','PF - employee'],['pfr','PF - employer'],['esie','ESI - employee'],['esir','ESI - employer'],['lwf','LWF amount']];
const salFormOld=(p,s)=>{const v={ctc:s&&s.ctc,ih:s&&s.inHand,pfe:s&&s.pfEmp,pfr:s&&s.pfEr,esie:s&&s.esiEmp,esir:s&&s.esiEr,lwf:s&&s.lwf};
 return '<h3 style="margin:14px 0 6px;font-size:15px">Salary structure <span class="mut">(optional, amounts in Rs.; CTC is yearly, all others are monthly)</span></h3><div class="row">'+SALF.map(f=>fld(f[1],p+f[0],'number','min="0" step="any" value="'+(v[f[0]]==null?'':v[f[0]])+'"')).join('')+'</div>'};
const readSalOld=p=>{const o={};let any=false;for(const f of SALF){const t=$(p+f[0]).value.trim();if(t!=='')any=true;o[f[0]]=t===''?0:parseFloat(t);if(isNaN(o[f[0]])||o[f[0]]<0)return 'Salary amounts must be numbers of 0 or more.'}
 if(!any)return null;if(!(o.ctc>0)||!(o.ih>0))return 'To save a salary structure, enter at least the CTC and the in-hand salary.';return o};
const salDocOld=(id,o)=>({empId:id,co:me.id,ctc:o.ctc,inHand:o.ih,pfEmp:o.pfe,pfEr:o.pfr,esiEmp:o.esie,esiEr:o.esir,lwf:o.lwf,updated:new Date().toISOString()});
const ctcNoteOld=o=>{const tot=o.ih+o.pfe+o.esie+o.lwf+o.pfr+o.esir,mc=o.ctc/12;return Math.abs(mc-tot)>Math.max(50,mc*0.01)?' Note: CTC/12 is Rs. '+Math.round(mc)+' but the structure adds up to Rs. '+Math.round(tot)+'.':''};
const CFGK={earning:'Earning',employer:'Employer contribution',deduction:'Employee deduction'},CALCK=[['fixed','Fixed amount (typed per employee)'],['pctctc','% of CTC'],['pctcomp','% of another item'],['balance','Balance of CTC']],WHENK=[['pro','Every month, prorated'],['fix','Every month, fixed'],['opt','Only when ticked, fixed']];
const getStructs=()=>{const c=CFG.find(x=>x.kind==='cfg'&&x.co===coOf(me));if(!c)return [];if(c.structs&&c.structs.length)return c.structs;return c.comps&&c.comps.length?[{id:'s1',name:'Standard',comps:c.comps}]:[]};
const getCfg=()=>{const L=getStructs();return L.length?L[0].comps:null};
const sumKind=(cf,a,k)=>cf.filter(c=>c.kind===k).reduce((s,c)=>s+(a[c.id]||0),0);
function calcSal(cf,ctcM,fx){const a={},rd=Math.round;
 cf.forEach(c=>{if(c.calc==='fixed')a[c.id]=Math.max(0,+fx[c.id]||0);else if(c.calc==='pctctc')a[c.id]=rd(ctcM*(c.val||0)/100);else if(c.calc==='pctcomp')a[c.id]=rd((a[c.ref]||0)*(c.val||0)/100);
  if(c.calc!=='balance'&&c.cap>0&&a[c.id]>c.cap)a[c.id]=c.cap});
 const b=cf.find(c=>c.calc==='balance');if(b){let t=0;cf.forEach(c=>{if(c!==b&&c.kind!=='deduction')t+=a[c.id]||0});a[b.id]=Math.max(0,rd(ctcM-t))}
 return a}
const calcHint=(c,cf)=>{const rf=cf.find(x=>x.id===c.ref),cap=c.cap>0?', max '+c.cap:'';return c.calc==='pctctc'?c.val+'% of CTC'+cap:c.calc==='pctcomp'?c.val+'% of '+(rf?rf.name:'?')+cap:c.calc==='balance'?'balance of CTC':'fixed'};
const sumTxt=(cf,a,mc)=>{const E=sumKind(cf,a,'earning'),R=sumKind(cf,a,'employer'),D=sumKind(cf,a,'deduction');return 'Earnings Rs. '+mny(E)+' + employer contributions Rs. '+mny(R)+' = <b>CTC Rs. '+mny(E+R)+'</b> a month (Rs. '+mny((E+R)*12)+' a year)'+(mc&&Math.abs(mc-E-R)>1?' <span class="rj">- this differs from the CTC you entered</span>':'')+'. Deductions Rs. '+mny(D)+'. <b>In hand Rs. '+mny(E-D)+'</b>.'};
const SYN={};
const structList=p=>getStructs().concat(SYN[p]?[SYN[p]]:[]);
const curStruct=p=>{const L=structList(p),el=$(p+'st');return L.find(x=>x.id===(el&&el.value))||L[0]};
const fieldsHtml=(p,st,am)=>'<div class="row">'+st.comps.map(c=>fld(esc(c.name)+' <span class="mut">('+esc(CFGK[c.kind]||'')+', '+esc(calcHint(c,st.comps))+')</span>',p+'sc_'+c.id,'number','min="0" step="any" value="'+(am[c.id]==null?'':am[c.id])+'"')).join('')+'</div>';
const salForm=(p,s)=>{const L=getStructs();if(!L.length)return salFormOld(p,s);
 const legacy=!!(s&&!s.comps),sid=s&&s.comps?(s.structId||L[0].id):L[0].id;SYN[p]=null;
 if(s&&s.comps&&!L.some(x=>x.id===sid))SYN[p]={id:sid,name:(s.structName||'Previous structure')+' (removed)',comps:s.comps.map(c=>({id:c.id,name:c.name,kind:c.kind,calc:'fixed',val:0,ref:'',cap:0,when:c.when||'pro'}))};
 const all=structList(p),st=all.find(x=>x.id===sid)||all[0],am={};(s&&s.comps||[]).forEach(c=>am[c.id]=c.amt);
 const mc=s&&s.comps?(s.ctcMonthly!=null?s.ctcMonthly:Math.round((s.ctc||0)/12)):'';
 return '<h3 style="margin:14px 0 6px;font-size:15px">Salary structure <span class="mut">(optional, all amounts monthly in Rs.)</span></h3>'
  +(legacy?'<p class="mut">This employee has an older salary structure (yearly CTC Rs. '+mny(s.ctc)+'). Leave this section empty to keep it, or fill it in to replace it.</p><input type="hidden" id="'+p+'legacy" value="1">':'')
  +'<div class="row">'+(all.length>1?'<div><label for="'+p+'st">Salary structure</label><select id="'+p+'st">'+all.map(x=>'<option value="'+esc(x.id)+'"'+(x.id===st.id?' selected':'')+'>'+esc(x.name)+'</option>').join('')+'</select></div>':'<input type="hidden" id="'+p+'st" value="'+esc(st.id)+'">')+fld('Monthly CTC',p+'mctc','number','min="0" step="any" value="'+mc+'"')+'<div style="flex:0 0 auto;min-width:0"><button type="button" class="s" data-a="salCalc" data-p="'+p+'">Calculate</button></div></div>'
  +'<p class="mut" style="margin:6px 0">Choose the structure, type the monthly CTC and click Calculate. Items with a rule are filled in for you, and you can still change any amount. Fixed items (like LWF) you type yourself.</p>'
  +'<div id="'+p+'fields">'+fieldsHtml(p,st,am)+'</div><p class="mut" id="'+p+'sum">'+(s&&s.comps?sumTxt(st.comps,am,mc):'')+'</p>'};
function salSum(p){const st=curStruct(p),el=$(p+'sum');if(!st||!el)return;const cf=st.comps,a={};cf.forEach(c=>{const i=$(p+'sc_'+c.id);a[c.id]=i?(parseFloat(i.value)||0):0});el.innerHTML=sumTxt(cf,a,parseFloat(($(p+'mctc')||{}).value)||0)}
function salSwitch(p){const st=curStruct(p),f=$(p+'fields');if(st&&f){f.innerHTML=fieldsHtml(p,st,{});salSum(p)}}
const readSal=p=>{const L=getStructs();if(!L.length)return readSalOld(p);const st=curStruct(p),cf=st.comps;
 const mt=($(p+'mctc').value||'').trim(),vals={};let any=mt!=='';
 for(const c of cf){const el=$(p+'sc_'+c.id),v=el?el.value.trim():'';if(v!=='')any=true;const n=v===''?0:parseFloat(v);if(isNaN(n)||n<0)return 'Salary amounts must be numbers of 0 or more.';vals[c.id]=n}
 if(!any)return $(p+'legacy')?{keep:true}:null;
 const ctcM=parseFloat(mt);if(!(ctcM>0))return 'Enter the monthly CTC.';
 if(!(sumKind(cf,vals,'earning')>0))return 'Enter the salary amounts, or click Calculate to fill them from the CTC.';
 return {ctcM:ctcM,structId:st.id,structName:st.name,comps:cf.map(c=>({id:c.id,name:c.name,kind:c.kind,when:c.kind==='deduction'?(c.when||'pro'):'pro',amt:vals[c.id]}))}};
const salDoc=(id,o)=>{if(!o.comps)return salDocOld(id,o);const cs=k=>o.comps.filter(c=>c.kind===k).reduce((s,c)=>s+(c.amt||0),0);
 return {empId:id,co:me.id,ctc:Math.round(o.ctcM*12),ctcMonthly:o.ctcM,comps:o.comps,structId:o.structId||'',structName:o.structName||'',inHand:cs('earning')-cs('deduction'),updated:new Date().toISOString()}};
const ctcNote=o=>{if(o.keep)return '';if(!o.comps)return ctcNoteOld(o);const t=o.comps.filter(c=>c.kind!=='deduction').reduce((s,c)=>s+(c.amt||0),0);return Math.abs(o.ctcM-t)>Math.max(50,o.ctcM*0.01)?' Note: the monthly CTC is Rs. '+Math.round(o.ctcM)+' but earnings plus employer contributions add up to Rs. '+Math.round(t)+'.':''};
const payLines=p=>p.lines||{earn:[['Gross salary (full month)',p.grossFull],['Less: loss of pay',p.gross-p.grossFull]],ded:[['PF - employee',p.pfEmp],['ESI - employee',p.esiEmp],['LWF',p.lwf]],er:[['PF - employer',p.pfEr],['ESI - employer',p.esiEr]]};
let cfgDraft=null,cfgCo='',cfgSel='';
const cfgS=()=>cfgDraft&&cfgDraft.find(x=>x.id===cfgSel);
const cfgInit=()=>{if(cfgCo!==me.id){cfgDraft=null;cfgCo=me.id}
 if(!cfgDraft){cfgDraft=getStructs().map(s=>({id:s.id,name:s.name,comps:s.comps.map(c=>Object.assign({},c))}));cfgSel=cfgDraft.length?cfgDraft[0].id:''}
 if(!cfgS())cfgSel=cfgDraft.length?cfgDraft[0].id:''};
const cfgSync=()=>{const S=cfgS();if(!S)return;const nm=$('cf_sname');if(nm)S.name=nm.value.trim();
 S.comps.forEach((c,i)=>{const g=k=>$('cf_'+k+i);if(!g('n'))return;c.name=g('n').value.trim();c.kind=g('k').value;c.calc=g('c').value;c.val=parseFloat(g('v').value)||0;c.ref=g('r').value;c.cap=parseFloat(g('m').value)||0;c.when=g('w').value})};
function cfgCard(){cfgInit();
 const S=cfgS(),d=S?S.comps:[],op=(arr,cur)=>arr.map(x=>'<option value="'+x[0]+'"'+(cur===x[0]?' selected':'')+'>'+x[1]+'</option>').join('');
 const rows=d.map((c,i)=>'<tr><td><input id="cf_n'+i+'" value="'+esc(c.name)+'" maxlength="40" style="min-width:140px"></td><td><select id="cf_k'+i+'" style="min-width:190px">'+op(Object.entries(CFGK),c.kind)+'</select></td><td><select id="cf_c'+i+'" style="min-width:210px">'+op(CALCK,c.calc)+'</select></td><td><input id="cf_v'+i+'" type="number" min="0" step="any" value="'+(c.val||'')+'" style="width:80px"></td><td><select id="cf_r'+i+'" style="min-width:130px"><option value="">-</option>'+d.slice(0,i).filter(y=>y.calc!=='balance').map(y=>'<option value="'+esc(y.id)+'"'+(c.ref===y.id?' selected':'')+'>'+esc(y.name)+'</option>').join('')+'</select></td><td><input id="cf_m'+i+'" type="number" min="0" step="any" value="'+(c.cap||'')+'" style="width:90px"></td><td><select id="cf_w'+i+'" style="min-width:190px">'+op(WHENK,c.when||'pro')+'</select></td><td style="white-space:nowrap"><button type="button" class="s" data-a="cfgUp" data-i="'+i+'">&uarr;</button> <button type="button" class="s" data-a="cfgDown" data-i="'+i+'">&darr;</button> <button type="button" class="r" data-a="cfgDel" data-i="'+i+'">Remove</button></td></tr>');
 const used=S?SAL.filter(x=>x.comps&&(x.structId||'s1')===S.id).length:0;
 return '<div class="card"><h2>Salary structure setup</h2><p class="mut">A salary structure is a list of salary items with their rules. Create one structure for each kind of employee, for example Staff, Manager or Contract, and choose the right one when you set an employee\'s salary. In each structure, <b>Earning</b> items are paid to the employee, <b>Employer contribution</b> items (like employer PF) are part of CTC but not paid out, and <b>Employee deduction</b> items (like employee PF, LWF) are taken from the pay. An item can be a fixed amount you type for each employee, a % of CTC, a % of an earlier item (with an optional maximum), or the balance of CTC. Salaries already saved keep their items when you change a structure.</p>'
  +'<div class="tabs" style="margin:0 0 12px">'+cfgDraft.map(x=>'<button type="button" class="'+(x.id===cfgSel?'':'s')+'" data-a="cfgPick" data-i="'+esc(x.id)+'">'+esc(x.name||'Unnamed')+'</button>').join('')+'<button type="button" class="s" data-a="cfgNew">+ New structure</button></div>'
  +(S?'<div class="row" style="margin-bottom:10px">'+fld('Structure name','cf_sname','text','maxlength="40" value="'+esc(S.name)+'"')+'</div>'+(used?'<p class="mut" style="margin:0 0 8px">'+used+' employee'+(used===1?' uses':'s use')+' this structure.</p>':'')+tbl(['Item name','Type','How calculated','Value (%)','% of which item','Max amount','When (deductions)',''],rows)+'<p class="row" style="margin-top:12px"><button type="button" class="s" data-a="cfgAdd">Add item</button><button type="button" class="s" data-a="cfgExample">Load example (Basic, HRA, SA, PF, LWF)</button><button type="button" class="s" data-a="cfgDup">Duplicate this structure</button><button type="button" class="r" data-a="cfgDelS">Delete this structure</button></p>':'<p class="mut">No salary structure yet. Click <b>+ New structure</b> to create the first one.</p>')
  +'<p class="row" style="margin-top:8px"><button type="button" data-a="cfgSave">Save salary structures</button></p><div class="err" id="er10"></div></div>'}
const inWords=n=>{n=Math.round(n);if(n<=0)return 'Zero';const a=['','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve','Thirteen','Fourteen','Fifteen','Sixteen','Seventeen','Eighteen','Nineteen'],b=['','','Twenty','Thirty','Forty','Fifty','Sixty','Seventy','Eighty','Ninety'];
 const two=x=>x<20?a[x]:b[Math.floor(x/10)]+(x%10?' '+a[x%10]:''),three=x=>(x>=100?a[Math.floor(x/100)]+' Hundred'+(x%100?' ':''):'')+(x%100?two(x%100):'');
 let s='';const cr=Math.floor(n/1e7);n%=1e7;const lk=Math.floor(n/1e5);n%=1e5;const th=Math.floor(n/1e3);n%=1e3;
 if(cr)s+=three(cr)+' Crore ';if(lk)s+=two(lk)+' Lakh ';if(th)s+=two(th)+' Thousand ';if(n)s+=three(n);return s.trim()};
function payCalc(e,ym,applyLwf){const S=SAL.find(x=>x.empId===e.id);if(!S)return null;
 const y=+ym.slice(0,4),m=+ym.slice(5),D=new Date(y,m,0).getDate(),last=ym+'-'+pad(D),r=Math.round;
 let paid=0,lop=0,pres=0,lv=0,wo=0,ho=0,ab=0,mp=0,wf=0,counted=0;
 for(let i=1;i<=D;i++){const s=status(e,ym+'-'+pad(i),last);if(!s)continue;counted++;
  if(s==='Weekly Off'){wo++;paid++}
  else if(s.startsWith('Holiday')){ho++;paid++}
  else if(s.startsWith('Present')){pres++;paid++}
  else if(s==='On Leave - Leave Without Pay'){ab++;lop++}
  else if(s==='On Leave - Half Day'){lv+=.5;paid+=.5;lop+=.5}
  else if(s.startsWith('On Leave')){lv++;paid++}
  else if(s.startsWith('Half Day (Short')){pres+=.5;paid+=.5;lop+=.5}
  else if(s.startsWith('Missed')){mp++;paid++}
  else if(s.startsWith('WFH')){wf++;paid++}
  else{ab++;lop++}}
 if(!counted)return null;
 const f=paid/D;let gf,gross,pfEmp=0,esiEmp=0,lwf=0,pfEr=0,esiEr=0,totalDed,erT,lines=null;
 if(S.comps){const earn=[],ded=[],er=[];gf=0;
  S.comps.forEach(c=>{const full=c.amt||0;if(c.kind==='earning'){earn.push([c.name,r(full*f)]);gf+=full}else if(c.kind==='employer')er.push([c.name,r(full*f)]);else{const w=c.when||'pro';if(w==='opt'){if(applyLwf)ded.push([c.name,r(full)])}else ded.push([c.name,w==='fix'?r(full):r(full*f)])}});
  const sm=a=>a.reduce((t,x)=>t+x[1],0);gross=sm(earn);totalDed=sm(ded);erT=sm(er);lines={earn:earn,ded:ded,er:er}}
 else{gf=S.inHand+S.pfEmp+S.esiEmp+S.lwf;gross=r(gf*f);pfEmp=r(S.pfEmp*f);esiEmp=r(S.esiEmp*f);lwf=applyLwf?r(S.lwf):0;pfEr=r(S.pfEr*f);esiEr=r(S.esiEr*f);totalDed=pfEmp+esiEmp+lwf;erT=pfEr+esiEr}
 return {empId:e.id,co:coOf(e),month:ym,empName:e.name,dept:e.dept||'',branch:e.branch||'',joined:e.joined||e.created||'',company:(adm(e)||{}).company||'',calDays:D,paidDays:paid,lopDays:lop,present:pres,leaveDays:lv,weeklyOffs:wo,holidays:ho,absent:ab,missedPunch:mp,wfhNoPunch:wf,ctcMonthly:S.ctcMonthly!=null?r(S.ctcMonthly):r(S.ctc/12),grossFull:r(gf),erTotal:erT,lines:lines,gross:gross,pfEmp:pfEmp,esiEmp:esiEmp,lwf:lwf,totalDed:totalDed,net:gross-totalDed,pfEr:pfEr,esiEr:esiEr,lwfApplied:!!applyLwf,generated:new Date().toISOString()}}
async function autoPayroll(){try{const x=emp(me.id);if(!x||x.role!=='admin')return;const ym=prevMonths(1)[0];
 const list=E.filter(e=>(e.role==='employee'||e.role==='manager')&&coOf(e)===x.id&&e.active!==false&&SAL.some(s=>s.empId===e.id)&&!PAY.some(p=>p.id===e.id+'_'+ym));
 if(!list.length)return;let n=0;for(const e of list){const r=payCalc(e,ym,true);if(r){await db.collection('payroll').doc(e.id+'_'+ym).set(r);n++}}
 if(n){note='Payroll for '+monthName(ym)+' was prepared automatically for '+n+' employees.';payMonth=ym}}catch(e){note='Automatic payroll could not finish: '+(e.message||e)}}
function slipPdf(p){const J=window.jspdf.jsPDF,d=new J({unit:'pt',format:'a4'}),W=595,M=40,R=W-M,H=W/2;
 d.setFillColor(99,102,241);d.rect(0,0,W,90,'F');
 try{d.addImage(LOGO_I,'PNG',M,20,50,50)}catch(e){}
 d.setTextColor(255,255,255);d.setFont('helvetica','bold');d.setFontSize(16);d.text(String(p.company||'Company'),M+62,43);
 d.setFont('helvetica','normal');d.setFontSize(11);d.text('Payslip for '+monthName(p.month),M+62,63);
 let y=118;d.setFontSize(10);
 [['Employee name',p.empName],['Employee ID',p.empId],['Department',p.dept||'-'],['Branch',p.branch||'-'],['Date of joining',fd(p.joined)||'-'],['Days in month',p.calDays],['Paid days',p.paidDays],['Loss of pay days',p.lopDays]].forEach((r,i)=>{const x=i%2?H+10:M,yy=y+Math.floor(i/2)*20;
  d.setFont('helvetica','normal');d.setTextColor(110,110,140);d.text(r[0]+':',x,yy);d.setFont('helvetica','bold');d.setTextColor(30,30,50);d.text(String(r[1]),x+92,yy)});
 y+=92;d.setFillColor(238,236,255);d.rect(M,y,H-M-6,22,'F');d.rect(H+6,y,R-H-6,22,'F');
 d.setFont('helvetica','bold');d.setFontSize(10);d.setTextColor(60,50,160);
 d.text('EARNINGS',M+8,y+15);d.text('AMOUNT (Rs.)',H-14,y+15,{align:'right'});d.text('DEDUCTIONS',H+14,y+15);d.text('AMOUNT (Rs.)',R-8,y+15,{align:'right'});
 y+=22;
 const L=payLines(p),Lf=L.earn.map(x=>[x[0],mny(x[1]),0]).concat([['Gross earnings',mny(p.gross),1]]),Rt=L.ded.map(x=>[x[0],mny(x[1]),0]).concat([['Total deductions',mny(p.totalDed),1]]),NR=Math.max(Lf.length,Rt.length);
 d.setDrawColor(215,215,235);
 for(let i=0;i<NR;i++){const ry=y+i*22+15;
  if(Lf[i]){d.setFont('helvetica',Lf[i][2]?'bold':'normal');d.setTextColor(30,30,50);d.text(String(Lf[i][0]),M+8,ry);d.text(Lf[i][1],H-14,ry,{align:'right'})}
  if(Rt[i]){d.setFont('helvetica',Rt[i][2]?'bold':'normal');d.setTextColor(30,30,50);d.text(String(Rt[i][0]),H+14,ry);d.text(Rt[i][1],R-8,ry,{align:'right'})}
  d.line(M,y+(i+1)*22,H-6,y+(i+1)*22);d.line(H+6,y+(i+1)*22,R,y+(i+1)*22)}
 y+=NR*22+22;d.setFillColor(99,102,241);d.roundedRect(M,y,R-M,42,6,6,'F');d.setTextColor(255,255,255);d.setFont('helvetica','bold');d.setFontSize(12);d.text('NET PAY',M+14,y+26);d.setFontSize(15);d.text('Rs. '+mny(p.net),R-14,y+27,{align:'right'});
 y+=62;d.setTextColor(60,60,90);d.setFont('helvetica','normal');d.setFontSize(10);d.text('In words: Rupees '+inWords(p.net)+' only',M,y);
 y+=34;d.setFont('helvetica','bold');d.setTextColor(60,50,160);d.text('EMPLOYER CONTRIBUTIONS (not part of net pay)',M,y);
 y+=18;d.setFont('helvetica','normal');d.setTextColor(30,30,50);
 L.er.concat([['Monthly CTC (as per salary structure)',p.ctcMonthly]]).forEach(r=>{d.text(String(r[0]),M+8,y);d.text('Rs. '+mny(r[1]),R-8,y,{align:'right'});y+=18});
 d.setFontSize(8.5);d.setTextColor(130,130,150);d.text('This is a computer-generated payslip and does not require a signature.',H,810,{align:'center'});
 return d}
function vPay(){const ms=prevMonths(6),ym=ms.includes(payMonth)?payMonth:ms[0];
 const emps=CE().filter(x=>(x.role==='employee'||x.role==='manager')&&x.active!==false),noSal=emps.filter(x=>!SAL.some(s=>s.empId===x.id));
 const recs=PAY.filter(p=>p.month===ym&&p.co===me.id).sort((a,b)=>String(a.empName).localeCompare(String(b.empName))),T=k=>recs.reduce((s,p)=>s+(p[k]||0),0);
 return cfgCard()+'<div class="card"><h2>Payroll</h2><p class="mut">Payroll for the previous month is prepared automatically when you log in. Pay is prorated on calendar days. Paid days = present, approved paid leave, approved work from home, weekly offs and holidays. Loss of pay = absent, unpaid leave, low-hours days and half of a short-hours half day. Only the last 6 months of payroll and payslips are kept.</p><div class="tabs">'+ms.map(v=>'<button class="'+(v===ym?'':'s')+'" data-a="pm" data-m="'+v+'">'+monthName(v)+'</button>').join('')+'</div><div class="row" style="margin-top:12px"><div style="flex:0 0 auto;min-width:0">'+chk('Deduct optional items this month (like LWF)','pr_lwf',true)+'</div><div style="flex:0 0 auto;min-width:0"><button data-a="genPay" data-m="'+ym+'">Generate / regenerate '+monthName(ym)+'</button></div><div style="flex:0 0 auto;min-width:0"><button class="s" data-a="payCsv" data-m="'+ym+'">Download CSV</button></div></div><div class="err" id="er"></div>'
  +(noSal.length?'<p class="mut">No salary structure yet, so not included: '+noSal.map(x=>esc(x.name)+' ('+esc(x.id)+')').join(', ')+'. Add it from Employees, then Edit.</p>':'')+'</div>'
  +'<div class="card"><h2>'+monthName(ym)+' payroll ('+recs.length+')</h2>'+tbl(['Employee','Paid days','Loss of pay','Gross earned','Deductions','Net pay','Employer contributions','Payslip'],recs.map(p=>'<tr><td>'+esc(p.empName)+' ('+esc(p.empId)+')</td><td>'+p.paidDays+'</td><td>'+p.lopDays+'</td><td>'+mny(p.gross)+'</td><td>'+mny(p.totalDed)+'</td><td><b>'+mny(p.net)+'</b></td><td>'+mny(p.erTotal!=null?p.erTotal:(p.pfEr||0)+(p.esiEr||0))+'</td><td><button class="s" data-a="slip" data-i="'+esc(p.id)+'">PDF</button></td></tr>').concat(recs.length?['<tr><td><b>Total</b></td><td></td><td></td><td><b>'+mny(T('gross'))+'</b></td><td><b>'+mny(T('totalDed'))+'</b></td><td><b>'+mny(T('net'))+'</b></td><td><b>'+mny(recs.reduce((t,p)=>t+(p.erTotal!=null?p.erTotal:(p.pfEr||0)+(p.esiEr||0)),0))+'</b></td><td></td></tr>']:[]))+'</div>'}
function vSlip(){const mine=PAY.filter(p=>p.empId===me.id).sort((a,b)=>b.month.localeCompare(a.month));
 return '<div class="card"><h2>My payslips</h2><p class="mut">Your payslips for the last 6 months are kept here. A payslip appears after your company prepares payroll for that month.</p>'+tbl(['Month','Paid days','Loss of pay','Gross earned','Deductions','Net pay',''],mine.map(p=>'<tr><td>'+esc(monthName(p.month))+'</td><td>'+p.paidDays+'</td><td>'+p.lopDays+'</td><td>'+mny(p.gross)+'</td><td>'+mny(p.totalDed)+'</td><td><b>'+mny(p.net)+'</b></td><td><button data-a="slip" data-i="'+esc(p.id)+'">Download PDF</button></td></tr>'))+'</div>'}
"""

PROF_JS = r"""const BLOOD=['A+','A-','B+','B-','AB+','AB-','O+','O-'],REFT=['Neighbour','Relative','Friend'],DOCS=[['pan','PAN card (front)'],['aaf','Aadhaar card (front)'],['aab','Aadhaar card (back)'],['photo','Passport size photo']];
const VD=[[0,1,2,3,4,5,6,7,8,9],[1,2,3,4,0,6,7,8,9,5],[2,3,4,0,1,7,8,9,5,6],[3,4,0,1,2,8,9,5,6,7],[4,0,1,2,3,9,5,6,7,8],[5,9,8,7,6,0,4,3,2,1],[6,5,9,8,7,1,0,4,3,2],[7,6,5,9,8,2,1,0,4,3],[8,7,6,5,9,3,2,1,0,4],[9,8,7,6,5,4,3,2,1,0]],VP=[[0,1,2,3,4,5,6,7,8,9],[1,5,7,6,2,8,3,0,9,4],[5,8,0,3,7,9,6,1,4,2],[8,9,1,6,0,4,3,5,2,7],[9,4,5,3,1,2,6,8,7,0],[4,2,8,6,5,7,3,9,0,1],[2,7,9,3,8,0,6,4,1,5],[7,0,4,6,9,1,3,2,5,8]];
const verhoeff=s=>{let c=0;const a=s.split('').reverse().map(Number);for(let i=0;i<a.length;i++)c=VD[c][VP[i%8][a[i]]];return c===0};
const formBusy=()=>[].some.call(document.querySelectorAll('#root input,#root textarea,#root select'),el=>el.type==='file'?!!(el.files&&el.files.length):el.type==='checkbox'?el.checked!==el.defaultChecked:el.tagName==='SELECT'?el.selectedIndex!==Math.max(0,[].findIndex.call(el.options,o=>o.defaultSelected)):el.value!==el.defaultValue);
const optsOf=(arr,cur,blank)=>(blank?'<option value="">'+blank+'</option>':'')+arr.map(v=>'<option'+(cur===v?' selected':'')+'>'+v+'</option>').join('');
const selF=(l,id,h)=>'<div><label for="'+id+'">'+l+'</label><select id="'+id+'">'+h+'</select></div>';
const pv=(o,k)=>esc(o&&o[k]!=null?o[k]:'');
const docRow=(p,d,f)=>{const u=f&&f.docs&&f.docs[d[0]];return '<div><label for="'+p+'f_'+d[0]+'">'+d[1]+'</label>'+(u?'<div class="mut" style="margin-bottom:4px">Uploaded: '+esc(u.name||'file')+' <button type="button" class="s" data-a="viewDoc" data-i="'+esc(u.path)+'">View</button></div>':'')+'<input id="'+p+'f_'+d[0]+'" type="file" accept="'+(d[0]==='photo'?'image/*':'image/*,application/pdf')+'"></div>'};
const profForm=(p,f,open)=>{const r=(f&&f.refs)||[],e=(f&&f.emerg)||[],b=(f&&f.bank)||{},H=t=>'<h3 style="margin:14px 0 6px;font-size:15px">'+t+'</h3>';
 return '<details'+(open?' open':'')+'><summary>Personal details, bank details and documents (optional)</summary><p class="mut">Visible only to this employee and the company Admin. Photos are reduced in size automatically; PDF files must be under 2 MB.</p>'
 +H('Personal details')+'<div class="row">'+fld('Contact number',p+'phone','tel','value="'+pv(f,'phone')+'"')+fld('Date of birth',p+'dob','date','value="'+pv(f,'dob')+'"')+fld('Aadhaar number',p+'aadhaar','text','inputmode="numeric" maxlength="14" value="'+pv(f,'aadhaar')+'"')+fld('PAN number',p+'pan','text','maxlength="10" value="'+pv(f,'pan')+'"')+selF('Blood group',p+'blood',optsOf(BLOOD,f&&f.blood,'- Select -'))+'</div>'
 +H('References (2): neighbour, relative or friend')+'<div class="row">'+[0,1].map(i=>selF('Reference '+(i+1)+' type',p+'r'+(i+1)+'t',optsOf(REFT,r[i]&&r[i].type,'- Select -'))+fld('Reference '+(i+1)+' name',p+'r'+(i+1)+'n','text','value="'+pv(r[i],'name')+'"')+fld('Reference '+(i+1)+' contact no',p+'r'+(i+1)+'p','tel','value="'+pv(r[i],'phone')+'"')).join('')+'</div>'
 +H('Emergency contacts (2)')+'<div class="row">'+[0,1].map(i=>fld('Emergency '+(i+1)+' name',p+'e'+(i+1)+'n','text','value="'+pv(e[i],'name')+'"')+fld('Emergency '+(i+1)+' relation',p+'e'+(i+1)+'r','text','value="'+pv(e[i],'relation')+'"')+fld('Emergency '+(i+1)+' number',p+'e'+(i+1)+'p','tel','value="'+pv(e[i],'phone')+'"')).join('')+'</div>'
 +H('Bank and statutory details')+'<div class="row">'+fld('Bank name',p+'bn','text','value="'+pv(b,'name')+'"')+fld('Account number',p+'ba','text','inputmode="numeric" value="'+pv(b,'acc')+'"')+fld('IFSC code',p+'bi','text','maxlength="11" value="'+pv(b,'ifsc')+'"')+fld('Branch name',p+'bb','text','value="'+pv(b,'branch')+'"')+fld('PF number (if applicable)',p+'pf','text','value="'+pv(f,'pfNo')+'"')+fld('ESIC number (if applicable)',p+'esi','text','value="'+pv(f,'esicNo')+'"')+'</div>'
 +H('Documents')+'<div class="row">'+DOCS.map(d=>docRow(p,d,f)).join('')+'</div></details>'};
function readProf(p){const g=k=>{const el=$(p+k);return el?String(el.value||'').trim():''},ph=s=>s.replace(/[\s-]/g,'').replace(/^(\+91|91|0)(?=\d{10}$)/,''),ok10=s=>/^[6-9]\d{9}$/.test(s);
 const f={phone:ph(g('phone')),dob:g('dob'),aadhaar:g('aadhaar').replace(/\s/g,''),pan:g('pan').toUpperCase().replace(/\s/g,''),blood:g('blood'),
  refs:[1,2].map(i=>({type:g('r'+i+'t'),name:g('r'+i+'n'),phone:ph(g('r'+i+'p'))})),emerg:[1,2].map(i=>({name:g('e'+i+'n'),relation:g('e'+i+'r'),phone:ph(g('e'+i+'p'))})),
  bank:{name:g('bn'),acc:g('ba').replace(/\s/g,''),ifsc:g('bi').toUpperCase().replace(/\s/g,''),branch:g('bb')},pfNo:g('pf'),esicNo:g('esi')};
 const files={};DOCS.forEach(d=>{const el=$(p+'f_'+d[0]);if(el&&el.files&&el.files[0])files[d[0]]=el.files[0]});
 const flat=[f.phone,f.dob,f.aadhaar,f.pan,f.blood,f.pfNo,f.esicNo,f.bank.name,f.bank.acc,f.bank.ifsc,f.bank.branch];f.refs.forEach(x=>flat.push(x.type,x.name,x.phone));f.emerg.forEach(x=>flat.push(x.name,x.relation,x.phone));
 if(!flat.some(v=>v!=='')&&!Object.keys(files).length)return null;
 if(f.phone&&!ok10(f.phone))return 'Contact number must be a 10-digit mobile number.';
 if(f.dob){const t=new Date(f.dob+'T00:00:00');if(isNaN(t)||t>new Date()||t.getFullYear()<1940)return 'Enter a valid date of birth.'}
 if(f.aadhaar&&!(/^[2-9]\d{11}$/.test(f.aadhaar)&&verhoeff(f.aadhaar)))return 'Aadhaar number is not valid. It must be 12 digits; please check for a typing mistake.';
 if(f.pan&&!/^[A-Z]{5}[0-9]{4}[A-Z]$/.test(f.pan))return 'PAN number must look like ABCDE1234F.';
 for(let i=0;i<2;i++){const x=f.refs[i];if((x.type||x.name||x.phone)&&!(x.type&&x.name&&ok10(x.phone)))return 'Reference '+(i+1)+': choose the type, enter the name and a valid 10-digit contact number.'}
 for(let i=0;i<2;i++){const x=f.emerg[i];if((x.name||x.relation||x.phone)&&!(x.name&&x.relation&&ok10(x.phone)))return 'Emergency contact '+(i+1)+': enter the name, relation and a valid 10-digit number.'}
 const b=f.bank;if((b.name||b.acc||b.ifsc||b.branch)&&!(b.name&&/^\d{9,18}$/.test(b.acc)&&/^[A-Z]{4}0[A-Z0-9]{6}$/.test(b.ifsc)&&b.branch))return 'Bank details: enter the bank name, a 9 to 18 digit account number, a valid IFSC code (like SBIN0001234) and the branch name.';
 if(f.pfNo&&!/^[A-Za-z0-9\/ -]{5,30}$/.test(f.pfNo))return 'PF number looks incorrect.';
 if(f.esicNo&&!/^(\d{10}|\d{17})$/.test(f.esicNo))return 'ESIC number must be 10 or 17 digits.';
 return {f:f,files:files}}
async function prepFile(file,kind){
 if(!/^image\//.test(file.type)){if(file.type!=='application/pdf')throw new Error('Only photos or PDF files are allowed.');if(file.size>2*1024*1024)throw new Error('The PDF is larger than 2 MB. Please use a smaller file or a photo.');return {blob:file,ext:'pdf',type:'application/pdf'}}
 let bmp;try{bmp=await createImageBitmap(file)}catch(e){throw new Error('Could not read this image. Please use a JPG or PNG photo.')}
 const mx=kind==='photo'?800:1600,sc=Math.min(1,mx/Math.max(bmp.width,bmp.height)),c=document.createElement('canvas');c.width=Math.max(1,Math.round(bmp.width*sc));c.height=Math.max(1,Math.round(bmp.height*sc));
 const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.drawImage(bmp,0,0,c.width,c.height);
 const tb=q=>new Promise(r=>c.toBlob(r,'image/jpeg',q));let q=.82,b=await tb(q);while(b&&b.size>1.5*1024*1024&&q>.4){q-=.12;b=await tb(q)}
 if(!b)throw new Error('Could not process this image.');return {blob:b,ext:'jpg',type:'image/jpeg'}}
async function storeProf(id,P){const old=PROF.find(x=>x.empId===id),docs=Object.assign({},old&&old.docs||{});
 for(const k of Object.keys(P.files)){const file=P.files[k],q=await prepFile(file,k),path=coOf(me)+'/'+id+'/'+k+'.'+q.ext;
  const u=await sb.storage.from('hrms-docs').upload(path,q.blob,{upsert:true,contentType:q.type});if(u.error)throw new Error('Upload failed ('+k+'): '+u.error.message);
  const o=docs[k];if(o&&o.path&&o.path!==path){try{await sb.storage.from('hrms-docs').remove([o.path])}catch(e){}}
  docs[k]={path:path,name:file.name,size:q.blob.size,at:new Date().toISOString()}}
 const rec=Object.assign({},P.f,{empId:id,co:coOf(me),docs:docs,updated:new Date().toISOString(),updatedBy:me.id}),self=me.role!=='admin'&&me.role!=='superadmin',ob=(old&&old.bank)||{};
 if(self){const nb=P.f.bank||{},K=['name','acc','ifsc','branch'],has=K.some(k=>nb[k]),chg=K.some(k=>(nb[k]||'')!==(ob[k]||'')),pb=old&&old.pendingBank;
  rec.bank=ob;if(old&&old.bankNote)rec.bankNote=old.bankNote;
  if(has&&chg){const same=pb&&K.every(k=>(pb[k]||'')===(nb[k]||''));rec.pendingBank=same?pb:Object.assign({},nb,{at:new Date().toISOString(),by:me.id});if(!same)delete rec.bankNote}}
 else{if(old&&old.pendingBank)rec.pendingBank=old.pendingBank;if(old&&old.bankNote)rec.bankNote=old.bankNote}
 await db.collection('profile').doc(id).set(rec);
 try{const md=/^\d{4}-\d{2}-\d{2}$/.test(P.f.dob||'')?P.f.dob.slice(5):'';if(md)await db.collection('birthdays').doc(id).set({empId:id,co:coOf(me),md:md,at:new Date().toISOString()});else if(rows.birthdays[id])await db.collection('birthdays').doc(id).delete()}catch(e){}}
let editProfId='';
const profCard=()=>{const x=editProfId&&emp(editProfId);if(!x||x.role==='admin'||x.role==='superadmin'||coOf(x)!==coOf(me))return '';
 return '<div class="card"><h2>Profile and documents: '+esc(x.name)+' ('+esc(x.id)+')</h2>'+profInfo(PROF.find(y=>y.empId===x.id))+bankBanner(PROF.find(y=>y.empId===x.id))+profForm('epf_',PROF.find(y=>y.empId===x.id),true)+'<p class="row" style="margin-top:12px"><button data-a="saveProf">Save profile</button><button class="s" data-a="closeProf">Cancel</button></p><div class="err" id="er6"></div></div>'};
const PROFIDS=p=>['phone','dob','aadhaar','pan','blood','r1t','r1n','r1p','r2t','r2n','r2p','e1n','e1r','e1p','e2n','e2r','e2p','bn','ba','bi','bb','pf','esi'].concat(DOCS.map(d=>'f_'+d[0])).map(k=>p+k);
function profScore(f){f=f||{};const d=f.docs||{},b=f.bank||{},r=f.refs||[],e=f.emerg||[];
 const it=[['Contact number',!!f.phone],['Date of birth',!!f.dob],['Aadhaar number',!!f.aadhaar],['PAN number',!!f.pan],['Blood group',!!f.blood],['2 references',!!(r[0]&&r[0].phone&&r[1]&&r[1].phone)],['2 emergency contacts',!!(e[0]&&e[0].phone&&e[1]&&e[1].phone)],['Bank details',!!(b.name&&b.acc&&b.ifsc&&b.branch)],['PAN card',!!d.pan],['Aadhaar front',!!d.aaf],['Aadhaar back',!!d.aab],['Passport photo',!!d.photo]];
 return {done:it.filter(x=>x[1]).length,total:it.length,missing:it.filter(x=>!x[1]).map(x=>x[0])}}
const profInfo=f=>{const sc=profScore(f);return '<div class="grid" style="margin-bottom:10px"><div class="k"><span class="mut">Profile completed</span><b class="'+(sc.done===sc.total?'ap':'p')+'">'+sc.done+' / '+sc.total+'</b></div></div>'+(sc.missing.length?'<p class="mut">Still to add: '+sc.missing.map(esc).join(', ')+'.</p>':'<p class="mut">Everything has been submitted.</p>')+(f&&f.updated?'<p class="mut">Last updated '+esc(new Date(f.updated).toLocaleString('en-IN'))+(f.updatedBy?' by '+esc(nm(f.updatedBy)):'')+'.</p>':'')};
function vMyProf(){const f=PROF.find(y=>y.empId===me.id),f2=f&&f.pendingBank?Object.assign({},f,{bank:f.pendingBank}):f;
 return '<div class="card"><h2>My profile</h2>'+profInfo(f)+bankBanner(f)+'<p class="mut">Only you and your company Admin can see these details and documents. Changes are saved straight away, except bank details: a change to your bank details is sent to your Admin for approval. PF and ESIC numbers are only needed if they apply to you.</p>'+profForm('mpf_',f2,true)+'<p style="margin-top:12px"><button data-a="saveMyProf">Save my profile</button></p><div class="err" id="er7"></div></div>'}
const bankTxt=b=>b&&(b.name||b.acc)?esc(b.name||'')+'<br>A/c '+esc(b.acc||'')+'<br>IFSC '+esc(b.ifsc||'')+'<br>'+esc(b.branch||''):'<span class="mut">Not set</span>';
const bankPending=()=>PROF.filter(x=>x.pendingBank&&x.co===me.id);
const bankBanner=f=>{if(!f)return '';
 if(f.pendingBank)return me.role==='admin'?'<p class="p"><b>A bank details change is waiting for your approval.</b> Open the Approvals tab to approve or reject it.</p>':'<p class="p"><b>Your bank details change is waiting for Admin approval.</b> Until it is approved, your current approved details stay in use. <button type="button" class="s" data-a="cancelBank">Cancel request</button></p>';
 const n=f.bankNote;if(!n||me.role==='admin')return '';
 return n.status==='Rejected'?'<p class="rj"><b>Your last bank details change was rejected.</b> Reason: '+esc(n.remark||'-')+'</p>':'<p class="ap"><b>Your bank details change was approved.</b></p>'};
function bankReqCard(){if(me.role!=='admin')return '';const L=bankPending();
 return '<div class="card"><h2>Bank detail change requests ('+L.length+')</h2><p class="mut">Employees cannot change their bank details directly. Please confirm each request with the employee, then approve or reject it. Only approved details are used.</p>'+tbl(['Employee','Current (approved)','Requested','Requested on','Remark','Action'],L.map(x=>{const n=x.pendingBank;return '<tr><td>'+esc(nm(x.empId))+' ('+esc(x.empId)+')</td><td>'+bankTxt(x.bank)+'</td><td>'+bankTxt(n)+'</td><td>'+esc(n.at?new Date(n.at).toLocaleDateString('en-IN'):'')+'</td><td><input id="bk_'+esc(x.empId)+'" style="min-width:140px"></td><td><button class="g" data-a="bankDec" data-i="'+esc(x.empId)+'" data-s="Approved">Approve</button> <button class="r" data-a="bankDec" data-i="'+esc(x.empId)+'" data-s="Rejected">Reject</button></td></tr>'}))+'</div>'}
const vApprAll=()=>{const h=vAppr(),i=h.indexOf('<div class="card"><h2>Recent decisions');return bankReqCard()+(i<0?h+regPendCard():h.slice(0,i)+regPendCard()+h.slice(i))+regDoneCard()};
"""

OFFLINE_JS = r"""let offlineMode=false,offlinePin='',syncing=false,reconnecting=false;
const isNet=e=>/failed to fetch|networkerror|network request failed|load failed|timed out|err_internet|fetch failed|offline/i.test(String((e&&e.message)||e||''));
const withTimeout=(p,ms)=>Promise.race([p,new Promise((_,j)=>setTimeout(()=>j(new Error('Request timed out')),ms))]);
const b64=u=>btoa(String.fromCharCode.apply(null,new Uint8Array(u))),unb64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
const qKey=id=>'hrms_q_'+id,offKey=id=>'hrms_off_'+id;
const qLoad=id=>{try{return JSON.parse(localStorage.getItem(qKey(id||(me&&me.id)))||'[]')}catch(e){return []}};
const qSave=(q,id)=>{try{localStorage.setItem(qKey(id||me.id),JSON.stringify(q))}catch(e){}};
const offLoad=id=>{try{return JSON.parse(localStorage.getItem(offKey(id))||'null')}catch(e){return null}};
async function pinHash(pin,salt){const k=await crypto.subtle.importKey('raw',new TextEncoder().encode('hrms|'+pin),'PBKDF2',false,['deriveBits']);return b64(await crypto.subtle.deriveBits({name:'PBKDF2',salt:salt,iterations:150000,hash:'SHA-256'},k,256))}
const offAllowed=o=>!!(o&&o.adm&&o.adm.rules&&o.adm.rules.punchMode==='both');
async function offSave(pin){try{const x=emp(me.id);if(!x||x.role==='superadmin')return;if(RU(x).punchMode!=='both'){localStorage.removeItem(offKey(x.id));return}const old=offLoad(x.id)||{},o={id:x.id,me:x,adm:emp(coOf(x))||x,saved:new Date().toISOString(),salt:old.salt,hash:old.hash};
 if(pin){const salt=crypto.getRandomValues(new Uint8Array(16));o.salt=b64(salt);o.hash=await pinHash(pin,salt)}
 const t=ymd(new Date()),r=rows.attendance[x.id+'_'+t];if(r)o.today={date:t,rec:r};
 localStorage.setItem(offKey(x.id),JSON.stringify(o))}catch(e){}}
function applyQueueOverlay(){if(!me)return;let ch=false;qLoad().forEach(it=>{if(it.t==='in'){if(!rows.attendance[it.id]){rows.attendance[it.id]=Object.assign({},it.data);ch=true}}else{const r=rows.attendance[it.id];if(r&&!r.out){rows.attendance[it.id]=Object.assign({},r,it.patch);ch=true}}});if(ch)push('attendance')}
function enterOffline(id,pin){const o=offLoad(id);if(!o||!o.me||!offAllowed(o))return false;
 rows={employees:{},attendance:{},leaves:{},holidays:{},salary:{},payroll:{},profile:{},letters:{},paycfg:{},birthdays:{},regs:{},chats:{}};E=[];A=[];Lv=[];H=[];SAL=[];PAY=[];PROF=[];LET=[];CFG=[];BDY=[];REG=[];ARAW=[];CHAT=[];
 const t=ymd(new Date());if(o.today&&o.today.date===t)rows.attendance[id+'_'+t]=o.today.rec;
 E=[o.adm,o.me].filter((x,i,a)=>x&&a.findIndex(y=>y.id===x.id)===i);me=o.me;offlineMode=true;offlinePin=pin||'';authed=true;ld={e:1,a:1,l:1,h:1,s:1,p:1,f:1};applyQueueOverlay();push('attendance');return true}
async function offlineLogin(i,p){const o=offLoad(i);if(!o||!o.hash)return er('No saved login for this ID on this device. Offline login only works if your company has offline punching enabled and you have logged in on this device before, while online.');
 if(!offAllowed(o))return er('Offline punching is not enabled for your company. Please connect to the internet to punch in or out.');
 let f={};try{f=JSON.parse(localStorage.getItem('hrms_offfail')||'{}')}catch(e){}
 if(f.n>=5&&Date.now()-f.t<300000)return er('Too many wrong attempts. Please wait a few minutes and try again.');
 const h=await pinHash(p,unb64(o.salt));
 if(h!==o.hash){const n=(f.n||0)+1;try{localStorage.setItem('hrms_offfail',JSON.stringify({n:n,t:Date.now()}))}catch(e){}return er('Invalid ID or PIN.')}
 try{localStorage.removeItem('hrms_offfail')}catch(e){}
 note='You are offline. You can still punch in and out. Your punches are saved on this device and will sync when the internet is back.';enterOffline(i,p);tab='day';render(1)}
const errKind=e=>((!e.code&&isNet(e))||e.code==='PGRST301'||/jwt/i.test(e.message||''))?'net':(e.message||'Rejected by the server');
async function syncOne(it){try{
 if(it.t==='in'){const r=await sb.from('hrms_docs').insert({coll:'attendance',id:it.id,data:it.data});if(!r.error)return 'done';if(r.error.code==='23505')return 'done';return errKind(r.error)}
 const g=await sb.from('hrms_docs').select('data').eq('coll','attendance').eq('id',it.id).maybeSingle();
 if(g.error)return errKind(g.error);if(!g.data)return 'No punch-in was found for this punch-out.';if(g.data.data.out)return 'done';
 const u=await sb.from('hrms_docs').update({data:Object.assign({},g.data.data,it.patch)}).eq('coll','attendance').eq('id',it.id).select('id');
 if(u.error)return errKind(u.error);if(!u.data||!u.data.length)return 'The server did not accept this punch-out.';return 'done'}catch(e){return isNet(e)?'net':(e.message||'Error')}}
async function syncPunches(){if(syncing||offlineMode||!authed||!me||navigator.onLine===false)return;let q=qLoad();if(!q.filter(x=>!x.err).length)return;syncing=true;let done=0,bad=0;
 try{try{await sb.auth.getSession()}catch(e){}
  for(let i=0;i<q.length;i++){const it=q[i];if(it.err)continue;const r=await syncOne(it);if(r==='net')break;if(r==='done'){q[i]=null;done++}else{it.err=r;bad++}}
  q=q.filter(Boolean);qSave(q)}finally{syncing=false}
 if(done||bad){try{await loadAll();applyQueueOverlay();await offSave('')}catch(e){}
  if(done)note=done+' punch'+(done>1?'es':'')+' saved offline '+(done>1?'were':'was')+' synced to the server.';if(bad)note=(note?note+' ':'')+bad+' could not be accepted by the server.';render(1)}}
async function tryReconnect(){if(!offlineMode||navigator.onLine===false||reconnecting)return;reconnecting=true;
 try{const id=me.id;let ses=null;try{ses=(await withTimeout(sb.auth.getSession(),8000)).data.session}catch(e){}
  if(!ses&&offlinePin){let r;try{r=await withTimeout(sb.auth.signInWithPassword({email:emailOf(id),password:PW(offlinePin)}),10000)}catch(e){return}
   if(r.error){if(!isNet(r.error)){note='You are back online, but your PIN no longer works. Please log out and log in again with your new PIN. Your saved punches are kept.';offlinePin='';render(1)}return}ses=r.data.session}
  if(!ses)return;await start(id)}finally{reconnecting=false}}
async function punchWrite(kind,t,L){const id=me.id+'_'+t,now=new Date().toISOString(),rec={empId:me.id,date:t,in:now,out:'',inLoc:L},patch={out:now,outLoc:L};
 if(!offlineMode&&navigator.onLine!==false){
  try{await withTimeout(kind==='in'?db.collection('attendance').doc(id).set(rec):db.collection('attendance').doc(id).update(patch),9000);offSave('');return}catch(e){if(!isNet(e)){note=e.message;return}}}
 if(RU(emp(me.id)||me).punchMode!=='both'){note='No internet connection. Your company allows online punching only, so this punch was not saved. Please connect to the internet and punch again.';return}
 const q=qLoad();
 if(kind==='in'){const d=Object.assign({},rec,{offlineIn:true});q.push({t:'in',id:id,date:t,data:d,at:now});rows.attendance[id]=Object.assign({},d)}
 else{const p=Object.assign({},patch,{offlineOut:true});q.push({t:'out',id:id,patch:p,at:now});rows.attendance[id]=Object.assign({},rows.attendance[id]||{},p)}
 qSave(q);push('attendance');offSave('');note='No internet: your punch '+(kind==='in'?'in':'out')+' was saved on this device and will sync automatically.'}
function syncBanner(){if(!me||offlineMode)return '';const q=qLoad(),bad=q.filter(x=>x.err),wait=q.length-bad.length;let h='';
 if(navigator.onLine===false)h+='<div class="err">'+(RU(emp(me.id)||me).punchMode==='both'?'You are offline. Punches are saved on this device and will sync automatically.':'You are offline. Your company allows online punching only, so please connect to the internet to punch in or out.')+'</div>';
 if(wait)h+='<div class="p" style="font-size:13px;font-weight:600;margin:6px 0">'+wait+' punch'+(wait>1?'es':'')+' saved on this device, waiting to sync.</div>';
 if(bad.length)h+='<div class="err">'+bad.length+' offline punch'+(bad.length>1?'es were':' was')+' not accepted by the server: '+esc(bad[0].err)+'. Please tell your Admin. <button class="s" data-a="dropFailed">Dismiss</button></div>';return h}
function queueCard(){const q=qLoad();return '<div class="card"><h2>Saved on this device ('+q.length+')</h2>'+tbl(['Punch','Time','Status'],q.map(it=>'<tr><td>'+(it.t==='in'?'Punch in':'Punch out')+'</td><td>'+esc(new Date(it.at).toLocaleString('en-IN'))+'</td><td>'+(it.err?'<span class="rj">Not accepted: '+esc(it.err)+'</span>':'<span class="p">Waiting to sync</span>')+'</td></tr>'))+'</div>'}
function offlineView(){const t=ymd(new Date()),a=rows.attendance[me.id+'_'+t];
 return '<div class="bar"><div class="brand"><img class="logo" src="'+LOGO_I+'" alt="OpsSaathi logo"><div><h1>OpsSaathi Solutions Private Limited</h1><span class="mut">'+esc(me.name)+' ('+esc(me.id)+') · Offline mode</span></div></div><button class="s" data-a="logout">Log out</button></div>'
 +'<div class="card"><h2>You are offline</h2><p class="mut">You can still punch in and out. Punches are saved on this device and will be sent to the server automatically when the internet is back. Keep this page open, or log in again later: saved punches are not lost.</p></div>'
 +(note?'<div class="err">'+esc(note)+'</div>':'')
 +'<div class="card"><h2>Today · '+fd(t)+'</h2><p>Punch in: <b>'+(a&&a.in?tm(a.in):'-')+'</b> &nbsp; Punch out: <b>'+(a&&a.out?tm(a.out):'-')+'</b></p><div class="row"><button class="g" data-a="pin" '+(a&&a.in?'disabled':'')+'>Punch In</button><button class="r" data-a="pout" '+(!a||!a.in||a.out?'disabled':'')+'>Punch Out</button></div></div>'+queueCard()}
addEventListener('online',()=>{if(offlineMode)tryReconnect();else if(authed)syncPunches();render()});
addEventListener('offline',()=>render());
setInterval(()=>{if(offlineMode)tryReconnect();else if(authed)syncPunches()},15000);
"""

LET_JS = r"""const LTYPES=[['offer','Offer letter'],['appointment','Appointment letter'],['confirmation','Confirmation letter'],['relieving','Relieving letter']],DOCXT='application/vnd.openxmlformats-officedocument.wordprocessingml.document';
const ltName=t=>(LTYPES.find(x=>x[0]===t)||[t,t])[1];
const LPH=['name','emp_id','designation','department','branch','company','joining_date','letter_date','effective_date','last_working_date','ctc','ctc_words','manager','signature','signatory_name','signatory_designation','approval_date'];
const tplOf=t=>LET.find(x=>x.kind==='tpl'&&x.type===t&&x.co===me.id);
const xmlEsc=s=>String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const sigXml=g=>'<w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"><wp:extent cx="'+g.cx+'" cy="'+g.cy+'"/><wp:docPr id="9001" name="Signature"/><a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="0" name="signature.png"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="rIdSig1" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="'+g.cx+'" cy="'+g.cy+'"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing>';
async function fillDocx(blob,vars,sig){
 const z=await JSZip.loadAsync(blob),miss={},names=Object.keys(z.files).filter(n=>/^word\/(document|header\d*|footer\d*)\.xml$/.test(n));let usedSig=false;
 if(!names.length)throw new Error('This is not a valid Word (.docx) file.');
 for(const n of names){const isDoc=n==='word/document.xml';let x=await z.file(n).async('string');
  x=x.replace(/<w:p[ >][\s\S]*?<\/w:p>/g,para=>{
   const ts=para.match(/<w:t(?:\s[^>]*)?>[\s\S]*?<\/w:t>/g)||[],txt=ts.map(t=>t.replace(/^<w:t(?:\s[^>]*)?>/,'').replace(/<\/w:t>$/,'')).join('');
   if(txt.indexOf('{{')<0)return para;
   const o0=txt.replace(/\{\{\s*([A-Za-z_]+)\s*\}\}/g,(m,k)=>{k=k.toLowerCase();if(k==='signature'&&sig&&isDoc){usedSig=true;return '\u0001'}if(Object.prototype.hasOwnProperty.call(vars,k))return xmlEsc(vars[k]);miss[k]=1;return m}),
    out=o0.indexOf('\u0001')<0?o0:o0.split('\u0001').join('</w:t></w:r><w:r>'+sigXml(sig)+'</w:r><w:r><w:t xml:space="preserve">');
   let first=true;const pp=o0.indexOf('\u0001')<0?para:para.replace(/\sw:line(Rule)?="[^"]*"/g,'');
   return pp.replace(/<w:t(?:\s[^>]*)?>[\s\S]*?<\/w:t>/g,()=>{if(first){first=false;return '<w:t xml:space="preserve">'+out+'</w:t>'}return '<w:t></w:t>'})});
  z.file(n,x)}
 if(usedSig){z.file('word/media/signature_approver.png',sig.bytes);
  const rf=z.file('word/_rels/document.xml.rels');if(rf){let rl=await rf.async('string');rl=rl.replace('</Relationships>','<Relationship Id="rIdSig1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/signature_approver.png"/></Relationships>');z.file('word/_rels/document.xml.rels',rl)}
  let ct=await z.file('[Content_Types].xml').async('string');if(!/Extension="png"/i.test(ct))ct=ct.replace(/<Types[^>]*>/,m=>m+'<Default Extension="png" ContentType="image/png"/>');z.file('[Content_Types].xml',ct)}
 return {blob:await z.generateAsync({type:'blob',mimeType:DOCXT,compression:'DEFLATE'}),missing:Object.keys(miss)}}
async function docxToPdf(blob){
 if(!(window.docx&&window.docx.renderAsync&&window.html2canvas&&window.jspdf&&window.jspdf.jsPDF))throw new Error('the PDF libraries did not load, check the internet connection and refresh');
 const fr=document.createElement('iframe');fr.setAttribute('aria-hidden','true');fr.style.cssText='position:fixed;left:-12000px;top:0;width:900px;height:1200px;border:0';document.body.appendChild(fr);
 try{const idoc=fr.contentDocument;idoc.open();idoc.write('<!doctype html><html><head><meta char'+'set="utf-8"><style>html,body{margin:0;background:#fff;color:#000}</style></head><body></body></html>');idoc.close();
  const box=idoc.createElement('div');idoc.body.appendChild(box);
  await window.docx.renderAsync(blob,box,null,{inWrapper:false,breakPages:true,useBase64URL:true,ignoreLastRenderedPageBreak:false});
  const imgs=[].slice.call(box.querySelectorAll('img'));await Promise.all(imgs.map(i=>i.complete?1:new Promise(rs=>{i.onload=i.onerror=rs})));
  try{if(idoc.fonts&&idoc.fonts.ready)await idoc.fonts.ready}catch(e){}
  await new Promise(rs=>setTimeout(rs,250));
  let pages=[].slice.call(box.querySelectorAll('section.docx'));if(!pages.length)pages=[box];
  const J=window.jspdf.jsPDF,pdf=new J({unit:'pt',format:'a4'}),PW=595.28,PH=841.89;let np=0;
  const cutAt=(cv,to,lim)=>{const g=cv.getContext('2d');for(let y=to;y>lim;y--){if(y+4>cv.height)continue;const d=g.getImageData(0,y,cv.width,4).data;let ok=true;for(let i=0;i<d.length;i+=4){if(d[i]<245||d[i+1]<245||d[i+2]<245){ok=false;break}}if(ok)return y}return to};
  for(let i=0;i<pages.length;i++){const cv=await window.html2canvas(pages[i],{scale:2,backgroundColor:'#ffffff',useCORS:true,logging:false}),pH=Math.round(cv.width*PH/PW),k=cv.width/PW,pad=Math.round(40*k),single=cv.height<=pH+12;let y0=0;
   while(y0<cv.height-12){const top=(!single&&y0>0)?pad:0;let y1;
    if(single)y1=cv.height;else{y1=Math.min(y0+pH-top-pad,cv.height);if(cv.height-y1<=pad)y1=cv.height;else y1=cutAt(cv,y1,y0+Math.round(pH*0.6))}
    const sl=document.createElement('canvas');sl.width=cv.width;sl.height=y1-y0;sl.getContext('2d').drawImage(cv,0,y0,cv.width,y1-y0,0,0,cv.width,y1-y0);
    if(np++)pdf.addPage();pdf.addImage(sl.toDataURL('image/jpeg',0.92),'JPEG',0,top/k,PW,PW*sl.height/cv.width);y0=y1}}
  return pdf.output('blob')}
 finally{fr.remove()}}
const saveBlob=(b,n)=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=n;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},4000)};
const signOf=()=>LET.find(x=>x.kind==='sign'&&x.co===me.id);
function letterVars(e,o){const S=SAL.find(s=>s.empId===e.id),A=adm(e)||{};
 return {name:e.name,emp_id:e.id,designation:o.desig||'',department:e.dept||'',branch:e.branch||'',company:A.company||'',joining_date:fd(e.joined||e.created||''),letter_date:fd(o.date),effective_date:fd(o.eff),last_working_date:fd(o.eff),ctc:S?mny(S.ctc):'',ctc_words:S?inWords(S.ctc):'',manager:e.managerId?nm(e.managerId):'',signature:'',signatory_name:o.sname||'',signatory_designation:o.sdesig||'',approval_date:o.adate?fd(o.adate):''}}
const letStatus=l=>l.status==='Released'?'<span class="ap">Released</span>':'<span class="p">Waiting for approval</span>';
function vMyLet(){const mine=LET.filter(l=>l.kind==='letter'&&l.empId===me.id&&l.status==='Released').sort((a,b)=>String(b.releasedAt||'').localeCompare(String(a.releasedAt||'')));
 return '<div class="card"><h2>My letters</h2><p class="mut">Letters approved and released by your Admin (offer, appointment, confirmation and relieving) appear here for download.</p>'+tbl(['Letter','Letter date','Released on',''],mine.map(l=>'<tr><td>'+esc(ltName(l.type))+'</td><td>'+esc(fd(l.letterDate))+'</td><td>'+esc(l.releasedAt?new Date(l.releasedAt).toLocaleDateString('en-IN'):'')+'</td><td><button data-a="dlLetter" data-i="'+esc(l.id)+'">Download</button></td></tr>'))+'</div>'}
function signCard(){const sg=signOf();return '<div class="card"><h2>Approver signature</h2><p class="mut">When you approve and release a letter, this signature, name and designation are placed in the letter wherever the template has <code>{{signature}}</code>, <code>{{signatory_name}}</code> and <code>{{signatory_designation}}</code>. A PNG image with a transparent background looks best.</p><div class="row">'+fld('Approver name','sg_n','text','value="'+esc(sg?sg.name:me.name)+'"')+fld('Designation','sg_d','text','value="'+esc(sg?sg.desig||'':'')+'"')+'<div><label for="sg_f">Signature image'+(sg&&sg.path?' (uploaded; choose a file to replace it)':'')+'</label><input id="sg_f" type="file" accept="image/png,image/jpeg"></div><div><button data-a="saveSign">Save signature</button></div></div><div class="err" id="er11"></div></div>'}
function vLetAdmin(){const emps=CE().filter(x=>x.role==='employee'||x.role==='manager'),ls=LET.filter(l=>l.kind==='letter'&&l.co===me.id).sort((a,b)=>String(b.created||'').localeCompare(String(a.created||'')));
 const tr=LTYPES.map(t=>{const tp=tplOf(t[0]);return '<tr><td><b>'+t[1]+'</b></td><td>'+(tp?esc(tp.name||'file')+' <span class="mut">('+esc(new Date(tp.at).toLocaleDateString('en-IN'))+')</span>':'<span class="p">Not uploaded</span>')+'</td><td><input id="tp_'+t[0]+'" type="file" accept=".docx" style="min-width:200px"></td><td><button data-a="saveTpl" data-t="'+t[0]+'">'+(tp?'Replace':'Upload')+'</button></td></tr>'}).join('');
 return '<div class="card"><h2>Letter templates</h2><p class="mut">Upload one Word (.docx) template for each letter. Write these placeholders where the details should appear: '+LPH.map(k=>'<code>{{'+k+'}}</code>').join(' ')+'. Type each placeholder in one go without changing its formatting inside the braces. Formatting of other text, headers, footers, logos and tables is kept.</p>'+tbl(['Letter','Current template','Choose file',''],[tr])+'<div class="err" id="er8"></div></div>'
 +signCard()+'<div class="card"><h2>Prepare a letter</h2><p class="mut">Prepare the letter, download it and check it, then approve it. The employee can download it only after you approve. Release a relieving letter before you deactivate the employee ID, because an inactive ID cannot log in.</p><div class="row"><div><label for="lt_e">Employee</label><select id="lt_e">'+emps.map(x=>'<option value="'+esc(x.id)+'">'+esc(x.name)+' ('+esc(x.id)+')'+(x.active===false?' - inactive':'')+'</option>').join('')+'</select></div><div><label for="lt_t">Letter</label><select id="lt_t">'+LTYPES.map(t=>'<option value="'+t[0]+'">'+t[1]+'</option>').join('')+'</select></div>'+fld('Designation','lt_d','text')+fld('Letter date','lt_dt','date','value="'+ymd(new Date())+'"')+fld('Effective date / last working day','lt_ef','date')+'<div><button data-a="genLetter">Prepare letter</button></div></div><div class="err" id="er9"></div></div>'
 +'<div class="card"><h2>Letters ('+ls.length+')</h2>'+tbl(['Employee','Letter','Letter date','Effective','Status','Action'],ls.map(l=>'<tr><td>'+esc(nm(l.empId))+' ('+esc(l.empId)+')</td><td>'+esc(ltName(l.type))+'</td><td>'+esc(fd(l.letterDate))+'</td><td>'+esc(fd(l.effDate))+'</td><td>'+letStatus(l)+'</td><td><button class="s" data-a="dlLetter" data-i="'+esc(l.id)+'">Download'+(l.status==='Released'?' PDF':'')+'</button> '+(l.status==='Released'?'<button class="s" data-a="dlLetter" data-i="'+esc(l.id)+'" data-f="docx">Word</button> <button class="s" data-a="letAct" data-i="'+esc(l.id)+'" data-s="Draft">Withdraw</button>':'<button class="g" data-a="letAct" data-i="'+esc(l.id)+'" data-s="Released">Approve and release</button>')+' <button class="r" data-a="letAct" data-i="'+esc(l.id)+'" data-s="Delete">Delete</button></td></tr>'))+'</div>'}
const vLet=()=>me.role==='admin'?vLetAdmin():vMyLet();
"""

LET_ACTS = r""" salCalc(d){const p=d.p,st=curStruct(p);if(!st)return;const cf=st.comps,mc=parseFloat($(p+'mctc').value);if(!(mc>0)){$(p+'sum').innerHTML='<span class="rj">Enter the monthly CTC first.</span>';return}
  const fx={};cf.forEach(c=>{const i=$(p+'sc_'+c.id);fx[c.id]=i?parseFloat(i.value)||0:0});const a=calcSal(cf,mc,fx);
  cf.forEach(c=>{const i=$(p+'sc_'+c.id);if(i)i.value=a[c.id]});salSum(p)},
 cfgPick(d){cfgSync();cfgSel=d.i;render(1)},
 cfgNew(){cfgSync();let n=0;cfgDraft.forEach(x=>{const m=/^s(\d+)$/.exec(x.id);if(m)n=Math.max(n,+m[1])});const id='s'+(n+1);cfgDraft.push({id:id,name:'Structure '+(n+1),comps:[]});cfgSel=id;render(1)},
 cfgDup(){cfgSync();const S=cfgS();if(!S)return;let n=0;cfgDraft.forEach(x=>{const m=/^s(\d+)$/.exec(x.id);if(m)n=Math.max(n,+m[1])});const id='s'+(n+1);cfgDraft.push({id:id,name:(S.name+' (copy)').slice(0,40),comps:S.comps.map(c=>Object.assign({},c))});cfgSel=id;render(1)},
 cfgDelS(){cfgSync();const S=cfgS();if(!S)return;const used=SAL.filter(x=>x.comps&&(x.structId||'s1')===S.id).length;
  if(!confirm('Delete the structure "'+S.name+'"?'+(used?' '+used+' employee'+(used===1?' uses':'s use')+' it. Their saved salaries stay as they are.':'')))return;
  cfgDraft=cfgDraft.filter(x=>x.id!==S.id);render(1)},
 cfgAdd(){cfgSync();const S=cfgS();if(!S)return;const nid=()=>{let n=0;S.comps.forEach(c=>{const m=/^c(\d+)$/.exec(c.id);if(m)n=Math.max(n,+m[1])});return 'c'+(n+1)};S.comps.push({id:nid(),name:'',kind:'earning',calc:'fixed',val:0,ref:'',cap:0,when:'pro'});render(1)},
 cfgDel(d){cfgSync();const S=cfgS();if(!S)return;const c=S.comps[+d.i];if(!c)return;S.comps.splice(+d.i,1);S.comps.forEach(y=>{if(y.ref===c.id){y.ref='';if(y.calc==='pctcomp')y.calc='fixed'}});render(1)},
 cfgUp(d){cfgSync();const S=cfgS();if(!S)return;const i=+d.i,a=S.comps;if(i>0){const t=a[i];a[i]=a[i-1];a[i-1]=t}render(1)},
 cfgDown(d){cfgSync();const S=cfgS();if(!S)return;const i=+d.i,a=S.comps;if(i<a.length-1){const t=a[i];a[i]=a[i+1];a[i+1]=t}render(1)},
 cfgExample(){cfgSync();const S=cfgS();if(!S)return;if(S.comps.length&&!confirm('Replace the items of this structure with the example?'))return;
  S.comps=[{id:'c1',name:'Basic',kind:'earning',calc:'pctctc',val:50,ref:'',cap:0,when:'pro'},{id:'c2',name:'HRA',kind:'earning',calc:'pctcomp',val:50,ref:'c1',cap:0,when:'pro'},{id:'c3',name:'SA',kind:'earning',calc:'balance',val:0,ref:'',cap:0,when:'pro'},{id:'c4',name:'PF - employer',kind:'employer',calc:'pctcomp',val:12,ref:'c1',cap:1800,when:'pro'},{id:'c5',name:'PF - employee',kind:'deduction',calc:'pctcomp',val:12,ref:'c1',cap:1800,when:'pro'},{id:'c6',name:'LWF',kind:'deduction',calc:'fixed',val:0,ref:'',cap:0,when:'opt'}];render(1)},
 async cfgSave(){if(me.role!=='admin')return;cfgSync();const m=$('er10'),D=cfgDraft||[],sn={};
  const bad=(t,sid)=>{if(sid&&sid!==cfgSel){cfgSel=sid;render(1)}const e=$('er10');if(e)e.textContent=t};
  if(!D.length){if(!confirm('Remove all salary structures? New salaries will use the old fixed fields again.'))return;
   try{if(CFG.some(x=>x.id==='C_'+me.id))await db.collection('paycfg').doc('C_'+me.id).delete();cfgDraft=null;note='Salary structures removed.';render(1)}catch(e){m.textContent=e.message}return}
  for(const S of D){const d=S.comps,seen={},pre='Structure "'+(S.name||'Unnamed')+'": ';
   if(!S.name){return bad('Every structure needs a name. Enter a name for the structure shown.',S.id)}
   if(sn[S.name.toLowerCase()]){return bad('The structure name "'+S.name+'" is used twice.',S.id)}sn[S.name.toLowerCase()]=1;
   if(!d.length){return bad(pre+'add at least one item, or delete this structure.',S.id)}
   for(let i=0;i<d.length;i++){const c=d[i];
    if(!c.name){return bad(pre+'row '+(i+1)+': enter an item name.',S.id)}
    if(seen[c.name.toLowerCase()]){return bad(pre+'the item name "'+c.name+'" is used twice.',S.id)}seen[c.name.toLowerCase()]=1;
    if(!CFGK[c.kind]){return bad(pre+c.name+': choose a type.',S.id)}
    if(!CALCK.some(x=>x[0]===c.calc)){return bad(pre+c.name+': choose how it is calculated.',S.id)}
    if((c.calc==='pctctc'||c.calc==='pctcomp')&&!(c.val>0&&c.val<=100)){return bad(pre+c.name+': enter a percentage between 0 and 100.',S.id)}
    if(c.calc==='pctcomp'&&!d.slice(0,i).some(y=>y.id===c.ref&&y.calc!=='balance')){return bad(pre+c.name+': choose an earlier item for the percentage. Move items up or down if needed.',S.id)}
    if(c.calc==='balance'&&c.kind!=='earning'){return bad(pre+c.name+': only an Earning item can be the balance of CTC.',S.id)}
    if(c.cap<0){return bad(pre+c.name+': the maximum cannot be negative.',S.id)}}
   if(d.filter(c=>c.calc==='balance').length>1){return bad(pre+'only one item can be the balance of CTC.',S.id)}
   if(!d.some(c=>c.kind==='earning')){return bad(pre+'add at least one Earning item.',S.id)}}
  m.textContent='Saving...';
  try{await db.collection('paycfg').doc('C_'+me.id).set({kind:'cfg',co:me.id,structs:D.map(S=>({id:S.id,name:S.name,comps:S.comps.map(c=>({id:c.id,name:c.name,kind:c.kind,calc:c.calc,val:c.calc==='pctctc'||c.calc==='pctcomp'?c.val:0,ref:c.calc==='pctcomp'?c.ref:'',cap:c.calc==='balance'?0:(c.cap||0),when:c.kind==='deduction'?(c.when||'pro'):'pro'}))})),updated:new Date().toISOString(),by:me.id});
   cfgDraft=null;note='Salary structures saved. Open an employee from Employees, then Edit, to choose a structure and set their salary.';render(1)}catch(e){m.textContent=e.message}},
 async saveTpl(d){if(me.role!=='admin')return;const m=$('er8'),el=$('tp_'+d.t),f=el&&el.files&&el.files[0];
  if(!f){m.textContent='Choose a Word (.docx) file first.';return}
  if(!/\.docx$/i.test(f.name)){m.textContent='Only Word (.docx) templates are supported. Save your file as .docx.';return}
  if(f.size>3*1024*1024){m.textContent='The template is larger than 3 MB.';return}
  m.textContent='Checking and uploading...';
  try{const z=await JSZip.loadAsync(f);if(!z.file('word/document.xml'))throw new Error('This does not look like a valid .docx file.');
   const path=me.id+'/'+me.id+'/tpl_'+d.t+'.docx',u=await sb.storage.from('hrms-docs').upload(path,f,{upsert:true,contentType:DOCXT});
   if(u.error)throw new Error('Upload failed: '+u.error.message);
   await db.collection('letters').doc('T_'+me.id+'_'+d.t).set({kind:'tpl',co:me.id,type:d.t,path:path,name:f.name,size:f.size,at:new Date().toISOString(),by:me.id});
   note=ltName(d.t)+' template saved.';render(1)}catch(e){m.textContent=e.message}},
 async genLetter(){if(me.role!=='admin')return;const m=$('er9'),i=$('lt_e').value,t=$('lt_t').value,x=emp(i),tp=tplOf(t);
  if(!x||x.role==='admin'||x.role==='superadmin'||coOf(x)!==me.id){m.textContent='Choose an employee.';return}
  if(!tp){m.textContent='Upload the '+ltName(t)+' template first.';return}
  const o={desig:$('lt_d').value.trim(),date:$('lt_dt').value,eff:$('lt_ef').value};
  if(!o.date){m.textContent='Letter date is required.';return}
  if(!o.eff){m.textContent=(t==='relieving'?'Last working day':'Effective date')+' is required.';return}
  m.textContent='Preparing letter...';
  try{const dl=await sb.storage.from('hrms-docs').download(tp.path);if(dl.error)throw new Error('Could not read the template: '+dl.error.message);
   const sg0=signOf(),r=await fillDocx(dl.data,letterVars(x,Object.assign({sname:sg0&&sg0.name,sdesig:sg0&&sg0.desig},o))),ts=Date.now(),id=x.id+'_'+t+'_'+ts,path=me.id+'/'+x.id+'/letters/'+t+'_'+ts+'.docx';
   const u=await sb.storage.from('hrms-docs').upload(path,r.blob,{contentType:DOCXT});if(u.error)throw new Error('Upload failed: '+u.error.message);
   await db.collection('letters').doc(id).set({kind:'letter',empId:x.id,co:me.id,type:t,status:'Draft',path:path,designation:o.desig,letterDate:o.date,effDate:o.eff,created:new Date().toISOString(),by:me.id});
   note=ltName(t)+' prepared for '+x.name+'. Download and check it, then approve it. The signature is added when you approve.'+(r.missing.length?' Warning: these placeholders are not recognised and were left as they are: '+r.missing.map(k=>'{{'+k+'}}').join(', ')+'.':'');render(1)}catch(e){m.textContent=e.message}},
 async saveSign(){if(me.role!=='admin')return;const m=$('er11'),n=$('sg_n').value.trim(),dg=$('sg_d').value.trim(),el=$('sg_f'),f=el&&el.files&&el.files[0],old=signOf();
  if(!n){m.textContent='Enter the approver name.';return}
  if(!f&&!(old&&old.path)){m.textContent='Choose a signature image (PNG or JPG).';return}
  m.textContent='Saving...';
  try{let path=old&&old.path,w=old&&old.w,h=old&&old.h;
   if(f){if(!/^image\/(png|jpeg)$/.test(f.type))throw new Error('The signature must be a PNG or JPG image.');
    let bmp;try{bmp=await createImageBitmap(f)}catch(e){throw new Error('Could not read this image.')}
    const sc=Math.min(1,600/bmp.width,240/bmp.height),c=document.createElement('canvas');c.width=Math.max(1,Math.round(bmp.width*sc));c.height=Math.max(1,Math.round(bmp.height*sc));c.getContext('2d').drawImage(bmp,0,0,c.width,c.height);
    const b=await new Promise(rs=>c.toBlob(rs,'image/png'));if(!b)throw new Error('Could not process the image.');w=c.width;h=c.height;path=me.id+'/'+me.id+'/signature.png';
    const u=await sb.storage.from('hrms-docs').upload(path,b,{upsert:true,contentType:'image/png'});if(u.error)throw new Error('Upload failed: '+u.error.message)}
   await db.collection('letters').doc('S_'+me.id).set({kind:'sign',co:me.id,name:n,desig:dg,path:path,w:w,h:h,at:new Date().toISOString(),by:me.id});
   note='Approver signature saved.';render(1)}catch(e){m.textContent=e.message}},
 async letAct(d){if(me.role!=='admin')return;const l=LET.find(y=>y.id===d.i&&y.kind==='letter'&&y.co===me.id);if(!l)return;
  try{if(d.s==='Released'){if(!confirm('Release this '+ltName(l.type)+' to '+nm(l.empId)+'? They will be able to download it.'))return;
    const sg=signOf(),tp=tplOf(l.type),x=emp(l.empId),oldPath=l.path;if(!tp||!x)throw new Error('The '+ltName(l.type)+' template or the employee was not found.');
    if(!sg||!sg.path){if(!confirm('No approver signature has been uploaded, so the letter will be released without a signature image. Continue?'))return}
    const dl=await sb.storage.from('hrms-docs').download(tp.path);if(dl.error)throw new Error('Could not read the template: '+dl.error.message);
    let sig=null;if(sg&&sg.path){const im=await sb.storage.from('hrms-docs').download(sg.path);if(im.error)throw new Error('Could not read the signature: '+im.error.message);const sc=Math.min(180/sg.w,60/sg.h);sig={bytes:new Uint8Array(await im.data.arrayBuffer()),cx:Math.round(sg.w*sc*12700),cy:Math.round(sg.h*sc*12700)}}
    const fr=await fillDocx(dl.data,letterVars(x,{desig:l.designation,date:l.letterDate,eff:l.effDate,sname:sg&&sg.name,sdesig:sg&&sg.desig,adate:ymd(new Date())}),sig),path=me.id+'/'+x.id+'/letters/'+l.type+'_'+Date.now()+'_signed.docx';
    let pb=null,pdfErr='';try{pb=await docxToPdf(fr.blob)}catch(e){pdfErr=e.message||String(e)}
    if(!pb&&!confirm('The PDF could not be created ('+pdfErr+'). Release this letter as a Word file instead?'))return;
    const up=await sb.storage.from('hrms-docs').upload(path,fr.blob,{contentType:DOCXT});if(up.error)throw new Error('Upload failed: '+up.error.message);
    let pdfPath='';if(pb){pdfPath=path.replace(/\.docx$/,'.pdf');const pu=await sb.storage.from('hrms-docs').upload(pdfPath,pb,{contentType:'application/pdf'});if(pu.error){try{await sb.storage.from('hrms-docs').remove([path])}catch(e){}throw new Error('PDF upload failed: '+pu.error.message)}}
    await db.collection('letters').doc(l.id).update({status:'Released',path:path,pdfPath:pdfPath,signed:!!sig,signedBy:sg?sg.name:'',releasedAt:new Date().toISOString(),releasedBy:me.id});
    try{await sb.storage.from('hrms-docs').remove([oldPath,l.pdfPath].filter(Boolean))}catch(e){}
    note=ltName(l.type)+' approved'+(sig?' with signature':'')+' and released to '+nm(l.empId)+(pdfPath?' as a PDF.':'.');render(1)}
   else if(d.s==='Draft'){await db.collection('letters').doc(l.id).update({status:'Draft',releasedAt:'',releasedBy:''});note='Letter withdrawn. '+nm(l.empId)+' can no longer download it.';render(1)}
   else if(d.s==='Delete'){if(!confirm('Delete this letter permanently?'))return;try{await sb.storage.from('hrms-docs').remove([l.path,l.pdfPath].filter(Boolean))}catch(e){}await db.collection('letters').doc(l.id).delete();note='Letter deleted.';render(1)}}
  catch(e){note=e.message;render(1)}},
 async dlLetter(d){const l=LET.find(y=>y.id===d.i&&y.kind==='letter');if(!l)return;if(me.role!=='admin'&&(l.empId!==me.id||l.status!=='Released'))return;
  const base=ltName(l.type)+' - '+nm(l.empId),url=async(pth,fn)=>{const r=await sb.storage.from('hrms-docs').createSignedUrl(pth,120,{download:fn});if(r.error||!r.data){note='Could not download the letter: '+(r.error?r.error.message:'not found');render(1);return}window.location.href=r.data.signedUrl};
  if(l.pdfPath&&d.f!=='docx'){await url(l.pdfPath,base+'.pdf');return}
  if(d.f==='docx'||l.status!=='Released'){await url(l.path,base+'.docx');return}
  try{note='Preparing your PDF...';render(1);const dl=await sb.storage.from('hrms-docs').download(l.path);if(dl.error)throw new Error(dl.error.message);saveBlob(await docxToPdf(dl.data),base+'.pdf');note='';render(1)}
  catch(e){note='Could not create the PDF ('+(e.message||e)+'). Downloading the Word file instead.';render(1);await url(l.path,base+'.docx')}},
"""

CAL_JS = r"""let calMonth='';
const MONTHN=['January','February','March','April','May','June','July','August','September','October','November','December'],WDN=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
function calInfo(e,d,t){const j=e.joined||e.created;if(j&&d<j)return null;
 const R=RU(e),a=A.find(x=>x.id===e.id+'_'+d),worked=!!(a&&a.in)&&d<=t,hl=hol(coOf(e),d);
 if(R.weeklyOff.includes(new Date(d+'T00:00:00').getDay()))return {b:worked?'P/WO':'WO',c:worked?'g':'b',k:'wo',s:worked?'Weekly Off (worked)':'Weekly Off'};
 if(hl)return {b:worked?'P/HOL':'HOL',c:worked?'g':'h',k:'hol',s:'Holiday - '+hl.name};
 const s=status(e,d,t);
 if(!s||(d===t&&!a&&s==='Absent'))return {b:'-',c:'n',k:'',s:d===t?'Today':''};
 if(s.startsWith('Present')){if(s.indexOf('(WFH)')>=0)return {b:'WFH',c:'p',k:'p',s:s};return /Short Leave/.test(s)?{b:'SL',c:'g',k:'p',s:s}:{b:'PP',c:'g',k:'p',s:s}}
 if(s.startsWith('Half Day (Short'))return {b:'HD',c:'o',k:'hd',s:s};
 if(s.startsWith('Missed'))return {b:'MP',c:'o',k:'p',s:s};
 if(s==='On Leave - Leave Without Pay')return {b:'LWP',c:'r',k:'a',s:s};
 if(s==='On Leave - Half Day')return {b:'HL',c:'p',k:'hl',s:s};
 if(s.startsWith('On Leave'))return {b:'LV',c:'p',k:'l',s:s};
 if(s.startsWith('WFH'))return {b:'WFH',c:'p',k:'p',s:s};
 return {b:'AB',c:'r',k:'a',s:s}}
function calCard(){const t=ymd(new Date()),j=(me.joined||me.created||'').slice(0,7);let ms=[];
 {const d=new Date();d.setDate(1);for(let i=0;i<12;i++){ms.push(d.getFullYear()+'-'+pad(d.getMonth()+1));d.setMonth(d.getMonth()-1)}}
 ms=ms.filter(m=>!j||m>=j);if(!ms.length)ms=[t.slice(0,7)];
 const ym=ms.includes(calMonth)?calMonth:ms[0],y=+ym.slice(0,4),m=+ym.slice(5),D=new Date(y,m,0).getDate(),first=new Date(y,m-1,1).getDay(),c={p:0,a:0,wo:0,hol:0,l:0},nf=x=>String(+x.toFixed(1));
 let rows='',cells='';for(let i=0;i<first;i++)cells+='<td></td>';
 for(let i=1;i<=D;i++){const d=ym+'-'+pad(i),f=calInfo(me,d,t),a=A.find(x=>x.id===me.id+'_'+d);
  if(f){if(f.k==='p')c.p+=1;else if(f.k==='hd'){c.p+=.5;c.a+=.5}else if(f.k==='hl'){c.l+=.5;c.a+=.5}else if(f.k==='a')c.a+=1;else if(f.k==='l')c.l+=1;else if(f.k==='wo')c.wo+=1;else if(f.k==='hol')c.hol+=1}
  const ttl=fd(d)+(f&&f.s?' - '+f.s:'')+(a&&a.in?' | In '+tm(a.in)+(a.out?', Out '+tm(a.out):''):'')+(a&&a.reg?' | Regularized':'');
  cells+='<td class="'+(d===t?'tod':'')+'" title="'+esc(ttl)+'"><span class="cd">'+i+'</span>'+(f?'<span class="cb k_'+f.c+'">'+f.b+'</span>':'')+'</td>';
  if((first+i)%7===0||i===D){if(i===D)for(let z=(first+i)%7;z>0&&z<7;z++)cells+='<td></td>';rows+='<tr>'+cells+'</tr>';cells=''}}
 return '<div class="card"><div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:12px"><h2 style="margin:0">Calendar</h2><div style="width:190px"><select id="calm" aria-label="Month">'+ms.map(v=>'<option value="'+v+'"'+(v===ym?' selected':'')+'>'+MONTHN[+v.slice(5)-1]+' '+v.slice(0,4)+'</option>').join('')+'</select></div></div>'
  +'<div class="tw"><table class="cal"><tr>'+WDN.map(w=>'<th><span class="wd">'+w+'</span></th>').join('')+'</tr>'+rows+'</table></div>'
  +'<div class="cs"><span class="ap">Present '+nf(c.p)+'</span><span class="rj">Absent '+nf(c.a)+'</span><span class="k_bt">Week Off '+nf(c.wo)+'</span><span class="k_ht">Holiday '+nf(c.hol)+'</span><span class="k_pt">Leave '+nf(c.l)+'</span></div>'
  +'<p class="mut" style="margin:8px 0 0">PP present &middot; WFH work from home &middot; SL short leave &middot; HD half day (short hours) &middot; MP missed punch-out &middot; AB absent &middot; LV leave &middot; LWP leave without pay &middot; WO weekly off &middot; HOL holiday &middot; P/WO worked on a weekly off. Tap or hold a day to see its details.</p></div>'}
function bdayCard(){const now=new Date(),t0=new Date(now.getFullYear(),now.getMonth(),now.getDate()),L=[];
 BDY.forEach(b=>{const x=emp(b.empId);if(!x||x.active===false||x.role==='superadmin'||coOf(x)!==coOf(me)||!/^\d{2}-\d{2}$/.test(b.md||''))return;
  const mo=+b.md.slice(0,2),dy=+b.md.slice(3);if(mo<1||mo>12||dy<1||dy>31)return;let n=null;
  for(const yr of [t0.getFullYear(),t0.getFullYear()+1]){let d=new Date(yr,mo-1,dy);if(mo===2&&dy===29&&d.getMonth()!==1)d=new Date(yr,1,28);const diff=Math.round((d-t0)/864e5);if(diff>=0){n={d:d,diff:diff};break}}
  if(n&&n.diff<=7)L.push({id:x.id,name:x.name,d:n.d,diff:n.diff})});
 L.sort((a,b)=>a.diff-b.diff||String(a.name).localeCompare(String(b.name)));
 return '<div class="card"><h2>Upcoming birthdays <span class="mut">(next 7 days)</span></h2>'+(L.length?L.map(b=>'<div class="bi"><span class="bn">'+esc(b.name)+(b.id===me.id?' (You)':'')+'</span><span class="mut">'+esc(b.d.toLocaleDateString('en-IN',{weekday:'short',day:'numeric',month:'short'}))+'</span><span class="cb bt '+(b.diff===0?'k_g':'k_p')+'">'+(b.diff===0?'Today':b.diff===1?'Tomorrow':'in '+b.diff+' days')+'</span></div>').join(''):'<p class="mut" style="margin:0">No birthdays in the next 7 days.</p>')+'</div>'}
function vDayCal(){const h=vDay(),i=h.indexOf('<div class="card"><h2>Last 31 records'),k=i<0?h.length:i;return h.slice(0,k)+calCard()+regCard()+h.slice(k)+bdayCard()}
"""

REG_JS = r"""const regLimitOf=e=>{const a=emp(coOf(e)),n=a&&a.regLimit!=null?parseInt(a.regLimit,10):0;return isNaN(n)||n<0?0:n};
const regTxt=()=>{const n=regLimitOf(me);return n>0?n+' day'+(n===1?'':'s')+' per employee per month':'Not enabled (set by the Super Admin)'};
const regIso=(d,t)=>new Date(d+'T'+(t||'00:00')+':00').toISOString();
function mergeA(){const ids={},v=REG.filter(x=>x.status==='Approved'&&x.date&&x.empId).map(x=>{const id=x.empId+'_'+x.date;ids[id]=1;return {id:id,empId:x.empId,date:x.date,in:regIso(x.date,x.inTime),out:regIso(x.date,x.outTime),reg:true,regBy:x.by||''}});A=ARAW.filter(a=>!ids[a.id]).concat(v)}
const regUsed=(id,ym)=>REG.filter(x=>x.empId===id&&(x.date||'').slice(0,7)===ym&&(x.status==='Pending'||x.status==='Approved')).length;
const regHrs=x=>{const a=(x.inTime||'0:0').split(':'),b=(x.outTime||'0:0').split(':');return Math.max(0,((+b[0])*60+(+b[1])-((+a[0])*60+(+a[1])))/60)};
const regT=s=>{if(!s)return '';const p=s.split(':');let h=+p[0];const ap=h>=12?'pm':'am';h=h%12||12;return pad(h)+':'+p[1]+' '+ap};
function regCard(){if(me.role==='admin'||me.role==='superadmin')return '';
 const lim=regLimitOf(me),now=new Date(),max=ymd(new Date(now.getFullYear(),now.getMonth(),now.getDate()-1)),min0=ymd(new Date(now.getFullYear(),now.getMonth()-1,1)),jn=me.joined||me.created||'',min=jn&&jn>min0?jn:min0,cur=ymd(now).slice(0,7),
  mine=REG.filter(x=>x.empId===me.id).sort((a,b)=>b.date.localeCompare(a.date)||String(b.applied).localeCompare(String(a.applied))).slice(0,15),used=regUsed(me.id,cur),head='<div class="card"><h2>Regularize attendance</h2>';
 if(lim<=0)return head+'<p class="mut" style="margin:0">Attendance regularization is not enabled for your company. Please contact your Admin.</p></div>';
 return head+'<p class="mut">Forgot to punch, punched late, or left without punching out? Send the correct times for a past day and your approver will accept or reject it. Your company allows <b>'+lim+'</b> regularization day'+(lim===1?'':'s')+' per month. This month: <b>'+used+' of '+lim+'</b> used (pending and approved requests count, rejected ones do not). You can regularize days from last month and this month, up to yesterday. Weekly offs and holidays need no regularization.</p>'
  +'<div class="row">'+fld('Date','rg_d','date','min="'+min+'" max="'+max+'"')+fld('In time','rg_i','time','value="09:00"')+fld('Out time','rg_o','time','value="18:00"')+fld('Reason','rg_r','text','maxlength="120"')+'<div><button data-a="regSubmit">Send request</button></div></div><div class="err" id="rg_m"></div>'
  +(mine.length?'<h3 style="margin:14px 0 6px;font-size:15px">My regularization requests</h3>'+tbl(['Date','In','Out','Reason','Status','Remark',''],mine.map(x=>'<tr><td>'+esc(fd(x.date))+'</td><td>'+esc(regT(x.inTime))+'</td><td>'+esc(regT(x.outTime))+'</td><td>'+esc(x.reason||'')+'</td><td>'+st(x.status)+'</td><td>'+esc(x.remark||'')+'</td><td>'+(x.status==='Pending'?'<button class="s" data-a="regCancel" data-i="'+esc(x.id)+'">Cancel</button>':'')+'</td></tr>')):'')+'</div>'}
const regOn=()=>regLimitOf(me)>0||REG.some(mine_);
function regPendCard(){if(!regOn())return '';const pend=REG.filter(mine_).filter(x=>x.status==='Pending').sort((a,b)=>String(a.applied).localeCompare(String(b.applied)));
 return '<div class="card"><h2>Attendance regularization requests ('+pend.length+')</h2><p class="mut">The employee asks you to correct a past day. If you approve, the requested in and out times replace that day\'s punches, and the usual attendance rules (full day, half day, short leave) are applied to them.</p>'+tbl(['Employee','Date','Requested in / out','Hours','Existing punches','Reason','Used (month)','Remark','Action'],pend.map(x=>{const o=ARAW.find(a=>a.id===x.empId+'_'+x.date);return '<tr><td>'+esc(nm(x.empId))+' ('+esc(x.empId)+')</td><td>'+esc(fd(x.date))+'</td><td>'+esc(regT(x.inTime))+' - '+esc(regT(x.outTime))+'</td><td>'+regHrs(x).toFixed(2)+'</td><td>'+(o?esc(tm(o.in)||'-')+' - '+esc(tm(o.out)||'-'):'<span class="mut">No punches</span>')+'</td><td>'+esc(x.reason||'')+'</td><td>'+regUsed(x.empId,(x.date||'').slice(0,7))+' of '+regLimitOf(emp(x.empId)||me)+'</td><td><input id="rr_'+esc(x.id)+'" style="min-width:140px"></td><td><button class="g" data-a="regDec" data-i="'+esc(x.id)+'" data-s="Approved">Approve</button> <button class="r" data-a="regDec" data-i="'+esc(x.id)+'" data-s="Rejected">Reject</button></td></tr>'}))+'</div>'}
function regDoneCard(){if(!regOn())return '';const done=REG.filter(mine_).filter(x=>x.status!=='Pending').sort((a,b)=>String(b.decidedOn||'').localeCompare(String(a.decidedOn||''))).slice(0,25);
 return '<div class="card"><h2>Recent regularization decisions</h2>'+tbl(['Employee','Date','In','Out','Status','Remark'],done.map(x=>'<tr><td>'+esc(nm(x.empId))+'</td><td>'+esc(fd(x.date))+'</td><td>'+esc(regT(x.inTime))+'</td><td>'+esc(regT(x.outTime))+'</td><td>'+st(x.status)+'</td><td>'+esc(x.remark||'')+'</td></tr>'))+'</div>'}
"""

REG_ACTS = r""" async regSubmit(){if(me.role==='admin'||me.role==='superadmin')return;const m=$('rg_m'),d=$('rg_d').value,i=$('rg_i').value,o=$('rg_o').value,r=$('rg_r').value.trim(),lim=regLimitOf(me);
  if(lim<=0){m.textContent='Attendance regularization is not enabled for your company.';return}
  const now=new Date(),max=ymd(new Date(now.getFullYear(),now.getMonth(),now.getDate()-1)),min=ymd(new Date(now.getFullYear(),now.getMonth()-1,1));
  if(!d){m.textContent='Choose the date to regularize.';return}
  if(d>max){m.textContent='You can regularize only past days, up to yesterday.';return}
  if(d<min){m.textContent='You can regularize only days from last month and this month.';return}
  const j=me.joined||me.created;if(j&&d<j){m.textContent='This date is before your joining date.';return}
  if(!i||!o){m.textContent='Enter both the in time and the out time.';return}
  if(o<=i){m.textContent='The out time must be after the in time.';return}
  if(!r){m.textContent='Please enter a short reason.';return}
  if(RU(me).weeklyOff.includes(new Date(d+'T00:00:00').getDay())||hol(coOf(me),d)){m.textContent='That day is a weekly off or a holiday, so no regularization is needed.';return}
  const id=me.id+'_'+d,ex=REG.find(x=>x.id===id);
  if(ex&&ex.status!=='Rejected'){m.textContent='You already have a '+ex.status.toLowerCase()+' request for this date.';return}
  if(regUsed(me.id,d.slice(0,7))>=lim){m.textContent='You have already used all '+lim+' regularization day'+(lim===1?'':'s')+' for '+new Date(d+'T00:00:00').toLocaleString('en-IN',{month:'long',year:'numeric'})+'.';return}
  m.textContent='Sending...';
  try{await db.collection('regs').doc(id).set({empId:me.id,co:coOf(me),date:d,inTime:i,outTime:o,reason:r,status:'Pending',applied:new Date().toISOString(),by:'',remark:'',decidedOn:''});note='Regularization request sent for '+fd(d)+'. Your approver will review it.';render(1)}catch(e){m.textContent=e.message}},
 async regCancel(d){const x=REG.find(y=>y.id===d.i);if(!x||x.empId!==me.id||x.status!=='Pending')return;try{await db.collection('regs').doc(d.i).delete();note='Request cancelled.';render(1)}catch(e){note=e.message;render(1)}},
 async regDec(d){const x=REG.find(y=>y.id===d.i);if(!x||x.empId===me.id||!mine_(x)||x.status!=='Pending')return;
  try{await db.collection('regs').doc(d.i).update({status:d.s,by:me.id,remark:($('rr_'+d.i)||{value:''}).value.trim(),decidedOn:new Date().toISOString()});note='Regularization '+d.s.toLowerCase()+' for '+nm(x.empId)+'.';render(1)}catch(e){note=e.message;render(1)}},
"""

CHAT_JS = r"""let chatWith='';
const chatCfg=()=>CHAT.find(x=>x.kind==='cfg'&&x.co===coOf(me));
const chatMode=()=>{const c=chatCfg();return c&&(c.mode==='mgr'||c.mode==='all')?c.mode:'admin'};
const chatOn=()=>{if(!me||me.role==='superadmin')return false;const a=emp(coOf(me));return !!(a&&a.chatEnabled===true)};
const chatPair=(a,b)=>{if(!a||!b||a.id===b.id)return false;if(a.role==='admin'||b.role==='admin')return true;const m=chatMode();return m==='all'||(m==='mgr'&&(a.role==='manager'||b.role==='manager'))};
const chatPeople=()=>E.filter(x=>x.id!==me.id&&x.role!=='superadmin'&&x.active!==false&&coOf(x)===coOf(me)&&chatPair(me,x));
const chatMsgs=id=>CHAT.filter(x=>x.kind==='msg'&&((x.from===me.id&&x.to===id)||(x.from===id&&x.to===me.id))).sort((a,b)=>String(a.at).localeCompare(String(b.at)));
const chatRKey=()=>'chat_read_'+(me?me.id:'');
const chatReads=()=>{try{return JSON.parse(localStorage.getItem(chatRKey())||'{}')}catch(e){return {}}};
const chatMark=id=>{try{const r=chatReads(),m=chatMsgs(id),l=m.length?m[m.length-1].at:'';if(l){r[id]=l;localStorage.setItem(chatRKey(),JSON.stringify(r))}}catch(e){}};
const chatUnread=id=>{const r=chatReads()[id]||'';return CHAT.filter(x=>x.kind==='msg'&&x.from===id&&x.to===me.id&&String(x.at)>r).length};
const chatUnreadAll=()=>chatPeople().reduce((s,x)=>s+chatUnread(x.id),0);
const chatT=()=>chatOn()?[['chat','Chat'+(chatUnreadAll()?' ('+chatUnreadAll()+')':'')]]:[];
const chatTm=a=>new Date(a).toLocaleTimeString('en-IN',{hour:'numeric',minute:'2-digit'});
const chatDay=a=>{const d=new Date(a),t=new Date(),y=new Date(t.getFullYear(),t.getMonth(),t.getDate()-1),s=x=>x.toDateString();return s(d)===s(t)?'Today':s(d)===s(y)?'Yesterday':d.toLocaleDateString('en-IN',{day:'numeric',month:'short',year:'numeric'})};
const chatInit=n=>(String(n||'?').trim().split(/\s+/).map(w=>w[0]).slice(0,2).join('')||'?').toUpperCase();
const roleLbl=r=>r==='admin'?'Admin':r==='manager'?'Manager':'Employee';
function chatListHtml(q){q=(q||'').toLowerCase();
 const L=chatPeople().map(x=>{const m=chatMsgs(x.id);return {x:x,l:m[m.length-1],u:chatUnread(x.id)}}).filter(o=>!q||String(o.x.name||'').toLowerCase().includes(q)||String(o.x.id||'').toLowerCase().includes(q)).sort((a,b)=>(b.l?String(b.l.at):'').localeCompare(a.l?String(a.l.at):'')||String(a.x.name).localeCompare(String(b.x.name)));
 if(!L.length)return '<p class="mut" style="margin:6px 4px">'+(q?'No one found.':'There is no one you can chat with yet.')+'</p>';
 return L.map(o=>'<div class="cli'+(o.x.id===chatWith?' on':'')+'" data-a="chatOpen" data-i="'+esc(o.x.id)+'"><span class="av r_'+esc(o.x.role)+'">'+esc(chatInit(o.x.name))+'</span><span class="ci"><b>'+esc(o.x.name)+'</b><span class="mut">'+roleLbl(o.x.role)+(o.l?' &middot; '+esc((o.l.from===me.id?'You: ':'')+String(o.l.text).slice(0,34)):'')+'</span></span>'+(o.u?'<span class="ub">'+o.u+'</span>':(o.l?'<span class="mut ct">'+esc(chatTm(o.l.at))+'</span>':''))+'</div>').join('')}
function chatMsgHtml(){const m=chatMsgs(chatWith);if(!m.length)return '<p class="mut" style="margin:auto;text-align:center">No messages yet. Say hello!</p>';let last='',h='';
 m.forEach(x=>{const d=chatDay(x.at);if(d!==last){h+='<div class="dy">'+esc(d)+'</div>';last=d}h+='<div class="mb '+(x.from===me.id?'me':'th')+'">'+esc(x.text)+'<span class="tm">'+esc(chatTm(x.at))+'</span></div>'});return h}
function chatBadge(){const b=document.querySelector('[data-a="tab"][data-t="chat"]');if(b){const n=chatUnreadAll();b.textContent='Chat'+(n?' ('+n+')':'')}}
function chatPost(){const m=$('chatmsgs');if(m){m.scrollTop=m.scrollHeight;chatMark(chatWith)}chatBadge()}
function chatLive(){if(tab!=='chat'||!chatOn())return false;const l=$('chatlist');if(!l)return false;
 const q=$('chatq');l.innerHTML=chatListHtml(q?q.value:'');
 const m=$('chatmsgs');if(m){const near=m.scrollHeight-m.scrollTop-m.clientHeight<90;m.innerHTML=chatMsgHtml();if(near)m.scrollTop=m.scrollHeight;chatMark(chatWith)}
 chatBadge();return true}
function vChat(){if(!chatOn())return '<div class="card"><h2>Chat</h2><p class="mut" style="margin:0">Chat is not enabled for your company.</p></div>';
 const w=chatWith&&chatPeople().find(x=>x.id===chatWith);if(!w)chatWith='';setTimeout(chatPost,0);
 return '<div class="chat'+(chatWith?' open':'')+'"><div class="card cl"><h2>Chat</h2><input id="chatq" placeholder="Search name or ID" autocomplete="off" style="margin-bottom:8px"><div id="chatlist">'+chatListHtml('')+'</div></div>'
  +'<div class="card cv">'+(w?'<div class="chh"><button class="s cb2" data-a="chatBack" aria-label="Back">&larr;</button><span class="av r_'+esc(w.role)+'">'+esc(chatInit(w.name))+'</span><span class="ci"><b>'+esc(w.name)+'</b><span class="mut">'+roleLbl(w.role)+(w.dept?' &middot; '+esc(w.dept):'')+'</span></span></div><div id="chatmsgs" class="cm">'+chatMsgHtml()+'</div><div class="cin"><input id="chatin" maxlength="1000" placeholder="Type a message" autocomplete="off"><button data-a="chatSend">Send</button></div><div class="err" id="chaterr"></div>'
   :'<p class="mut" style="margin:40px 0;text-align:center">Choose a person to start chatting.</p>')+'</div></div>'}
const CHATOPT=[['admin','The Admin only'],['mgr','The Admin and Managers'],['all','The Admin, Managers and other Employees']];
function chatSetCard(){if(me.role!=='admin')return '';
 return '<div class="card"><h2>Chat</h2>'+(chatOn()?'<p class="mut">Choose who your employees can chat with. The Admin can always chat with everyone. Messages are private between the two people.</p><div class="row"><div><label for="ch_mode">Employees can chat with</label><select id="ch_mode">'+CHATOPT.map(o=>'<option value="'+o[0]+'"'+(chatMode()===o[0]?' selected':'')+'>'+o[1]+'</option>').join('')+'</select></div><div style="flex:0 0 auto;min-width:0"><button data-a="chatSaveMode">Save</button></div></div><div class="err" id="er12"></div>':'<p class="mut" style="margin:0">Chat is not enabled for your company. Please ask the Super Admin to enable it.</p>')+'</div>'}
"""

CHAT_ACTS = r""" chatOpen(d){chatWith=d.i;chatMark(d.i);render(1);setTimeout(()=>{const i=$('chatin');if(i&&window.innerWidth>760)i.focus()},60)},
 chatBack(){chatWith='';render(1)},
 async chatSend(){const w=chatWith&&emp(chatWith),i=$('chatin'),er=$('chaterr');if(!w||!i||!chatOn()||!chatPair(me,w))return;const t=(i.value||'').trim();if(!t)return;
  if((typeof offlineMode!=='undefined'&&offlineMode)||navigator.onLine===false){er.textContent='You are offline. Chat needs the internet.';return}
  const at=new Date().toISOString(),id='M_'+Date.now().toString(36)+'_'+Math.random().toString(36).slice(2,6),dd={kind:'msg',co:coOf(me),from:me.id,to:w.id,text:t.slice(0,1000),at:at};
  er.textContent='';i.value='';rows.chats[id]=dd;push('chats');chatLive();
  const r=await sb.from('hrms_docs').insert({coll:'chats',id:id,data:dd});
  if(r.error){delete rows.chats[id];push('chats');chatLive();const e2=$('chaterr'),i2=$('chatin');if(i2&&!i2.value)i2.value=t;if(e2)e2.textContent='Message not sent: '+r.error.message}},
 async chatSaveMode(){if(me.role!=='admin')return;const m=$('er12'),v=$('ch_mode').value;if(!['admin','mgr','all'].includes(v))return;
  try{await db.collection('chats').doc('CFG_'+me.id).set({kind:'cfg',co:me.id,mode:v,updated:new Date().toISOString(),by:me.id});note='Chat setting saved.';render(1)}catch(e){m.textContent=e.message}},
"""

CHAT_CSS = """.chat{display:grid;grid-template-columns:310px 1fr;gap:14px;align-items:start;margin-bottom:16px}.chat .card{margin:0}
.cl{padding:14px}.cli{display:flex;align-items:center;gap:10px;padding:9px 8px;border-radius:14px;cursor:pointer;border:1px solid transparent}
.cli:hover{background:var(--hov)}.cli.on{background:var(--th);border-color:var(--bd)}
.ci{flex:1;min-width:0;display:flex;flex-direction:column}.ci b{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ci .mut{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:12px}
.av{flex:none;width:40px;height:40px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;color:#fff;font-weight:800;font-size:14px;background:var(--grad)}
.av.r_admin{background:linear-gradient(135deg,#2563eb,#4f46e5)}.av.r_manager{background:linear-gradient(135deg,#0d9488,#0891b2)}.av.r_employee{background:linear-gradient(135deg,#059669,#10b981)}
.ub{flex:none;min-width:22px;height:22px;border-radius:99px;background:#ef4444;color:#fff;font-weight:800;font-size:12px;display:inline-flex;align-items:center;justify-content:center;padding:0 6px}
.ct{flex:none;font-size:11px}
.chh{display:flex;align-items:center;gap:10px;padding-bottom:10px;margin-bottom:8px;border-bottom:1px solid var(--bd)}.cb2{display:none;padding:6px 12px}
.cm{height:min(56vh,480px);overflow-y:auto;display:flex;flex-direction:column;gap:6px;padding:4px 2px}
.mb{max-width:78%;padding:8px 12px 6px;border-radius:18px;line-height:1.4;overflow-wrap:anywhere;white-space:pre-wrap}
.mb .tm{display:block;font-size:10.5px;opacity:.7;margin-top:2px;text-align:right}
.mb.me{align-self:flex-end;background:var(--grad);color:#fff;border-bottom-right-radius:6px}
.mb.th{align-self:flex-start;background:rgba(127,127,170,.16);border-bottom-left-radius:6px}
.dy{align-self:center;font-size:11.5px;color:var(--mut);background:var(--th);padding:2px 10px;border-radius:99px;margin:6px 0}
.cin{display:flex;gap:8px;margin-top:10px}.cin input{flex:1}
@media (max-width:760px){.chat{grid-template-columns:1fr}.chat.open .cl{display:none}.chat:not(.open) .cv{display:none}.cb2{display:inline-block}}
"""
SW_JS = r"""const V='hrms-__V__';
const CORE=['/','/manifest.webmanifest','/icon.png'];
const EXT=['https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js','https://cdn.jsdelivr.net/npm/jspdf@2.5.1/dist/jspdf.umd.min.js'];
self.addEventListener('install',e=>{e.waitUntil((async()=>{const c=await caches.open(V);
 for(const u of CORE){try{await c.add(u)}catch(_){}}
 for(const u of EXT){try{await c.put(u,await fetch(new Request(u,{mode:'no-cors'})))}catch(_){}}
 self.skipWaiting()})())});
self.addEventListener('activate',e=>{e.waitUntil((async()=>{for(const k of await caches.keys())if(k!==V)await caches.delete(k);await self.clients.claim()})())});
async function netFirst(req){const c=await caches.open(V);
 try{const res=await Promise.race([fetch(req),new Promise((_,j)=>setTimeout(()=>j(new Error('slow')),4000))]);if(res&&res.ok)c.put('/',res.clone());return res}
 catch(_){const m=await c.match('/');return m||Response.error()}}
async function swr(req){const c=await caches.open(V),m=await c.match(req);
 const f=fetch(req).then(res=>{if(res&&(res.ok||res.type==='opaque'))c.put(req,res.clone());return res}).catch(()=>m);
 return m||f}
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET')return;
 if(u.hostname.endsWith('supabase.co')||u.hostname.endsWith('supabase.in'))return;
 if(r.mode==='navigate'){e.respondWith(netFirst(r));return}
 if(u.origin===location.origin||u.hostname==='cdn.jsdelivr.net'||u.hostname==='fonts.googleapis.com'||u.hostname==='fonts.gstatic.com')e.respondWith(swr(r))});
"""

MANIFEST = '''{"name":"OpsSaathi Attendance","short_name":"OpsSaathi","start_url":"/","scope":"/","display":"standalone","background_color":"#f3f2ff","theme_color":"#6366f1","icons":[{"src":"/icon.png","sizes":"any","type":"image/png"}]}'''

def main():
    src, out = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'index.html')
    s = open(src, encoding='utf-8').read().replace('\r\n', '\n')
    orig = s

    def rep(old, new):
        nonlocal s
        assert s.count(old) == 1, 'Could not find (exactly once): ' + old[:80]
        s = s.replace(old, new)

    def cut(a, b, new):
        nonlocal s
        assert s.count(a) >= 1 and b in s, 'Could not find markers: ' + a[:60]
        i = s.index(a); j = s.index(b, i)
        s = s[:i] + new + s[j:]

    rep('<script>\nconst LOGO=', CDN)
    cut("(async()=>{\n  try{db=await claude.use('db')}", 'function render(f){', NEW_INIT + PAY_JS + PROF_JS + OFFLINE_JS + LET_JS + CAL_JS + REG_JS + CHAT_JS)
    cut('  if(!(ld.e&&ld.a&&ld.l&&ld.h)){R.innerHTML=', '  const SA=me.role===', NEW_GATE)
    rep("hol:vHol}[tab])();", "hol:vHol}[tab])()+pinCard();")
    rep("({day:vDay,leave:vLeave", "({day:vDayCal,leave:vLeave")
    cut(' async setup(){', " tab(d){tab=d.t", NEW_ACTS + LET_ACTS + REG_ACTS + CHAT_ACTS)
    # setup + login screens
    rep("fld('PIN (min 4 digits)','sp','password')+'</div><p><button data-a=\"setup\">Create Super Admin</button></p>",
        "fld('PIN (min 4 digits)','sp','password')+fld('Setup key','sk','password')+'</div><p><button data-a=\"setup\">Create Super Admin</button> <button class=\"s\" data-a=\"hideSetup\">Back</button></p>")
    rep("<p><button data-a=\"login\">Log in</button></p>",
        "<p><button data-a=\"login\">Log in</button> <button class=\"s\" data-a=\"showSetup\">First-time setup</button></p>")
    # server-side user management
    cut("  try{await db.collection('employees').doc(i).set({name:n,co:me.id,", " async resetPin(){",
        "  const S=readSal('ns_');if(typeof S==='string')return er(S);\n  const P=readProf('npf_');if(typeof P==='string')return er(P);\n  const L=limitOf();if(L!=null&&activeCount()>=L)return er(limitMsg(L));\n  const m=await fn({action:'createEmployee',id:i,name:n,pin:p,role:$('nr').value,managerId:$('nm').value,dept:$('nd').value.trim(),branch:$('nb').value.trim(),joined:$('nj').value||ymd(new Date())});if(m)return er(m);if(S){try{await db.collection('salary').doc(i).set(salDoc(i,S))}catch(e){await loadAll();return er('Employee created, but the salary structure was not saved: '+e.message+' Open Edit to add it.')}}if(P){er('Employee created. Saving profile and documents...');try{await storeProf(i,P)}catch(e){await loadAll();return er('Employee created, but the profile or documents were not fully saved: '+e.message+' Open Profile to try again.')}}await loadAll();['ni','nn','nd','nb','np'].concat(SALF.map(f=>'ns_'+f[0]),getStructs().reduce((t,x)=>t.concat(x.comps.map(c=>'ns_sc_'+c.id)),[]),['ns_mctc'],PROFIDS('npf_')).forEach(k=>{const el=$(k);if(el)el.value=''});er('Created '+i+'. Share the ID and PIN with the employee.'+(S?ctcNote(S):''))},\n")
    cut("  try{await db.collection('employees').doc(i).update({pin:await hash(i,p)});pinMsg=", " async tog(d){",
        "  const m=await fn({action:'resetPin',id:i,pin:p});pinMsg=m?'Could not reset: '+m:'PIN reset for '+t.name+' ('+i+').';render(1)},\n")
    cut("  try{await db.collection('employees').doc(i).set({name:n,company:c,", " editRules(d){",
        "  const mv=$('sa_m').value.trim(),mx=mv===''?null:parseInt(mv,10);if(mx!==null&&(isNaN(mx)||mx<0))return er('Employee limit must be 0 or more, or blank for no limit.');\n  const ch0=$('sa_ch').checked,rs0=($('sa_r').value||'0').trim(),rg0=rs0===''?0:parseInt(rs0,10);if(isNaN(rg0)||rg0<0||rg0>31)return er('Regularization days must be between 0 and 31.');const m=await fn({action:'createAdmin',id:i,company:c,name:n,pin:p,rules:R,maxEmployees:mx});if(m)return er(m);await loadAll();{const up={};if(rg0>0)up.regLimit=rg0;if(ch0)up.chatEnabled=true;if(Object.keys(up).length){try{await db.collection('employees').doc(i).update(up)}catch(e){}}}['sa_i','sa_c','sa_n','sa_p'].forEach(k=>$(k).value='');er('Admin '+i+' created for '+c+'.')},\n")
    cut("  try{await db.collection('employees').doc(i).update({pin:await hash(i,p)});$('sa_rp')", " hy(d){",
        "  const r=await fn({action:'resetPin',id:i,pin:p});if(r){m.textContent=r;return}$('sa_rp').value='';m.textContent='PIN reset for '+i+'.'},\n")
    # ---- new look (colours, cards, buttons, tables) ----
    cut('<style>\n:root{--bg:', '</style></head>', '<style>\n' + NEW_CSS)
    # ---- employee limit (set by Super Admin per company) ----
    rep("fld('PIN (min 4)','sa_p','text')+'</div>'+rulesForm('cr_',DEF)",
        "fld('PIN (min 4)','sa_p','text')+fld('Max active employees (blank = no limit)','sa_m','number','min=\"0\" step=\"1\"')+'</div>'+rulesForm('cr_',DEF)")
    rep("""fld('Company name','ec_n','text','value="'+esc(ed.company||'')+'"')+'</div>'""",
        """fld('Company name','ec_n','text','value="'+esc(ed.company||'')+'"')+fld('Max active employees (blank = no limit)','ec_m','number','min="0" step="1" value="'+(ed.maxEmployees==null?'':ed.maxEmployees)+'"')+'</div>'""")
    rep("tbl(['ID','Company','Admin','Status',''],ad.map(x=>'<tr><td>'+esc(x.id)+'</td><td>'+esc(x.company||'')+'</td><td>'+esc(x.name)+'</td>",
        "tbl(['ID','Company','Admin','Employee limit','Punching','Status',''],ad.map(x=>'<tr><td>'+esc(x.id)+'</td><td>'+esc(x.company||'')+'</td><td>'+esc(x.name)+'</td><td>'+(x.maxEmployees==null?'No limit':x.maxEmployees)+'</td><td>'+(x.rules&&x.rules.punchMode==='both'?'Online + offline':'Online only')+'</td>")
    rep("rulesSummary(me)+'</p></div>",
        "rulesSummary(me)+'</p><p class=\"mut\"><b>Employee limit:</b> '+limitTxt()+'</p></div>")
    rep("try{await db.collection('employees').doc(d.i).update({active:x.active===false})}catch(e){note=e.message}},",
        "if(x.active===false){const L=limitOf();if(L!=null&&activeCount()>=L){note=limitMsg(L);render(1);return}}try{await db.collection('employees').doc(d.i).update({active:x.active===false})}catch(e){note=e.message;render(1)}},")
    rep("try{await db.collection('employees').doc(editCo).update({rules:R,company:c});editCo='';render(1)}catch(e){m.textContent=e.message}},",
        "const mv=$('ec_m').value.trim(),mx=mv===''?null:parseInt(mv,10);if(mx!==null&&(isNaN(mx)||mx<0)){m.textContent='Employee limit must be 0 or more, or blank for no limit.';return}\n  try{await db.collection('employees').doc(editCo).update({rules:R,company:c,maxEmployees:mx});editCo='';render(1)}catch(e){m.textContent=e.message}},")
    # ---- attendance regularization: days per employee per month, set by the Super Admin per company ----
    rep("""fld('Max active employees (blank = no limit)','sa_m','number','min="0" step="1"')""",
        """fld('Max active employees (blank = no limit)','sa_m','number','min="0" step="1"')+fld('Regularization days per employee per month (0 = not allowed)','sa_r','number','min="0" max="31" step="1" value="0"')""")
    rep("""fld('Max active employees (blank = no limit)','ec_m','number','min="0" step="1" value="'+(ed.maxEmployees==null?'':ed.maxEmployees)+'"')""",
        """fld('Max active employees (blank = no limit)','ec_m','number','min="0" step="1" value="'+(ed.maxEmployees==null?'':ed.maxEmployees)+'"')+fld('Regularization days per employee per month (0 = not allowed)','ec_r','number','min="0" max="31" step="1" value="'+(ed.regLimit==null?0:ed.regLimit)+'"')""")
    rep("'Employee limit','Punching','Status',''","'Employee limit','Punching','Regularization / month','Status',''")
    rep("""(x.rules&&x.rules.punchMode==='both'?'Online + offline':'Online only')+'</td>""",
        """(x.rules&&x.rules.punchMode==='both'?'Online + offline':'Online only')+'</td><td>'+(x.regLimit>0?x.regLimit+' day'+(x.regLimit===1?'':'s'):'Not allowed')+'</td>""")
    rep("""\n  try{await db.collection('employees').doc(editCo).update({rules:R,company:c,maxEmployees:mx});""",
        """\n  const rgs=($('ec_r').value||'0').trim(),rgv=rgs===''?0:parseInt(rgs,10);if(isNaN(rgv)||rgv<0||rgv>31){m.textContent='Regularization days must be between 0 and 31.';return}\n  try{await db.collection('employees').doc(editCo).update({rules:R,company:c,maxEmployees:mx,regLimit:rgv,chatEnabled:!!$('ec_ch').checked});""")
    rep("""'+limitTxt()+'</p></div>""","""'+limitTxt()+'</p><p class="mut"><b>Attendance regularization:</b> '+regTxt()+'</p></div>""")
    # ---- chat: Super Admin switches it on per company, Admin chooses who employees can chat with ----
    rep("""fld('Regularization days per employee per month (0 = not allowed)','sa_r','number','min="0" max="31" step="1" value="0"')""",
        """fld('Regularization days per employee per month (0 = not allowed)','sa_r','number','min="0" max="31" step="1" value="0"')+'<div>'+chk('Enable chat for this company','sa_ch',false)+'</div>'""")
    rep("""fld('Regularization days per employee per month (0 = not allowed)','ec_r','number','min="0" max="31" step="1" value="'+(ed.regLimit==null?0:ed.regLimit)+'"')""",
        """fld('Regularization days per employee per month (0 = not allowed)','ec_r','number','min="0" max="31" step="1" value="'+(ed.regLimit==null?0:ed.regLimit)+'"')+'<div>'+chk('Enable chat for this company','ec_ch',ed.chatEnabled===true)+'</div>'""")
    rep("'Regularization / month','Status',''","'Regularization / month','Chat','Status',''")
    rep("""(x.regLimit>0?x.regLimit+' day'+(x.regLimit===1?'':'s'):'Not allowed')+'</td>""","""(x.regLimit>0?x.regLimit+' day'+(x.regLimit===1?'':'s'):'Not allowed')+'</td><td>'+(x.chatEnabled===true?'On':'Off')+'</td>""")
    # ---- profile / documents: do not wipe a half-filled form ----
    rep("if(!f&&/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)){dirty=1;return}",
        "if(!f&&(/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)||formBusy())){dirty=1;return}")
    # ---- punch access (online only / online + offline), set by the Super Admin ----
    rep("wfh:true,locReq:true};", "wfh:true,locReq:true,punchMode:'online'};")
    rep("""chk('Location required to punch',p+'locReq',R.locReq)+'</div>'}""",
        """chk('Location required to punch',p+'locReq',R.locReq)+'</div><div class="row" style="margin-top:10px"><div><label for="'+p+'pm">Punch in / punch out access</label><select id="'+p+'pm"><option value="online"'+(R.punchMode==='both'?'':' selected')+'>Online only</option><option value="both"'+(R.punchMode==='both'?' selected':'')+'>Online and offline</option></select></div></div>'}""")
    rep("R.locReq=$(p+'locReq').checked;return R}", "R.locReq=$(p+'locReq').checked;R.punchMode=$(p+'pm').value==='both'?'both':'online';return R}")
    rep("""'. Location '+(R.locReq?'required':'optional')+'.'}""", """'. Location '+(R.locReq?'required':'optional')+'. Punching: '+(R.punchMode==='both'?'online and offline':'online only')+'.'}""")
    # ---- offline punching ----
    rep("<meta charset=\"utf-8\">", "<meta charset=\"utf-8\">\n<link rel=\"manifest\" href=\"/manifest.webmanifest\">\n<meta name=\"theme-color\" content=\"#6366f1\">\n<script>if('serviceWorker' in navigator)addEventListener('load',function(){navigator.serviceWorker.register('/sw.js').catch(function(){})})</script>")
    rep("+(note?'<div class=\"err\">'+esc(note)+'</div>':'')+({day:vDay", "+syncBanner()+(note?'<div class=\"err\">'+esc(note)+'</div>':'')+({day:vDay")
    rep("try{await db.collection('attendance').doc(me.id+'_'+t).set({empId:me.id,date:t,in:new Date().toISOString(),out:'',inLoc:L})}catch(e){note=e.message}punching=false;render(1)},",
        "await punchWrite('in',t,L);punching=false;render(1)},")
    rep("try{await db.collection('attendance').doc(me.id+'_'+t).update({out:new Date().toISOString(),outLoc:L})}catch(e){note=e.message}punching=false;render(1)},",
        "await punchWrite('out',t,L);punching=false;render(1)},")
    rep("tm(x.in)+'</td><td>'+tm(x.out)+'</td>'+w+", "tm(x.in)+(x.offlineIn?' (offline)':'')+'</td><td>'+tm(x.out)+(x.offlineOut?' (offline)':'')+'</td>'+w+")
    rep("'Punch In Location','Punch Out Location']]", "'Punch In Location','Punch Out Location','Offline punch']]")
    rep("a?locTxt(a.inLoc):'',a?locTxt(a.outLoc):'']", "a?locTxt(a.inLoc):'',a?locTxt(a.outLoc):'',a&&(a.offlineIn||a.offlineOut)?'Offline punch, synced '+String(a.outSyncedAt||a.inSyncedAt||'').replace('T',' ').slice(0,16)+' UTC':'']")
    # ---- bank change approvals ----
    rep("if(isMgr())T.push(['appr','Approvals']);",
        "if(isMgr())T.push(['appr','Approvals'+(me.role==='admin'&&bankPending().length?' ('+bankPending().length+' bank)':'')]);")
    rep("appr:vAppr,", "appr:vApprAll,")
    # ---- payroll, salary structure and payslips ----
    rep("if(me.role==='admin')T.push(['emps','Employees'],['rep','Reports']);",
        "if(me.role==='admin')T.push(['emps','Employees'],['pay','Payroll'],['letters','Letters'],['rep','Reports']);\n  if(!SA&&me.role!=='admin')T.push(['slip','Payslips'],['letters','My Letters'],['prof','My Profile']);")
    rep("sa:vSA,hol:vHol}", "sa:vSA,hol:vHol,pay:vPay,slip:vSlip,prof:vMyProf,letters:vLet}")
    rep("</select></div></div><p><button data-a=\"addEmp\">Create</button></p>",
        "</select></div></div>'+salForm('ns_',null)+profForm('npf_',null)+'<p><button data-a=\"addEmp\">Create</button></p>")
    # ---- admin can edit employee details ----
    rep("""<button class="s" data-a="tog" data-i="'+esc(x.id)+'">""",
        """<button class="s" data-a="editEmp" data-i="'+esc(x.id)+'">Edit</button> <button class="s" data-a="editProf" data-i="'+esc(x.id)+'">Profile</button> <button class="s" data-a="tog" data-i="'+esc(x.id)+'">""")
    rep("""<div class="card"><h2>Create employee ID</h2>""",
        """'+chatSetCard()+editEmpCard()+profCard()+'<div class="card"><h2>Create employee ID</h2>""")
    # ---- chat: tab, page and styles (must run after the tabs are built) ----
    rep("T.push(['emps','Employees'],['pay','Payroll'],['letters','Letters'],['rep','Reports'])","T.push(['emps','Employees'],['pay','Payroll'],['letters','Letters'],['rep','Reports'],...chatT())")
    rep("T.push(['slip','Payslips'],['letters','My Letters'],['prof','My Profile'])","T.push(['slip','Payslips'],['letters','My Letters'],['prof','My Profile'],...chatT())")
    rep("pay:vPay,slip:vSlip,prof:vMyProf,letters:vLet}","pay:vPay,slip:vSlip,prof:vMyProf,letters:vLet,chat:vChat}")
    rep("@media (prefers-reduced-motion:reduce){.card{animation:none}button{transition:none}}\n","@media (prefers-reduced-motion:reduce){.card{animation:none}button{transition:none}}\n"+CHAT_CSS)
    import os, re, base64, time
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    d = os.path.dirname(os.path.abspath(out))
    open(os.path.join(d, 'sw.js'), 'w', encoding='utf-8').write(SW_JS.replace('__V__', str(int(time.time()))))
    open(os.path.join(d, 'manifest.webmanifest'), 'w', encoding='utf-8').write(MANIFEST)
    m = re.search(r"const LOGO='data:image/png;base64,([A-Za-z0-9+/=]+)'", orig)
    if m:
        open(os.path.join(d, 'icon.png'), 'wb').write(base64.b64decode(m.group(1)))
    print('OK -> ' + out)

if __name__ == '__main__':
    main()
