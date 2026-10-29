import fs from 'node:fs';
import path from 'node:path';

const root = path.dirname(new URL(import.meta.url).pathname);
const readJsonl = (name) => fs.readFileSync(path.join(root, name), 'utf8').trim().split('\n').filter(Boolean).map(JSON.parse);
const titleCase = (key) => key.split('_').map((p) => ({ai:'AI', usd:'USD', url:'URL', id:'ID'}[p] || p[0].toUpperCase() + p.slice(1))).join(' ');
const csvCell = (value) => {
  if (Array.isArray(value)) value = value.join(' | ');
  if (value === null || value === undefined) value = '';
  const text = String(value);
  return /[",\n]/.test(text) ? `"${text.replaceAll('"', '""')}"` : text;
};
const makeSchema = (title, rows) => {
  const properties = {};
  for (const key of Object.keys(rows[0])) {
    const values = rows.map((r) => r[key]).filter((v) => v !== null);
    const types = new Set(values.map((v) => Array.isArray(v) ? 'array' : typeof v));
    let property;
    if (types.size === 1 && types.has('array')) property = {type:['array','null'],items:{type:'string'}};
    else if (types.size === 1 && types.has('number')) property = {type:['number','null']};
    else if (types.size === 1 && types.has('boolean')) property = {type:['boolean','null']};
    else property = {type:['string','null']};
    if (key === 'prize_review_band') property = {type:['string','null'],enum:['$1k–$50k','$51k–$100k','Outside standard bands',null],description:'Explicit review classification, including documented user overrides; not a prize amount or a cash estimate.'};
    properties[key] = property;
  }
  return {$schema:'https://json-schema.org/draft/2020-12/schema',title,type:'object',additionalProperties:false,required:Object.keys(rows[0]),properties};
};

for (const base of ['hackathons','projects']) {
  const rows = readJsonl(`${base}.jsonl`);
  const keys = Object.keys(rows[0]);
  fs.writeFileSync(path.join(root, `${base}.csv`), [keys.join(','), ...rows.map((r) => keys.map((k) => csvCell(r[k])).join(','))].join('\n') + '\n');
  const schemaName = base === 'hackathons' ? 'hackathon.schema.json' : 'project.schema.json';
  fs.writeFileSync(path.join(root, schemaName), JSON.stringify(makeSchema(base === 'hackathons' ? 'HackathonResearchRecord' : 'ProjectResearchRecord', rows), null, 2) + '\n');
}

const hackathonRows = readJsonl('hackathons.jsonl');
const projectRows = readJsonl('projects.jsonl');
const overrides = {
  hackathons: {name:'Hackathon', domains:'Domains', ecosystems:'Ecosystems', winner_project_ids:'Winners', source_urls:'Source URLs', small_team_fit:'Small-Team Fit'},
  projects: {project:'Project', source_urls:'Source URLs'}
};
const mapFor = (kind, row) => Object.fromEntries(Object.keys(row).map((key) => [key, overrides[kind]?.[key] || titleCase(key)]));
fs.writeFileSync(path.join(root, 'field_map.json'), JSON.stringify({hackathons:mapFor('hackathons', hackathonRows[0]),projects:mapFor('projects', projectRows[0])}, null, 2) + '\n');

// Akindo is a separate corpus by explicit user instruction, 2026-10-19.
for (const f of ["hackathons.jsonl","projects.jsonl"]) {const rows=JSON.parse("["+fs.readFileSync(new URL(f,import.meta.url),"utf8").trim().split("\n").join(",")+"]");if(rows.some(r=>r.hackathon_id?.startsWith("akindo:")||r.platform==="AKINDO"))throw new Error("Akindo belongs in the separate study package");}
