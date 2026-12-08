export function modulePlan(catalog, requested) {
 const idOk=x=>typeof x==="string"&&/^[a-z0-9][a-z0-9._-]{0,127}$/.test(x);
 const verOk=x=>typeof x==="string"&&/^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$/.test(x);
 const validRef=x=>x&&idOk(x.id)&&verOk(x.version);
 const key=x=>x.id+"@"+x.version;
 if(!Array.isArray(catalog)||!Array.isArray(requested)||catalog.length>10000||requested.length>1000)throw Error("Invalid catalog or request");
 const map=new Map(), chosen=new Map(), active=new Set(), done=new Set(), order=[], blockers=[];
 for(const item of catalog){
  if(!validRef(item)||!Array.isArray(item.dependencies)||!item.dependencies.every(validRef)||!["DRAFT","REVIEW","ACC","HOLD","DEPRECATED"].includes(item.status)||!["universal","engine","feature","app-local"].includes(item.scope)||typeof item.technology!=="string"||!item.technology||typeof item.entrypoint!=="string"||!item.entrypoint||typeof item.sourceCommit!=="string"||!(/^[0-9a-f]{40}$/i.test(item.sourceCommit))||!Array.isArray(item.tests)||!item.tests.every(x=>typeof x==="string")||map.has(key(item)))throw Error("Invalid or duplicate module");
  map.set(key(item),item);
 }
 function visit(ref){
  if(!validRef(ref))throw Error("Invalid version pin");
  const k=key(ref);
  if(active.has(k))throw Error("Dependency cycle");
  if(done.has(k))return;
  if(chosen.has(ref.id)&&chosen.get(ref.id)!==ref.version)throw Error("Version conflict");
  chosen.set(ref.id,ref.version);
  const item=map.get(k); if(!item)throw Error("Missing pinned module");
  active.add(k);
  for(const dep of item.dependencies)visit(dep);
  active.delete(k);done.add(k);order.push({id:item.id,version:item.version,status:item.status,scope:item.scope,technology:item.technology});
  if(item.status!=="ACC")blockers.push({id:item.id,version:item.version,reason:item.status});
  if(item.scope==="app-local")blockers.push({id:item.id,version:item.version,reason:"APP_LOCAL"});
 }
 for(const ref of requested)visit(ref);
 return {state:blockers.length?"blocked":"review-required",order,blockers,applied:false};
}
