import { Suspense } from "react";

import { HealthStatusLoader } from "./HealthStatusLoader";
import { HealthStatusSkeleton } from "./HealthStatusSkeleton";

export function HealthPage() {
  return (
    <main className="mx-auto flex w-full max-w-xl flex-1 flex-col justify-center gap-8 px-4 py-16">
      <header className="flex flex-col gap-2">
        <h1 className="text-3xl font-semibold tracking-tight text-zinc-900 dark:text-zinc-50">
          JobPilot
        </h1>
        <p className="text-zinc-500 dark:text-zinc-400">
          Job-application tracker
        </p>
      </header>

      <Suspense fallback={<HealthStatusSkeleton />}>
        <HealthStatusLoader />
      </Suspense>
    </main>
  );
}
