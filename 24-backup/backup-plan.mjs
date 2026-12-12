export function backupPlan(input) {
  if(!input||!["application","game","tool","prototype","script","document"].includes(input.kind)||typeof input.id!=="string"||!/^[a-z0-9][a-z0-9-]{0,63}$/.test(input.id))throw new TypeError("Invalid backup identity");
  if(!["public","private","unknown"].includes(input.visibility)||typeof input.approved!=="boolean"||typeof input.reviewed!=="boolean"||typeof input.containsRestrictedData!=="boolean")throw new TypeError("Explicit backup controls required");
  const localPath="24-backup/local/"+input.kind+"/"+input.id;
  if(input.containsRestrictedData)return Object.freeze({state:"blocked",reason:"RESTRICTED_DATA",localPath});
  if(input.visibility!=="public")return Object.freeze({state:"private-storage-required",reason:"MASTER_REPOSITORY_IS_PUBLIC",privatePath:"Owner-only Drive library or the project's authorized private repository",localPath});
  if(!input.approved||!input.reviewed)return Object.freeze({state:"local-only",reason:"PUBLIC_APPROVAL_AND_CONTENT_REVIEW_REQUIRED",localPath});
  const base="24-backup/public-archives/"+input.kind+"/"+input.id;
  return Object.freeze({state:"eligible-for-manual-review",destination:base+"/snapshots/<utc-timestamp>-<source-commit>",latestPointer:base+"/latest.json",policy:"IMMUTABLE_SNAPSHOTS_NO_AUTO_DELETE"});
}
