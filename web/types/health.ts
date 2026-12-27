import { Status } from "@/constants/statuses";

export interface HealthStatusResponse {
  status: Status;
}

export type HealthCheckResult =
  | { isHealthy: true; status: Status.SUCCESS }
  | { isHealthy: false; error: string };
