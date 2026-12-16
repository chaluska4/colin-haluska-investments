"use client";

import { useSyncExternalStore } from "react";
import { API_BASE_URL } from "@/lib/api/config";
import { AUTH_TOKEN_CHANGE_EVENT, clearToken, getToken } from "@/lib/auth/token";

function subscribeToToken(onChange: () => void): () => void {
  window.addEventListener(AUTH_TOKEN_CHANGE_EVENT, onChange);
  window.addEventListener("storage", onChange);
  window.addEventListener("pageshow", onChange);
  window.addEventListener("visibilitychange", onChange);
  return () => {
    window.removeEventListener(AUTH_TOKEN_CHANGE_EVENT, onChange);
    window.removeEventListener("storage", onChange);
    window.removeEventListener("pageshow", onChange);
    window.removeEventListener("visibilitychange", onChange);
  };
}

function subscribeNever(): () => void {
  return () => {};
}

function hasToken(): boolean {
  return Boolean(getToken());
}

export function useIsAuthenticated(): boolean {
  return useSyncExternalStore(subscribeToToken, hasToken, () => false);
}

export function useIsClient(): boolean {
  return useSyncExternalStore(subscribeNever, () => true, () => false);
}

export async function logout(): Promise<void> {
  clearToken();
  try {
    await fetch(`${API_BASE_URL}/auth/logout`, {
      method: "POST",
      credentials: "include",
      cache: "no-store"
    });
  } catch {
    // The access token is already gone locally. The refresh cookie expires on its own.
  }
}
