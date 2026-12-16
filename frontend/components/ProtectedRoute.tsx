"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { useIsAuthenticated, useIsClient } from "@/lib/auth/useAuth";

export function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const router = useRouter();
  const isClient = useIsClient();
  const isAuthenticated = useIsAuthenticated();

  useEffect(() => {
    if (isClient && !isAuthenticated) {
      router.replace("/login");
    }
  }, [isClient, isAuthenticated, router]);

  if (!isClient) {
    return <p className="muted">Loading…</p>;
  }

  if (!isAuthenticated) {
    return null;
  }

  return <>{children}</>;
}
