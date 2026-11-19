export function HealthStatusSkeleton() {
  return (
    <section className="flex w-full animate-pulse flex-col gap-4 rounded-2xl border border-zinc-200 bg-white p-6 dark:border-zinc-800 dark:bg-zinc-900">
      <div className="flex items-center justify-between">
        <div className="h-6 w-28 rounded bg-zinc-200 dark:bg-zinc-800" />
        <div className="h-7 w-20 rounded-full bg-zinc-200 dark:bg-zinc-800" />
      </div>
      <div className="h-5 w-2/3 rounded bg-zinc-200 dark:bg-zinc-800" />
      <div className="h-9 w-20 rounded-lg bg-zinc-200 dark:bg-zinc-800" />
    </section>
  );
}
