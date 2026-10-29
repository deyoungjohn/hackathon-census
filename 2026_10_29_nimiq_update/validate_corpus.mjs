import fs from 'node:fs';
import path from 'node:path';
const root = path.dirname(new URL(import.meta.url).pathname);
const read = (name) => fs.readFileSync(path.join(root,name),'utf8').trim().split('\n').filter(Boolean).map(JSON.parse);
const hackathons = read('hackathons.jsonl');
const projects = read('projects.jsonl');
const fieldMap = JSON.parse(fs.readFileSync(path.join(root,'field_map.json'),'utf8'));
const hSchema = JSON.parse(fs.readFileSync(path.join(root,'hackathon.schema.json'),'utf8'));
const pSchema = JSON.parse(fs.readFileSync(path.join(root,'project.schema.json'),'utf8'));
const prizeExceptions = new Map(JSON.parse(fs.readFileSync(path.join(root,'prize_filter_exceptions.json'),'utf8')).map(e=>[e.hackathon_id,e]));
const errors = [];
const assert = (condition,message) => { if(!condition) errors.push(message); };
const countBy = (rows,key) => rows.reduce((m,r)=>m.set(r[key],(m.get(r[key])||0)+1),new Map());
const hCounts = countBy(hackathons,'hackathon_id');
const pCounts = countBy(projects,'project_id');
for (const [id,n] of hCounts) assert(n===1,`duplicate hackathon_id ${id}`);
for (const [id,n] of pCounts) assert(n===1,`duplicate project_id ${id}`);
for (const h of hackathons) {
  assert(h.status==='completed',`${h.hackathon_id} not completed`);
  assert(Boolean(h.results_date),`${h.hackathon_id} lacks results_date`);
  const bandValue = h.cash_prize_pool_usd ?? h.prize_pool_usd;
  const exception = prizeExceptions.get(h.hackathon_id);
  const waived = exception?.waive_prize_filter === true && Boolean(exception.authorization) && Boolean(exception.authorized_at);
  if (waived) {
    assert(h.prize_review_band===exception.assigned_review_band,`${h.hackathon_id} differs from authorized review category`);
    assert(/user.*(exception|admission|override)/i.test(h.notes || ''),`${h.hackathon_id} lacks a documented user exception`);
  } else {
    assert(bandValue>=1000 && bandValue<=100000,`${h.hackathon_id} outside prize band`);
    if (bandValue>50000) assert(/extended.review/i.test(h.notes || ''),`${h.hackathon_id} lacks an extended-review note`);
  }
  assert(new Set(h.winner_project_ids).size===h.winner_project_ids.length,`${h.hackathon_id} repeats a project ID`);
  assert(h.winner_count===h.winner_project_ids.length,`${h.hackathon_id} winner_count mismatch`);
  assert(Array.isArray(h.source_urls) && h.source_urls.length>0,`${h.hackathon_id} lacks sources`);
  for (const id of h.winner_project_ids) {
    assert(pCounts.get(id)===1,`${h.hackathon_id} winner ${id} does not resolve exactly once`);
    const p=projects.find((row)=>row.project_id===id);
    assert(p?.hackathon_id===h.hackathon_id,`${id} reverse hackathon link mismatch`);
  }
}
for (const p of projects) {
  assert(hCounts.get(p.hackathon_id)===1,`${p.project_id} has orphan hackathon_id`);
  const h=hackathons.find((row)=>row.hackathon_id===p.hackathon_id);
  assert(h?.winner_project_ids.includes(p.project_id),`${p.project_id} missing from parent winner_project_ids`);
  assert(Array.isArray(p.source_urls) && p.source_urls.length>0,`${p.project_id} lacks sources`);
  assert(typeof p.commits_before_hackathon_start==='boolean',`${p.project_id} commit-before-start must be a checkbox boolean`);
}
for (const [kind,rows,schema] of [['hackathons',hackathons,hSchema],['projects',projects,pSchema]]) {
  const keys=Object.keys(rows[0]);
  assert(JSON.stringify(keys)===JSON.stringify(schema.required),`${kind} schema order/required mismatch`);
  assert(keys.every((key)=>fieldMap[kind][key]),`${kind} has unmapped Notion field`);
  assert(Object.keys(fieldMap[kind]).every((key)=>keys.includes(key)),`${kind} map contains noncanonical field`);
}
for (const banned of ['format','min_team_size','winning_project_ratio','tracks_per_100_submissions','prize_slots_per_submission','source_code_footprint','winner','finalist','public_commit_count','git_history_url','git_history_status','first_public_commit_date','last_public_commit_date','preexisting_evidence','live_demo']) {
  assert(!Object.hasOwn(hackathons[0],banned) && !Object.hasOwn(projects[0],banned),`banned field present: ${banned}`);
}
if (errors.length) { console.error(errors.join('\n')); process.exit(1); }
console.log(JSON.stringify({status:'PASS',hackathons:hackathons.length,projects:projects.length,linked_winner_ids:hackathons.reduce((n,h)=>n+h.winner_project_ids.length,0),verified_pre_event_commits:projects.filter((p)=>p.commits_before_hackathon_start).length,hackathon_fields:Object.keys(hackathons[0]).length,project_fields:Object.keys(projects[0]).length}));

// Akindo is a separate corpus by explicit user instruction, 2026-10-19.
for (const f of ["hackathons.jsonl","projects.jsonl"]) {const rows=JSON.parse("["+fs.readFileSync(new URL(f,import.meta.url),"utf8").trim().split("\n").join(",")+"]");if(rows.some(r=>r.hackathon_id?.startsWith("akindo:")||r.platform==="AKINDO"))throw new Error("Akindo belongs in the separate study package");}
