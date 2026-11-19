"use client";

import { API_BASE_URL, HEALTH_ROUTE } from "@/constants/api";
import { useHealthCheck } from "@/hooks/useHealthCheck";
import type { HealthCheckResult } from "@/types/health";

import { HealthStatusBadge } from "./HealthStatusBadge";

interface HealthStatusCardProps {
  initialResult: HealthCheckResult;
}

export function HealthStatusCard({ initialResult }: HealthStatusCardProps) {
  const { result, isChecking, recheck } = useHealthCheck(initialResult);

  return (
    <section className="flex w-full flex-col gap-4 rounded-2xl border border-zinc-200 bg-white p-6 shadow-sm dark:border-zinc-800 dark:bg-zinc-900">
      <div className="flex items-center justify-between gap-4">
        <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-50">
          API health
        </h2>
        {isChecking ? (
          <HealthStatusBadge variant="checking" label="checking" />
        ) : result.isHealthy ? (
          <HealthStatusBadge variant="healthy" label={result.status} />
        ) : (
          <HealthStatusBadge variant="unhealthy" label="unreachable" />
        )}
      </div>

      <p className="break-all font-mono text-sm text-zinc-500 dark:text-zinc-400">
        GET {API_BASE_URL}
        {HEALTH_ROUTE}
      </p>

      {!result.isHealthy && !isChecking && (
        <p className="rounded-lg bg-red-50 px-3 py-2 text-sm text-red-700 dark:bg-red-950/40 dark:text-red-300">
          {result.error}
        </p>
      )}

      <button
        type="button"
        onClick={recheck}
        disabled={isChecking}
        className="self-start rounded-lg bg-zinc-900 px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-zinc-700 disabled:cursor-not-allowed disabled:opacity-50 dark:bg-zinc-50 dark:text-zinc-900 dark:hover:bg-zinc-200"
      >
        {isChecking ? "Checking…" : "Retry"}
      </button>
    </section>
  );
}
