export function backupPlan(input) {
  if(!input||!["application","game","tool","prototype","script","document"].includes(input.kind)||typeof input.id!=="string"||!/^[a-z0-9][a-z0-9-]{0,63}$/.test(input.id))throw new TypeError("Invalid backup identity");
  if(!["public","private","unknown"].includes(input.visibility)||typeof input.approved!=="boolean"||typeof input.reviewed!=="boolean"||typeof input.containsRestrictedData!=="boolean")throw new TypeError("Explicit backup controls required");
  const base="24-backup/"+input.kind+"/"+input.id;
  if(input.containsRestrictedData)return Object.freeze({state:"blocked",reason:"RESTRICTED_DATA",localPath:"24-backup/local/"+input.kind+"/"+input.id});
  if(input.visibility!=="private"||!input.approved||!input.reviewed)return Object.freeze({state:"local-only",reason:"PRIVATE_REVIEW_REQUIRED",localPath:"24-backup/local/"+input.kind+"/"+input.id});
  return Object.freeze({state:"eligible-for-manual-review",destination:base+"/latest",policy:"ROLLING_ONE_ACTIVE"});
}
