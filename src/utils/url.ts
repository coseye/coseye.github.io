/**
 * Prefix an internal route or public asset path with Astro's configured BASE_URL,
 * avoiding duplicate slashes so deployments work at both `/` and `/<repo>/`.
 */
export function withBase(path: string): string {
  const base = import.meta.env.BASE_URL ?? '/';
  const normalizedBase = base.endsWith('/') ? base : `${base}/`;
  const cleanPath = path.startsWith('/') ? path.slice(1) : path;
  return `${normalizedBase}${cleanPath}`;
}
