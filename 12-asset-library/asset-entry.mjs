import {safeRelativePath} from "../17-security/safe-path.mjs";
export function assetEntry(input) {
  if(!input||typeof input.id!=="string"||!/^[a-z0-9][a-z0-9-]{0,63}$/.test(input.id)||!safeRelativePath(input.path)||typeof input.sha256!=="string"||!/^[0-9a-f]{64}$/i.test(input.sha256)||!["image","audio","video","model","font","document","other"].includes(input.kind)||!["owned","licensed","unverified"].includes(input.rights))throw new TypeError("Invalid asset metadata");
  return Object.freeze({id:input.id,path:input.path,sha256:input.sha256.toLowerCase(),kind:input.kind,rights:input.rights,reusable:input.rights!=="unverified"});
}
