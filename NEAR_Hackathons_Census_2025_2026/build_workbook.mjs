import fs from 'node:fs';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const r=new URL('.',import.meta.url);const read=n=>fs.readFileSync(new URL(n,r),'utf8').trim().split('\n').filter(Boolean).map(JSON.parse);
const wb=Workbook.create();const col=i=>{let s='';for(i++;i;i=Math.floor((i-1)/26))s=String.fromCharCode(65+(i-1)%26)+s;return s;};
const summary=wb.worksheets.add('Summary');summary.showGridLines=false;
summary.getRange('A2').values=[['NEAR Hackathon Archive 2025–2026']];summary.getRange('A2').format.font={name:'Arial',size:14,bold:true};
summary.getRange('A4:C9').values=[['Collection','Award units','Rewarded submissions'],['2026 software (also in main)',1,13],['2025 software allocations',2,28],['Archive total',3,41],['Main census after update',78,432],['Unresolved/upcoming candidates',4,null]];
summary.getRange('A4:C4').format={fill:'#17365D',font:{color:'#FFFFFF',bold:true},horizontalAlignment:'center'};summary.getRange('A:A').format.columnWidth=43;summary.getRange('B:C').format.columnWidth=24;summary.getRange('A12').values=[['The Useful Agents sponsor roster and Coinbase award amounts remain unresolved.']];summary.getRange('A13').values=[['Videos unviewed. Software submissions only. Content entries removed.']];
for(const [name,file] of [['Hackathons','hackathons.jsonl'],['Projects','projects.jsonl'],['Awards','awards.jsonl'],['Discovery','event_inventory.jsonl']]){
 const rows=read(file),keys=[...new Set(rows.flatMap(Object.keys))],sh=wb.worksheets.add(name);sh.showGridLines=false;
 const val=(k,v)=>v==null?'':Array.isArray(v)?v.join(' | '):((k.endsWith('_date')||k==='retrieved_at'||k==='checked_on'||k==='submission_deadline')&&/^\d{4}-\d{2}-\d{2}$/.test(v)?new Date(v+'T00:00:00Z'):v);
 sh.getRange(`A1:${col(keys.length-1)}${rows.length+1}`).values=[keys,...rows.map(x=>keys.map(k=>val(k,x[k])))];
 sh.getRange(`A1:${col(keys.length-1)}1`).format={fill:'#17365D',font:{name:'Arial',bold:true,color:'#FFFFFF'},wrapText:true,horizontalAlignment:'center'};
 sh.getRange(`A1:${col(keys.length-1)}${rows.length+1}`).format.verticalAlignment='top';sh.freezePanes.freezeRows(1);
 keys.forEach((k,i)=>{const c=col(i),range=sh.getRange(`${c}:${c}`);range.format.columnWidth=/_id$/.test(k)?48:['project','name','candidate','track','placement'].includes(k)?34:/note|source|solution|reason|criteria|url/.test(k)?100:22;if(/date$|deadline$|retrieved_at|checked_on/.test(k))sh.getRange(`${c}2:${c}${rows.length+1}`).format.numberFormat='yyyy-mm-dd';});
 sh.getRange(`A1:${col(keys.length-1)}${rows.length+1}`).format.wrapText=true;sh.getRange(`A1:${col(keys.length-1)}${rows.length+1}`).format.autofitRows();
 console.log((await wb.inspect({kind:'table',range:`${name}!A1:F3`,tableMaxRows:3,tableMaxCols:6,maxChars:800})).ndjson);
}
wb.recalculate();console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#NUM!|#SPILL!',options:{useRegex:true,maxResults:10},maxChars:1000})).ndjson);
fs.mkdirSync(new URL('previews/',r),{recursive:true});
for(const [sheet,range] of [['Summary','A2:C13'],['Hackathons','A1:F6'],['Projects','A1:F5'],['Awards','A1:G5'],['Discovery','A1:E5']]){const b=await wb.render({sheetName:sheet,range,scale:1,format:'png'});fs.writeFileSync(new URL(`previews/${sheet}.png`,r),new Uint8Array(await b.arrayBuffer()));}
await(await SpreadsheetFile.exportXlsx(wb)).save(new URL('NEAR_Hackathons_2025_2026.xlsx',r).pathname);
