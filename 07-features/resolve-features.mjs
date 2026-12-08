export function resolveFeatures(catalog, selected) {
  if (!Array.isArray(catalog)||!Array.isArray(selected)) throw new TypeError("Invalid feature plan");
  const byId=new Map(), ordered=[], active=new Set(), done=new Set();
  for(const f of catalog){if(!f||typeof f.id!=="string"||!f.id||!Array.isArray(f.requires)||byId.has(f.id))throw new TypeError("Invalid catalog");byId.set(f.id,f);}
  function visit(id){if(done.has(id))return;if(active.has(id))throw new Error("Dependency cycle");const f=byId.get(id);if(!f)throw new Error("Unknown feature");active.add(id);for(const dep of f.requires)visit(dep);active.delete(id);done.add(id);ordered.push(id);}
  for(const id of selected)visit(id);
  return Object.freeze(ordered);
}
