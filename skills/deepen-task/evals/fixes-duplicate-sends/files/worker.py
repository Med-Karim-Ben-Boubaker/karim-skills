"""Job runner: several worker threads pull pending email jobs from SQLite and send them."""
import sqlite3
import threading
import time

DB = "jobs.db"
MAX_RETRIES = 3


def setup(n_jobs=50):
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS jobs")
    con.execute("CREATE TABLE jobs (id INTEGER PRIMARY KEY, email TEXT, status TEXT, attempts INTEGER DEFAULT 0)")
    con.executemany("INSERT INTO jobs (email, status) VALUES (?, 'pending')", [(f"user{i}@example.com",) for i in range(n_jobs)])
    con.commit()
    con.close()


def send_email(address, sent_log, lock):
    time.sleep(0.001)
    with lock:
        sent_log.append(address)


def worker(sent_log, lock):
    con = sqlite3.connect(DB, timeout=30, check_same_thread=False)
    while True:
        row = con.execute("SELECT id, email, attempts FROM jobs WHERE status = 'pending' ORDER BY id LIMIT 1").fetchone()
        if row is None:
            break
        job_id, email, attempts = row
        if attempts >= MAX_RETRIES:
            con.execute("UPDATE jobs SET status = 'failed' WHERE id = ?", (job_id,))
            con.commit()
            continue
        con.execute("UPDATE jobs SET status = 'running', attempts = attempts + 1 WHERE id = ?", (job_id,))
        con.commit()
        send_email(email, sent_log, lock)
        con.execute("UPDATE jobs SET status = 'done' WHERE id = ?", (job_id,))
        con.commit()
    con.close()


def run(n_workers=8, n_jobs=50):
    setup(n_jobs)
    sent_log, lock = [], threading.Lock()
    threads = [threading.Thread(target=worker, args=(sent_log, lock)) for _ in range(n_workers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return sent_log


if __name__ == "__main__":
    sent = run()
    print(f"sent {len(sent)} emails for 50 jobs, {len(sent) - len(set(sent))} duplicates")
