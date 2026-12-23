"use strict";
const $=id=>document.getElementById(id), key="sister.workspace.preview.v1";
let data=null;
try{const saved=JSON.parse(localStorage.getItem(key));if(saved&&typeof saved.id==="string"&&Array.isArray(saved.rows)&&saved.admission)data=saved;}catch{}
let initialId=data?.id || (typeof crypto.randomUUID==="function"?crypto.randomUUID():null);
$("entryId").textContent=initialId||"Secure browser context required";
const views={"Workspaces":"", "Prove":"Mathematical expressions and proof discovery.", "Audit":"Proof replay, assumptions and evidence boundaries.", "Compare":"Specified correspondence and computational comparisons.", "Evidence":"", "Reading points":"Reading and writing practice.", "System":"Local software and verification backends."};
function save(){try{localStorage.setItem(key,JSON.stringify(data));$("status").textContent=$("entryStatus").textContent="";}catch{$("status").textContent=$("entryStatus").textContent="Browser storage unavailable; changes last only for this session.";}}
function selection(){return {fiction:$("fiction").checked,nonfiction:$("nonfiction").checked};}
let resolving=false;
function sync(){ $("enter").disabled=resolving||!initialId||(!$("fiction").checked&&!$("nonfiction").checked); }
$("fiction").addEventListener("change",sync);
$("vague").addEventListener("change",()=>{$("nonfiction").checked=$("vague").checked;sync();});
$("nonfiction").addEventListener("change",()=>{$("vague").checked=$("nonfiction").checked;sync();});
function render(){if(!data)return;$("workspaceName").textContent=data.name;$("workspaceId").textContent=data.id;$("didDisplay").textContent=data.did?((data.handle?"@"+data.handle+" · ":"")+data.did+" · Ownership not authenticated"):"";$("constraint").textContent=[data.admission.fiction&&"Fiction",data.admission.nonfiction&&"Vague",data.admission.nonfiction&&"Nonfiction"].filter(Boolean).join(" · ");$("sourceDisplay").textContent=data.source||"";$("rows").replaceChildren();for(const r of data.rows){const tr=document.createElement("tr");for(const v of [r.name,r.spec,"Draft","—"]){const td=document.createElement("td");td.textContent=v;tr.append(td);}$("rows").append(tr);}if(!data.rows.length){const tr=document.createElement("tr"),td=document.createElement("td");td.colSpan=4;td.textContent="No reading points yet.";td.className="muted";tr.append(td);$("rows").append(tr);}}
function showView(v){$("workspace").hidden=v!=="Workspaces";$("evidence").hidden=v!=="Evidence";$("other").hidden=v==="Workspaces"||v==="Evidence";if(v==="Evidence")showRecord($("record"));$("viewTitle").textContent=v;$("viewDescription").textContent=views[v];for(const b of $("nav").children){if(b.textContent===v)b.setAttribute("aria-current","page");else b.removeAttribute("aria-current");}}
for(const v of Object.keys(views)){const b=document.createElement("button");b.type="button";b.textContent=v;b.addEventListener("click",()=>{const to=v==="Evidence"?"#evidence":"#workspace";if(location.hash!==to)history.pushState(null,"",to);showView(v);});$("nav").append(b);}
function route(){const reading=location.hash==="#evidence",open=reading||location.hash==="#workspace"&&data;$("entrance").hidden=!!open;$("studio").hidden=!open;$("nav").hidden=!data;$("clearLine").hidden=!data;if(open){render();showView(reading?"Evidence":"Workspaces");}else if(data){$("entryName").value=data.name==="Your Workspace"?"":data.name;$("entryDid").value=data.handle?"@"+data.handle:data.did||"";$("fiction").checked=data.admission.fiction;$("vague").checked=$("nonfiction").checked=data.admission.nonfiction;sync();}}
async function resolveIdentity(value){
 const raw=value.trim();
 if(!raw)return {did:"",handle:""};
 if(/^did:[a-z0-9]+:[A-Za-z0-9._:%-]+$/.test(raw))return {did:raw,handle:""};
 const handle=raw.replace(/^@/,"").toLowerCase();
 if(!/^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z](?:[a-z0-9-]{0,61}[a-z0-9])?$/.test(handle)||handle.length>253)throw Error("Enter a valid handle or DID.");
 const endpoint=new URL("https://public.api.bsky.app/xrpc/com.atproto.identity.resolveHandle");
 endpoint.searchParams.set("handle",handle);
 const controller=new AbortController(), timer=setTimeout(()=>controller.abort(),10000);
 try{
 const response=await fetch(endpoint,{signal:controller.signal,credentials:"omit",referrerPolicy:"no-referrer"});
 if(!response.ok)throw Error("Handle could not be resolved. Check it or enter a DID.");
 const result=await response.json();
 if(typeof result.did!=="string"||!/^did:[a-z0-9]+:[A-Za-z0-9._:%-]+$/.test(result.did))throw Error("Invalid resolution response.");
 return {did:result.did,handle};
 }finally{clearTimeout(timer);}
}
$("entryForm").addEventListener("submit",async e=>{
 e.preventDefault();if(resolving||!initialId)return;
 const a=selection();if(!a.fiction&&!a.nonfiction)return;
 const name=$("entryName").value.trim()||"Your Workspace";
 const raw=$("entryDid").value;
 resolving=true;sync();$("entryStatus").textContent=raw.trim()?"Resolving identity…":"";
 try{
 const identity=await resolveIdentity(raw);
 if($("entryDid").value!==raw||$("entryName").value.trim()!==(name==="Your Workspace"?"":name)&&$("entryName").value.trim()!==name||JSON.stringify(selection())!==JSON.stringify(a))throw Error("Specification changed; submit again.");
 if(!data)data={id:initialId,name:"Your Workspace",source:"",rows:[],admission:a};
 data.admission=a;data.name=name;data.did=identity.did;data.handle=identity.handle;
 save();location.hash="workspace";route();
 }catch(err){$("entryStatus").textContent=err.name==="AbortError"?"Identity lookup timed out. Try again or enter a DID.":err.message||"Identity lookup failed.";}
 finally{resolving=false;sync();}
});
$("customize").addEventListener("click",()=>{const open=$("customForm").hidden;$("customForm").hidden=!open;$("customize").setAttribute("aria-expanded",String(open));if(open){$("name").value=data.name;$("source").value=data.source||"";$("name").focus();}});
function closeCustom(){$("customForm").hidden=true;$("customize").setAttribute("aria-expanded","false");}
$("cancelCustom").addEventListener("click",closeCustom);
$("customForm").addEventListener("submit",e=>{e.preventDefault();if(!$("name").value.trim())return;data.name=$("name").value.trim();data.source=$("source").value.trim();save();render();closeCustom();});
$("add").addEventListener("click",()=>{$("addForm").hidden=false;$("rowName").focus();});
$("cancelAdd").addEventListener("click",()=>{$("addForm").hidden=true;});
$("addForm").addEventListener("submit",e=>{e.preventDefault();const name=$("rowName").value.trim(),spec=$("rowSpec").value.trim();if(!name||!spec)return;data.rows.push({id:crypto.randomUUID(),name,spec});save();render();e.target.reset();e.target.hidden=true;});
$("back").addEventListener("click",()=>showView("Workspaces"));
$("clear").addEventListener("click",()=>{
 try{localStorage.removeItem(key);}catch{$("entryStatus").textContent="Browser storage unavailable; clear this site's data in the browser settings.";return;}
 data=null;$("entryForm").reset();initialId=typeof crypto.randomUUID==="function"?crypto.randomUUID():null;$("entryId").textContent=initialId||"Secure browser context required";
 route();sync();$("entryStatus").textContent="Stored data cleared.";$("entryName").focus();
});
window.addEventListener("hashchange",route);window.addEventListener("popstate",route);sync();route();
