export function planAI(request, capabilities) {
  if(!request||typeof request.jobId!=="string"||!request.jobId||request.jobId.length>128||typeof request.projectId!=="string"||!request.projectId||request.projectId.length>128||typeof request.capability!=="string"||typeof request.prompt!=="string"||!request.prompt.trim()||request.prompt.length>100000||!Array.isArray(capabilities))throw new TypeError("Invalid AI request");
  const matches=capabilities.filter(x=>x&&x.id===request.capability&&x.enabled===true);
  if(matches.length!==1||typeof matches[0].adapter!=="string"||!matches[0].adapter)return Object.freeze({state:"blocked",reason:"CAPABILITY_UNAVAILABLE"});
  return Object.freeze({state:"planned",jobId:request.jobId,projectId:request.projectId,capability:request.capability,adapter:matches[0].adapter});
}

export function validateAIResult(plan,result) {
  return !!(plan&&plan.state==="planned"&&result&&result.jobId===plan.jobId&&result.projectId===plan.projectId&&result.capability===plan.capability&&result.status==="succeeded"&&typeof result.output==="string"&&result.output.trim().length>0);
}
