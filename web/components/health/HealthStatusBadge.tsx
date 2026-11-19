type HealthStatusBadgeVariant = "healthy" | "unhealthy" | "checking";

interface HealthStatusBadgeProps {
  variant: HealthStatusBadgeVariant;
  label: string;
}

const VARIANT_CLASSES: Record<HealthStatusBadgeVariant, string> = {
  healthy:
    "bg-emerald-100 text-emerald-800 dark:bg-emerald-900/40 dark:text-emerald-300",
  unhealthy: "bg-red-100 text-red-800 dark:bg-red-900/40 dark:text-red-300",
  checking: "bg-zinc-100 text-zinc-600 dark:bg-zinc-800 dark:text-zinc-300",
};

const DOT_CLASSES: Record<HealthStatusBadgeVariant, string> = {
  healthy: "bg-emerald-500",
  unhealthy: "bg-red-500",
  checking: "bg-zinc-400 animate-pulse",
};

export function HealthStatusBadge({ variant, label }: HealthStatusBadgeProps) {
  return (
    <span
      className={`inline-flex items-center gap-2 rounded-full px-3 py-1 font-mono text-sm font-medium ${VARIANT_CLASSES[variant]}`}
    >
      <span className={`size-2 rounded-full ${DOT_CLASSES[variant]}`} />
      {label}
    </span>
  );
}
