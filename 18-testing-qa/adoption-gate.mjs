export function adoptionDecision(input) {
  const fields=["sourceVerified","licenseReviewed","securityReviewed","compatibilityPassed","regressionPassed","rollbackReady","acc","hold"];
  if(!input||fields.some(k=>typeof input[k]!=="boolean"))throw new TypeError("Explicit evidence required");
  return Object.freeze({allowed:fields.filter(k=>k!=="hold").every(k=>input[k])&&!input.hold,missing:fields.filter(k=>k==="hold"?input[k]:!input[k])});
}
