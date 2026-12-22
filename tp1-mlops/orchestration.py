import json
import subprocess
from prefect import flow, task, get_run_logger


@task(retries=2, retry_delay_seconds=10)
def rejouer_pipeline():
    r = subprocess.run(
        ["dvc", "repro"],
        capture_output=True,
        text=True
    )

    get_run_logger().info(r.stdout[-800:])

    if r.returncode != 0:
        raise RuntimeError(r.stderr[-500:])

    return "pipeline rejoue"


@task
def lire_metriques():
    with open("reports/metrics.json", "r") as f:
        return json.load(f)


@flow(name="Pipeline MLOps")
def mlops_flow():
    rejouer_pipeline()
    metriques = lire_metriques()

    get_run_logger().info(f"Metriques : {metriques}")


if __name__ == "__main__":
    mlops_flow()