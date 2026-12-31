# Job class responsible for jobs objects

from job_processing_engine.exceptions import MaximumAttemptsExceeded

MAX_ATTEMPTS = 4

class Job:

    def __init__(self, id, customer):
        self.id = id
        self.customer = customer
        self.status = "pending"
        self.attempts = 0
        self.result = None

    def show_job(self) -> None:
        print(f"id {self.id} status {self.status} attempts {self.attempts} result {self.result}")
        print(f"customer data {self.customer.name} {self.customer.is_active}")

    def start(self) -> bool:
        if self.status == 'pending' or self.status == 'failed':
            if self.attempts >= MAX_ATTEMPTS:
                self.status = "failed"
                self.result = None
                raise MaximumAttemptsExceeded("Maximum attempts exceeded")
            self.status = 'running'
            self.attempts += 1
            return True
        return False

def log_execution(fn):
    def wrapper(*args, **kargs):
        print("Starting process_job...")
        result = fn(*args, **kargs)
        print("Finished process_job")
        return result
    return wrapper

@log_execution
def process_job(job: Job) -> None:
    if not job.customer.is_active:
        print(f"Customer status is {job.customer.is_active}")
        job.status = "failed"
        job.result = None
        return
    
    try:
        if not job.start():
            print(f"job {job.id} status {job.status}")
            return
        result = generate_report(job)
        job.status = "completed"
        job.result = result

    except MaximumAttemptsExceeded as e:
        raise

    except RuntimeError as e:
        job.status = "failed"
        job.result = None
        print(f"job failed {e}")


# with generator
@log_execution
def process_jobs(jobs):
    for job in jobs:
        yield job

def generate_report(job: Job) -> str:
    if job.id == 999:
        raise RuntimeError("Report generation failed")
    return "Report generated successfully"


