from datetime import datetime
from pathlib import Path

def run():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    out_dir = Path("/data")
    out_dir.mkdir(parents=True, exist_ok=True)
    log_file = out_dir / "output.txt"

    line = f"[{now}] Hello from cron via Poetry-managed container!\n"
    # Append to a shared file to confirm repeated runs
    with log_file.open("a", encoding="utf-8") as f:
        f.write(line)

    # Also write a heartbeat file
    (out_dir / "last_run.txt").write_text(now, encoding="utf-8")

    # Print to stdout (visible via `docker compose logs`)
    print(line, end="")

if __name__ == "__main__":
    run()
