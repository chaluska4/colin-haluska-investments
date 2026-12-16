const TOKEN_KEY = "auth_token";

export const AUTH_TOKEN_CHANGE_EVENT = "auth-token-change";

let sessionClosed = false;

function notifyTokenChange(): void {
  if (typeof window === "undefined") return;
  window.dispatchEvent(new Event(AUTH_TOKEN_CHANGE_EVENT));
}

export function isSessionClosed(): boolean {
  return sessionClosed;
}

export function setToken(token: string): void {
  if (typeof window === "undefined") return;
  sessionClosed = false;
  localStorage.setItem(TOKEN_KEY, token);
  notifyTokenChange();
}

export function getToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem(TOKEN_KEY);
}

export function clearToken(): void {
  if (typeof window === "undefined") return;
  sessionClosed = true;
  localStorage.removeItem(TOKEN_KEY);
  notifyTokenChange();
}
