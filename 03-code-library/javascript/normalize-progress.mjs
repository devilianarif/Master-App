/** Clamp actual measured progress. Unknown or invalid input stays unknown. */
export function normalizeProgress(value) {
  return typeof value === 'number' && Number.isFinite(value) ? Math.max(0, Math.min(100, value)) : null;
}
