export function indexRows(rows,keyField) {
  if(!Array.isArray(rows)||typeof keyField!=="string"||!keyField)throw new TypeError("Invalid dataset");
  const index=new Map(),duplicates=[];
  for(const row of rows){if(!row||typeof row!=="object"||!Object.hasOwn(row,keyField)||typeof row[keyField]!=="string"||!row[keyField].trim())throw new TypeError("Missing row ID");const id=row[keyField];if(index.has(id))duplicates.push(id);else index.set(id,row);}
  return {index,duplicates:Object.freeze([...new Set(duplicates)])};
}
