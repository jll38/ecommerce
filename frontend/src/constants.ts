export const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
export const AWS_S3_BASE_URL = process.env.REACT_APP_AWS_S3_BASE_URL;

// Absolute URLs (http/https) are used as-is; relative paths are prefixed with
// the S3 base URL when one is configured.
export const resolveImageUrl = (url?: string | null): string => {
  if (!url) return "";
  if (/^https?:\/\//i.test(url)) return url;
  return AWS_S3_BASE_URL ? AWS_S3_BASE_URL.replace(/\/$/, "") + url : url;
};
