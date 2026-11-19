import { checkHealth } from "@/services/healthService";

import { HealthStatusCard } from "./HealthStatusCard";

export async function HealthStatusLoader() {
  const initialResult = await checkHealth();

  return <HealthStatusCard initialResult={initialResult} />;
}
