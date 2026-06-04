from collections import deque


PROCESSES = [
    {"pid": "P1", "arrival": 0, "burst": 7},
    {"pid": "P2", "arrival": 2, "burst": 4},
    {"pid": "P3", "arrival": 4, "burst": 1},
    {"pid": "P4", "arrival": 5, "burst": 4},
]


def summarize(completion_times, processes):
    rows = []
    for p in processes:
        completion = completion_times[p["pid"]]
        turnaround = completion - p["arrival"]
        waiting = turnaround - p["burst"]
        rows.append((p["pid"], completion, turnaround, waiting))
    avg_wait = sum(r[3] for r in rows) / len(rows)
    avg_turn = sum(r[2] for r in rows) / len(rows)
    return rows, avg_wait, avg_turn


def fcfs(processes):
    time = 0
    completion = {}
    for p in sorted(processes, key=lambda x: x["arrival"]):
        time = max(time, p["arrival"])
        time += p["burst"]
        completion[p["pid"]] = time
    return completion


def sjf(processes):
    time = 0
    done = set()
    completion = {}
    while len(done) < len(processes):
        available = [p for p in processes if p["arrival"] <= time and p["pid"] not in done]
        if not available:
            time += 1
            continue
        current = min(available, key=lambda p: p["burst"])
        time += current["burst"]
        completion[current["pid"]] = time
        done.add(current["pid"])
    return completion


def round_robin(processes, quantum=3):
    remaining = {p["pid"]: p["burst"] for p in processes}
    completion = {}
    time = 0
    queue = deque()
    processes = sorted(processes, key=lambda x: x["arrival"])
    i = 0
    while len(completion) < len(processes):
        while i < len(processes) and processes[i]["arrival"] <= time:
            queue.append(processes[i])
            i += 1
        if not queue:
            time += 1
            continue
        current = queue.popleft()
        run_time = min(quantum, remaining[current["pid"]])
        time += run_time
        remaining[current["pid"]] -= run_time
        while i < len(processes) and processes[i]["arrival"] <= time:
            queue.append(processes[i])
            i += 1
        if remaining[current["pid"]] > 0:
            queue.append(current)
        else:
            completion[current["pid"]] = time
    return completion


def print_result(name, completion):
    rows, avg_wait, avg_turn = summarize(completion, PROCESSES)
    print(f"\n{name}")
    print("PID Completion Turnaround Waiting")
    for row in rows:
        print(f"{row[0]:<3} {row[1]:<10} {row[2]:<10} {row[3]:<7}")
    print(f"Average waiting time: {avg_wait:.2f}")
    print(f"Average turnaround time: {avg_turn:.2f}")


if __name__ == "__main__":
    print_result("FCFS", fcfs(PROCESSES))
    print_result("SJF", sjf(PROCESSES))
    print_result("Round Robin", round_robin(PROCESSES, quantum=3))
