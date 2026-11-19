import { API_BASE_URL, HEALTH_ROUTE } from "@/constants/api";
import { Status } from "@/constants/statuses";
import type { HealthCheckResult, HealthStatusResponse } from "@/types/health";
import { getErrorMessage } from "@/utils/getErrorMessage";

export async function checkHealth(): Promise<HealthCheckResult> {
  try {
    const response = await fetch(`${API_BASE_URL}${HEALTH_ROUTE}`, {
      cache: "no-store",
    });

    if (!response.ok) {
      return {
        isHealthy: false,
        error: `API responded with ${response.status}`,
      };
    }

    const data = (await response.json()) as HealthStatusResponse;

    if (data.status !== Status.SUCCESS) {
      return { isHealthy: false, error: `Unexpected status: ${data.status}` };
    }

    return { isHealthy: true, status: data.status };
  } catch (error) {
    return { isHealthy: false, error: getErrorMessage(error) };
  }
}
