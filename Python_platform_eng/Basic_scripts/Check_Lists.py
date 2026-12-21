pod_ready_states = [True, True, True]
failed_jobs = [False, True, False]

all_pods_ready = all(pod_ready_states)      # True
any_job_failed = any(failed_jobs)          # True

print(f"{all_pods_ready=} {any_job_failed=}")