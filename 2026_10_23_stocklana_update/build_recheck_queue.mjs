import fs from 'node:fs';
const root=new URL('.',import.meta.url);
const read=n=>fs.readFileSync(new URL(n,root),'utf8').trim().split('\n').filter(Boolean).map(JSON.parse);
const audits=fs.readdirSync(root).filter(n=>/^discovery_candidates_.*\.jsonl$/.test(n)).sort();
const files=[...audits,'discovery_exclusions.jsonl','excluded_candidates.jsonl','deferred_candidates.jsonl'];
const records=new Map();
for(const file of files)for(const row of read(file)){
 const candidate=row.candidate?.trim();if(!candidate)continue;
 const key=candidate.toLocaleLowerCase('en').replace(/\s+/g,' ');
 const state=row.decision??row.exclusion_type??'excluded_other';
 if(state==='included')continue;
 let record=records.get(key);
 if(!record){record={candidate,period:row.period??null,decision:state,reason:row.reason??'',source_urls:[],audit_files:[],decision_history:[],priority:null,recheck_trigger:null,last_checked_at:(row.period?.match(/checked (\d{4}-\d{2}-\d{2})/)?.[1]??'2026-09-23')};records.set(key,record);}
 if(row.period&&!record.period)record.period=row.period;
 record.decision=state;record.reason=row.reason??record.reason;
 if(row.period?.match(/checked (\d{4}-\d{2}-\d{2})/))record.last_checked_at=row.period.match(/checked (\d{4}-\d{2}-\d{2})/)[1];
 for(const u of [...(row.source_urls??[]),row.url].filter(Boolean))if(!record.source_urls.includes(u))record.source_urls.push(u);
 if(!record.audit_files.includes(file))record.audit_files.push(file);
 if(!record.decision_history.includes(state))record.decision_history.push(state);
}
const canonical=read('hackathons.jsonl');
// Dated rechecks supersede older discovery/deferred files, including promotion.
const rechecks=fs.readdirSync(root).filter(n=>/^discovery_recheck_\d{4}_\d{2}_\d{2}\.jsonl$/.test(n)).sort();
for(const file of rechecks)for(const row of read(file)){
 const key=row.candidate.trim().toLocaleLowerCase('en').replace(/\s+/g,' ');
 if(row.decision==='included'){records.delete(key);continue;}
 let r=records.get(key);
 if(!r){r={candidate:row.candidate,period:row.period,decision_history:[],source_urls:[],audit_files:[]};records.set(key,r);}
 r.decision=row.decision;r.reason=row.reason;r.last_checked_at=file.match(/(\d{4})_(\d{2})_(\d{2})/).slice(1).join('-');
 r.source_urls=[...new Set([...r.source_urls,...row.source_urls])];
 if(!r.audit_files.includes(file))r.audit_files.push(file);
 if(!r.decision_history.includes(row.decision))r.decision_history.push(row.decision);
}
for(const [key,record] of records)if(canonical.some(h=>h.name.toLocaleLowerCase('en')===key))records.delete(key);
for(const record of records.values()){
 const prize=/above|exceed|\$1[0-9]{2},?000|\$200,?000|\$250,?000|\$150,?000|prize.band|upper ceiling/i.test(record.reason);
 record.high_prize_cutoff=Boolean(/excluded/.test(record.decision)&&(/above.*100,?000|exceed.*100,?000|\$150,?000|\$200,?000|\$250,?000|above.*upper|exceed.*upper|above.*ceiling/i.test(record.reason)));
 record.priority=prize?'high_prize_review':record.decision==='deferred'?'winner_or_eligibility_followup':'policy_recheck';
 record.recheck_trigger=prize?'Re-evaluate the verified cash-equivalent component, sponsor bounty distribution, participation mix and upper price ceiling when filters are revisited.':record.decision==='deferred'?'Recheck event conclusion, public announcement, complete distinct rewarded-project roster and unresolved eligibility/prize evidence.':'Revisit if the underlying exclusion rule or newly published event evidence changes.';
}
const priorityOrder={high_prize_review:0,winner_or_eligibility_followup:1,policy_recheck:2};
const out=[...records.values()].sort((a,b)=>priorityOrder[a.priority]-priorityOrder[b.priority]||a.candidate.localeCompare(b.candidate));
fs.writeFileSync(new URL('recheck_queue.jsonl',root),out.map(JSON.stringify).join('\n')+'\n');
console.log(JSON.stringify({total:out.length,prize_review:out.filter(r=>r.priority==='high_prize_review').length,high_prize_cutoff:out.filter(r=>r.high_prize_cutoff).length,deferred:out.filter(r=>r.decision==='deferred').length,excluded:out.filter(r=>r.decision.startsWith('excluded')).length}));
