import random
import time
from concurrent.futures import ProcessPoolExecutor


def run_batch(args):
    n_runs, tasks, target_days, seed = args
    rng = random.Random(seed)
    on_time = 0
    total_days_sum = 0.0
    min_days = float("inf")
    max_days = 0.0

    for _ in range(n_runs): 
        total = 0.0 
        for low, mode, high in tasks:
            total += rng.triangular(low, high, mode)

        total_days_sum += total
        if total <= target_days:
            on_time += 1
        if total < min_days:
            min_days = total
        if total > max_days:
            max_days = total

    return on_time, total_days_sum, min_days, max_days


def run_parallel_benchmark(target_days, total_sims, tasks, worker_counts=(1, 2, 4), base_seed=42):
    rows = []
    t_serial = None
    last_summary = None

    for p in worker_counts:
        start = time.perf_counter()

        if p == 1:
            # التنفيذ التسلسلي (SISD)
            on_time, total_sum, min_d, max_d = run_batch((total_sims, tasks, target_days, base_seed))
        else:
            chunk_size = total_sims // p
            sizes = [chunk_size] * p
            sizes[-1] += total_sims - sum(sizes)
            args_list = [(sz, tasks, target_days, base_seed + i) for i, sz in enumerate(sizes)]

            with ProcessPoolExecutor(max_workers=p) as executor:
                results = list(executor.map(run_batch, args_list))

            on_time = sum(r[0] for r in results)
            total_sum = sum(r[1] for r in results)
            min_d = min(r[2] for r in results)
            max_d = max(r[3] for r in results)

        elapsed = time.perf_counter() - start
        if t_serial is None:
            t_serial = elapsed

        speedup = t_serial / elapsed
        efficiency = (speedup / p) * 100
        prob_on_time = (on_time / total_sims) * 100
        prob_delay = 100.0 - prob_on_time
        avg_days = total_sum / total_sims

        rows.append({
            "p": p,
            "time": elapsed,
            "speedup": speedup,
            "efficiency": efficiency,
            "prob": prob_on_time,
        })
        last_summary = {
            "prob_on_time": prob_on_time,
            "prob_delay": prob_delay,
            "avg_days": avg_days,
            "min_days": min_d,
            "max_days": max_d,
            "target_days": target_days,
            "total_sims": total_sims,
        }

    return rows, last_summary