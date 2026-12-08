/** Reference lifecycle. No dependency on UI, network or AI providers. */
export function createLifecycle() {
  let state = 'idle';
  let generation = 0;
  const terminal = new Set(['succeeded', 'failed', 'cancelled']);
  const snapshot = () => Object.freeze({ state, generation });
  return Object.freeze({
    snapshot,
    start() {
      if (state === 'running') throw new Error('Already running');
      generation += 1;
      state = 'running';
      return snapshot();
    },
    finish(id, next) {
      if (!terminal.has(next)) throw new Error('Invalid terminal state');
      if (id !== generation || state !== 'running') return false;
      state = next;
      return true;
    }
  });
}
