export function updateDecision(input) {
  if(!input||!["clean","dirty","unknown"].includes(input.worktree)||typeof input.main!=="boolean"||typeof input.fastForward!=="boolean"||typeof input.qa!=="boolean"||typeof input.approved!=="boolean"||typeof input.busy!=="boolean")throw new TypeError("Explicit update checks required");
  return Object.freeze({allowed:input.worktree==="clean"&&input.main&&input.fastForward&&input.qa&&input.approved&&!input.busy});
}
