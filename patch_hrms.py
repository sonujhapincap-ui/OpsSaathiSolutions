#!/usr/bin/env python3
"""Usage: python3 patch_hrms.py original.html index.html
Converts the OpsSaathi HRMS page from the Claude-artifact database to Supabase.
Your logos and all other code are kept untouched."""
import sys

CDN = '<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js"></script>\n<script>\nconst LOGO='

NEW_INIT = r"""const SB_URL='https://yqxoqyexjgfesttjqjbo.supabase.co',SB_KEY='sb_publishable_Wi8UMz2YMBszf2CxYizRBQ_E9S5jugY';
const sb=supabase.createClient(SB_URL,SB_KEY,{auth:{persistSession:true,autoRefreshToken:true}});
const emailOf=i=>i.toLowerCase()+'@opssaathi.example.com',PW=p=>'ops-'+p;
const COLS=['employees','attendance','leaves','holidays'],KEY={employees:'e',attendance:'a',leaves:'l',holidays:'h'};
const SET={employees:x=>E=x,attendance:x=>A=x,leaves:x=>Lv=x,holidays:x=>H=x};
let rows={employees:{},attendance:{},leaves:{},holidays:{}},authed=false,authReady=false,showSetup=false,chan=null;
const push=n=>{SET[n](Object.keys(rows[n]).map(id=>Object.assign({id},rows[n][id])));ld[KEY[n]]=1};
async function loadAll(){for(const n of COLS){let from=0;const o={};for(;;){const r=await sb.from('hrms_docs').select('id,data').eq('coll',n).range(from,from+999);if(r.error)throw new Error(r.error.message);r.data.forEach(x=>o[x.id]=x.data);if(r.data.length<1000)break;from+=1000}rows[n]=o;push(n)}}
function listen(){if(chan)return;chan=sb.channel('hrms').on('postgres_changes',{event:'*',schema:'public',table:'hrms_docs'},p=>{const r=p.eventType==='DELETE'?p.old:p.new;if(!r||!rows[r.coll])return;if(p.eventType==='DELETE')delete rows[r.coll][r.id];else rows[r.coll][r.id]=r.data;push(r.coll);render()}).subscribe()}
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
 return '<div class="card"><h2>Edit employee: '+esc(x.name)+' ('+esc(x.id)+')</h2><div class="row">'+fld('Name','ee_n','text','value="'+esc(x.name)+'"')+fld('Department','ee_d','text','value="'+esc(x.dept||'')+'"')+fld('Branch Name','ee_b','text','list="brl" value="'+esc(x.branch||'')+'"')+fld('Joining date','ee_j','date','value="'+esc(x.joined||x.created||'')+'"')+'<div><label for="ee_r">Role</label><select id="ee_r"><option value="employee"'+(x.role==='employee'?' selected':'')+'>Employee</option><option value="manager"'+(x.role==='manager'?' selected':'')+'>Manager</option></select></div><div><label for="ee_m">Reporting manager</label><select id="ee_m"><option value="">- None (Admin approves) -</option>'+mg.map(y=>'<option value="'+esc(y.id)+'"'+(x.managerId===y.id?' selected':'')+'>'+esc(y.name)+' ('+esc(y.id)+')</option>').join('')+'</select></div></div><p class="mut">Changing the joining date changes the leave balance calculation. The employee ID cannot be changed. Use Reset PIN to change a PIN.</p><p class="row"><button data-a="saveEmp">Save changes</button><button class="s" data-a="closeEmp">Cancel</button></p><div class="err" id="er5"></div></div>'};
async function fn(body){const r=await sb.functions.invoke('hrms-admin',{body});if(r.error){let m=r.error.message;try{const j=await r.error.context.json();if(j&&j.error)m=j.error}catch(e){}return m}return r.data&&r.data.error?r.data.error:''}
async function start(id){me={id};authed=true;ld={e:0,a:0,l:0,h:0};render(1);try{await loadAll();listen()}catch(e){note='Database error: '+(e.message||e);COLS.forEach(n=>ld[KEY[n]]=1)}render(1)}
async function doLogout(){me=null;authed=false;if(chan){try{sb.removeChannel(chan)}catch(e){}chan=null}try{await sb.auth.signOut()}catch(e){}rows={employees:{},attendance:{},leaves:{},holidays:{}};E=[];A=[];Lv=[];H=[];ld={e:0,a:0,l:0,h:0}}
const pinCard=()=>'<div class="card"><h2>Change my PIN</h2><div class="row">'+fld('New PIN (min 4)','cp_p','password')+'<div><button data-a="changePin">Change</button></div></div><div class="err" id="cp_m"></div></div>';
(async()=>{
  $('root').addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(b&&!b.disabled)act[b.dataset.a](b.dataset)});
  $('root').addEventListener('focusout',()=>setTimeout(()=>{if(dirty&&!/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName))render(1)},50));
  sb.auth.onAuthStateChange(ev=>{if(ev==='SIGNED_OUT'&&authed)setTimeout(()=>doLogout().then(()=>render(1)),0)});
  try{const s=(await sb.auth.getSession()).data.session;if(s&&s.user&&s.user.email){authReady=true;await start(s.user.email.split('@')[0].toUpperCase());return}}catch(e){}
  authReady=true;render(1)
})();
"""

NEW_GATE = r"""  if(!authReady||(authed&&!(ld.e&&ld.a&&ld.l&&ld.h))){R.innerHTML='<p class="mut">Loading…</p>';return}
  if(!authed)me=null;
  if(me){const x=emp(me.id);if(!x||x.active===false){me=null;authed=false;note='Your account is inactive or not set up. Contact your Admin.';doLogout()}else me=x}
  if(!me){R.innerHTML=showSetup?setup():login();return}
"""

NEW_ACTS = r""" async setup(){const n=$('sn').value.trim(),i=$('si').value.trim().toUpperCase(),p=$('sp').value,k=$('sk').value.trim();if(!n||!i||p.length<4||!k)return er('Enter name, ID, PIN (min 4) and the setup key.');
  er('Creating...');const m=await fn({action:'bootstrap',name:n,id:i,pin:p,key:k});if(m)return er(m);showSetup=false;note='Super Admin created. Please log in.';render(1)},
 async login(){const i=$('li').value.trim().toUpperCase(),p=$('lp').value;note='';if(!i||!p)return er('Enter ID and PIN.');er('Signing in...');
  const r=await sb.auth.signInWithPassword({email:emailOf(i),password:PW(p)});if(r.error)return er('Invalid ID or PIN.');tab='day';await start(i)},
 async logout(){await doLogout();render(1)},
 showSetup(){showSetup=true;note='';render(1)},
 hideSetup(){showSetup=false;render(1)},
 async changePin(){const p=$('cp_p').value,m=$('cp_m');if(p.length<4){m.textContent='PIN must be at least 4 characters.';return}const r=await sb.auth.updateUser({password:PW(p)});m.textContent=r.error?r.error.message:'PIN changed.';if(!r.error)$('cp_p').value=''},
 editEmp(d){editEmpId=d.i;render(1)},
 closeEmp(){editEmpId='';render(1)},
 async saveEmp(){const x=emp(editEmpId),m=$('er5');if(me.role!=='admin'||!x||x.role==='admin'||x.role==='superadmin'||coOf(x)!==me.id)return;
  const n=$('ee_n').value.trim(),r=$('ee_r').value,mg=$('ee_m').value,j=$('ee_j').value;
  if(!n){m.textContent='Name is required.';return}
  if(!j){m.textContent='Joining date is required.';return}
  if(!['employee','manager'].includes(r))return;
  if(mg===x.id){m.textContent='A person cannot report to themselves.';return}
  if(x.role==='manager'&&r==='employee'&&E.some(y=>y.managerId===x.id&&y.active!==false)){m.textContent='This manager still has people reporting to them. Change their reporting manager first.';return}
  m.textContent='Saving...';
  try{await db.collection('employees').doc(x.id).update({name:n,dept:$('ee_d').value.trim(),branch:$('ee_b').value.trim(),joined:j,role:r,managerId:mg});editEmpId='';render(1)}catch(e){m.textContent=e.message}},
"""

def main():
    src, out = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'index.html')
    s = open(src, encoding='utf-8').read().replace('\r\n', '\n')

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
    cut("(async()=>{\n  try{db=await claude.use('db')}", 'function render(f){', NEW_INIT)
    cut('  if(!(ld.e&&ld.a&&ld.l&&ld.h)){R.innerHTML=', '  const SA=me.role===', NEW_GATE)
    rep("hol:vHol}[tab])();", "hol:vHol}[tab])()+pinCard();")
    cut(' async setup(){', " tab(d){tab=d.t", NEW_ACTS)
    # setup + login screens
    rep("fld('PIN (min 4 digits)','sp','password')+'</div><p><button data-a=\"setup\">Create Super Admin</button></p>",
        "fld('PIN (min 4 digits)','sp','password')+fld('Setup key','sk','password')+'</div><p><button data-a=\"setup\">Create Super Admin</button> <button class=\"s\" data-a=\"hideSetup\">Back</button></p>")
    rep("<p><button data-a=\"login\">Log in</button></p>",
        "<p><button data-a=\"login\">Log in</button> <button class=\"s\" data-a=\"showSetup\">First-time setup</button></p>")
    # server-side user management
    cut("  try{await db.collection('employees').doc(i).set({name:n,co:me.id,", " async resetPin(){",
        "  const L=limitOf();if(L!=null&&activeCount()>=L)return er(limitMsg(L));\n  const m=await fn({action:'createEmployee',id:i,name:n,pin:p,role:$('nr').value,managerId:$('nm').value,dept:$('nd').value.trim(),branch:$('nb').value.trim(),joined:$('nj').value||ymd(new Date())});if(m)return er(m);await loadAll();['ni','nn','nd','nb','np'].forEach(k=>$(k).value='');er('Created '+i+'. Share the ID and PIN with the employee.')},\n")
    cut("  try{await db.collection('employees').doc(i).update({pin:await hash(i,p)});pinMsg=", " async tog(d){",
        "  const m=await fn({action:'resetPin',id:i,pin:p});pinMsg=m?'Could not reset: '+m:'PIN reset for '+t.name+' ('+i+').';render(1)},\n")
    cut("  try{await db.collection('employees').doc(i).set({name:n,company:c,", " editRules(d){",
        "  const mv=$('sa_m').value.trim(),mx=mv===''?null:parseInt(mv,10);if(mx!==null&&(isNaN(mx)||mx<0))return er('Employee limit must be 0 or more, or blank for no limit.');\n  const m=await fn({action:'createAdmin',id:i,company:c,name:n,pin:p,rules:R,maxEmployees:mx});if(m)return er(m);await loadAll();['sa_i','sa_c','sa_n','sa_p'].forEach(k=>$(k).value='');er('Admin '+i+' created for '+c+'.')},\n")
    cut("  try{await db.collection('employees').doc(i).update({pin:await hash(i,p)});$('sa_rp')", " hy(d){",
        "  const r=await fn({action:'resetPin',id:i,pin:p});if(r){m.textContent=r;return}$('sa_rp').value='';m.textContent='PIN reset for '+i+'.'},\n")
    # ---- employee limit (set by Super Admin per company) ----
    rep("fld('PIN (min 4)','sa_p','text')+'</div>'+rulesForm('cr_',DEF)",
        "fld('PIN (min 4)','sa_p','text')+fld('Max active employees (blank = no limit)','sa_m','number','min=\"0\" step=\"1\"')+'</div>'+rulesForm('cr_',DEF)")
    rep("""fld('Company name','ec_n','text','value="'+esc(ed.company||'')+'"')+'</div>'""",
        """fld('Company name','ec_n','text','value="'+esc(ed.company||'')+'"')+fld('Max active employees (blank = no limit)','ec_m','number','min="0" step="1" value="'+(ed.maxEmployees==null?'':ed.maxEmployees)+'"')+'</div>'""")
    rep("tbl(['ID','Company','Admin','Status',''],ad.map(x=>'<tr><td>'+esc(x.id)+'</td><td>'+esc(x.company||'')+'</td><td>'+esc(x.name)+'</td>",
        "tbl(['ID','Company','Admin','Employee limit','Status',''],ad.map(x=>'<tr><td>'+esc(x.id)+'</td><td>'+esc(x.company||'')+'</td><td>'+esc(x.name)+'</td><td>'+(x.maxEmployees==null?'No limit':x.maxEmployees)+'</td>")
    rep("rulesSummary(me)+'</p></div>",
        "rulesSummary(me)+'</p><p class=\"mut\"><b>Employee limit:</b> '+limitTxt()+'</p></div>")
    rep("try{await db.collection('employees').doc(d.i).update({active:x.active===false})}catch(e){note=e.message}},",
        "if(x.active===false){const L=limitOf();if(L!=null&&activeCount()>=L){note=limitMsg(L);render(1);return}}try{await db.collection('employees').doc(d.i).update({active:x.active===false})}catch(e){note=e.message;render(1)}},")
    rep("try{await db.collection('employees').doc(editCo).update({rules:R,company:c});editCo='';render(1)}catch(e){m.textContent=e.message}},",
        "const mv=$('ec_m').value.trim(),mx=mv===''?null:parseInt(mv,10);if(mx!==null&&(isNaN(mx)||mx<0)){m.textContent='Employee limit must be 0 or more, or blank for no limit.';return}\n  try{await db.collection('employees').doc(editCo).update({rules:R,company:c,maxEmployees:mx});editCo='';render(1)}catch(e){m.textContent=e.message}},")
    # ---- admin can edit employee details ----
    rep("""<button class="s" data-a="tog" data-i="'+esc(x.id)+'">""",
        """<button class="s" data-a="editEmp" data-i="'+esc(x.id)+'">Edit</button> <button class="s" data-a="tog" data-i="'+esc(x.id)+'">""")
    rep("""<div class="card"><h2>Create employee ID</h2>""",
        """'+editEmpCard()+'<div class="card"><h2>Create employee ID</h2>""")
    open(out, 'w', encoding='utf-8').write(s)
    print('OK -> ' + out)

if __name__ == '__main__':
    main()
