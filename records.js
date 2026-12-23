"use strict";
// Shows one evidence record. Every status is text copied from the record file, which tools/build_record.py builds from pinned
// commits. A record that fails any test below is unreadable, and then no status is shown.
const RECORD_STATES=["ACCEPTED (scope-qualified)","AWAITING INDEPENDENT ACCEPTANCE","PARTIAL — AWAITING INDEPENDENT ACCEPTANCE","DEVELOPER RESULT","WITHDRAWN"];
const RECORD_OUTCOMES=["PASS","FAIL","DEVIATION","UNSUPPORTED","TIMEOUT","INCONCLUSIVE","BLOCKED","INCOMPLETE","NOT_RUN"];
const RECORD_KINDS={independent:"Independent replay on a separate machine",developer:"Developer run"};

function readRecord(r){
 const fail=()=>{throw Error("unreadable");};
 const keys=(o,names)=>{if(!o||typeof o!=="object"||Array.isArray(o)||Object.keys(o).sort().join()!==[...names].sort().join())fail();};
 const text=(...v)=>{for(const s of v)if(typeof s!=="string"||!s.trim()||s.length>2000)fail();};
 const hex=(s,n)=>{if(typeof s!=="string"||s.length!==n||!/^[0-9a-f]+$/.test(s))fail();};
 const link=s=>{if(typeof s!=="string"||!/^https:\/\/github\.com\/thinkthoughts\/[A-Za-z0-9._\/-]+$/.test(s)||s.includes(".."))fail();};
 const list=a=>{if(!Array.isArray(a)||!a.length||a.length>500)fail();};
 keys(r,["format","id","title","claim","scope","expected_rejections","credit","text_origin","acceptance","run","identity","links"]);
 if(r.format!=="sister-record/1")fail();
 text(r.id,r.title,r.claim,r.expected_rejections,r.credit,r.text_origin);list(r.scope);text(...r.scope);
 keys(r.acceptance,["state","by","source"]);text(r.acceptance.by);link(r.acceptance.source);
 keys(r.run,["result","kind","operator","date","checks"]);text(r.run.operator);list(r.run.checks);
 for(const c of r.run.checks){keys(c,["id","outcome","text"]);text(c.id,c.text);if(!RECORD_OUTCOMES.includes(c.outcome))fail();}
 if(!RECORD_STATES.includes(r.acceptance.state)||!RECORD_OUTCOMES.includes(r.run.result)||!Object.hasOwn(RECORD_KINDS,r.run.kind)||!/^\d{4}-\d{2}-\d{2}$/.test(r.run.date))fail();
 if(r.acceptance.state.startsWith("ACCEPTED")&&r.run.kind!=="independent")fail();
 keys(r.identity,["candidate","publication","archive_sha256","manifest_sha256","sealed_files"]);
 hex(r.identity.candidate,40);hex(r.identity.publication,40);hex(r.identity.archive_sha256,64);hex(r.identity.manifest_sha256,64);
 if(!Number.isInteger(r.identity.sealed_files)||r.identity.sealed_files<1)fail();
 keys(r.links,["publication","replay"]);link(r.links.publication);link(r.links.replay);
 return r;
}

async function fetchRecord(){
 const get=async f=>{const a=await fetch("records/"+f,{credentials:"omit",cache:"no-cache"});if(!a.ok)throw Error("unreadable");return a.arrayBuffer();};
 const parse=b=>JSON.parse(new TextDecoder("utf-8",{fatal:true}).decode(b));
 const index=parse(await get("index.json")),row=index.records[0];
 if(index.format!=="sister-records/1"||index.records.length!==1||!/^[a-z0-9-]+\.json$/.test(row.file))throw Error("unreadable");
 const bytes=await get(row.file);
 const digest=[...new Uint8Array(await crypto.subtle.digest("SHA-256",bytes))].map(b=>b.toString(16).padStart(2,"0")).join("");
 if(digest!==row.sha256)throw Error("unreadable");
 return readRecord(parse(bytes));
}

function drawRecord(r){
 const el=(tag,content,cls)=>{const e=document.createElement(tag);if(cls)e.className=cls;for(const c of [content].flat())e.append(c);return e;};
 const a=(href,label)=>{const e=el("a",label);e.href=href;e.target="_blank";e.rel="noopener noreferrer";return e;};
 const items=v=>el("ul",v.map(s=>el("li",s)));
 const others=r.run.checks.filter(c=>c.outcome!=="PASS"),passed=r.run.checks.length-others.length;
 const count=`${passed} of ${r.run.checks.length} checks PASS`;
 const result=others.length?[el("p",`${r.run.result} · ${count}. The others:`),items(others.map(c=>`${c.id}: ${c.outcome}. ${c.text}`))]:`${r.run.result} · ${count}`;
 const facts=[["Result",result],["Run",`${RECORD_KINDS[r.run.kind]}, ${r.run.date}, by ${r.run.operator}`],["Claim",r.claim],["Scope and limits",items(r.scope)],["Expected rejections",r.expected_rejections],
  ["Acceptance recorded",[`by ${r.acceptance.by}, `,a(r.acceptance.source,"in the Priority Register")]],
  ["Candidate commit",el("span",r.identity.candidate,"code")],["Publication commit",el("span",r.identity.publication,"code")],
  ["Archive SHA-256",el("span",r.identity.archive_sha256,"code")],[`Manifest SHA-256`,[el("span",r.identity.manifest_sha256,"code"),` (${r.identity.sealed_files} sealed files)`]],
  ["Sources",[a(r.links.publication,"Published evidence")," · ",a(r.links.replay,"Run it yourself")]],["Credit",r.credit],["About this text",r.text_origin]];
 const dl=el("dl",facts.map(([k,v])=>el("div",[el("dt",k),el("dd",v)])));
 const all=el("details",[el("summary",`All ${r.run.checks.length} checks`),items(r.run.checks.map(c=>`${c.id}: ${c.outcome}. ${c.text}`))]);
 return el("article",[el("p",r.id,"muted"),el("h2",r.title),el("p",r.acceptance.state,"state"),el("p","Recorded result. This page ran no checker."),dl,all],"panel card");
}

async function showRecord(place){
 if(place.dataset.shown==="yes")return;
 try{const card=drawRecord(await fetchRecord());place.replaceChildren(card);place.dataset.shown="yes";}
 catch{const p=document.createElement("p");p.className="panel";p.textContent="The record could not be read, so no status is shown.";place.replaceChildren(p);}
}
