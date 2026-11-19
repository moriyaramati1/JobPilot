"use client";

import { useState, useTransition } from "react";

import { checkHealth } from "@/services/healthService";
import type { HealthCheckResult } from "@/types/health";

export function useHealthCheck(initialResult: HealthCheckResult) {
  const [result, setResult] = useState(initialResult);
  const [isChecking, startTransition] = useTransition();

  const recheck = () => {
    startTransition(async () => {
      const nextResult = await checkHealth();
      startTransition(() => setResult(nextResult));
    });
  };

  return { result, isChecking, recheck };
}
