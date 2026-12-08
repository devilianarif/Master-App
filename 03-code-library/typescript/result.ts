/** Transport-neutral result contract. Never place secrets in an error message. */
export type Result<T> = { readonly ok: true; readonly value: T } |
  { readonly ok: false; readonly code: string };
export function success<T>(value: T): Result<T> { return { ok: true, value }; }
export function failure<T = never>(code: string): Result<T> {
  if (!/^[A-Z][A-Z0-9_]{0,63}$/.test(code)) throw new TypeError('Invalid error code');
  return { ok: false, code };
}
