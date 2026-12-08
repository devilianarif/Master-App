export function inspectDatasheet(spec,rows,keyField){
 const validName=x=>typeof x==="string"&&x.trim()&&x.length<=128;
 if(!spec||![spec.id,spec.projectId,spec.referenceAlias,spec.schemaVersion].every(validName)||!["google-sheets","excel","csv","json","sql","firebase","other"].includes(spec.provider)||!["public","internal","private","restricted"].includes(spec.classification)||!["read-only","read-write-approved"].includes(spec.access)||!["manual","read-only","approved-write"].includes(spec.syncMode)||!Array.isArray(spec.fields)||!spec.fields.length||!Array.isArray(rows)||rows.length>100000)throw Error("Invalid datasheet");
 const schema=new Map();
 for(const f of spec.fields){if(!f||!validName(f.name)||!["string","number","integer","boolean"].includes(f.type)||(f.required!==undefined&&typeof f.required!=="boolean")||schema.has(f.name))throw Error("Invalid field");schema.set(f.name,f);}
 if(!schema.has(keyField)||schema.get(keyField).type!=="string")throw Error("Key must be a string field");
 const keys=new Set(),issues=[];let issueCount=0,invalidRows=0;
 const add=(row,field,code)=>{issueCount++;if(issues.length<1000)issues.push({row,field,code});};
 const typeOk=(v,t)=>t==="integer"?Number.isSafeInteger(v):t==="number"?typeof v==="number"&&Number.isFinite(v):typeof v===t;
 rows.forEach((row,i)=>{
  const before=issueCount;
  if(!row||typeof row!=="object"||Array.isArray(row)){add(i+1,null,"INVALID_ROW");invalidRows++;return;}
  for(const [name,f] of schema){
   const exists=Object.hasOwn(row,name)&&row[name]!==null&&row[name]!==undefined;
   if(!exists){if(f.required)add(i+1,name,"REQUIRED");continue;}
   if(!typeOk(row[name],f.type))add(i+1,name,"TYPE");
  }
  const k=Object.hasOwn(row,keyField)?row[keyField]:null;
  if(typeof k!=="string"||!k.trim())add(i+1,keyField,"INVALID_KEY");
  else if(keys.has(k))add(i+1,keyField,"DUPLICATE_KEY");else keys.add(k);
  if(issueCount!==before)invalidRows++;
 });
 return {scope:"local-read-only",rows:rows.length,invalidRows,issueCount,issues,truncated:issueCount>issues.length,writePerformed:false};
}
