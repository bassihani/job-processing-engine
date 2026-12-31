#Managing jobs

from job_processing_engine.job import Job, process_job
from job_processing_engine.exceptions import JobNotFoundException, MaximumAttemptsExceeded
class JobManager:
    
    def __init__(self):
        self._jobs = {}

    def add(self, job: Job):
        self._jobs[job.id] = job

    def get_job(self, job_id: int) -> Job | Exception:
        if not isinstance(job_id, int):
            raise TypeError("Id must be integer")

        if not job_id in self._jobs:
            raise JobNotFoundException(
                f"Job with id {job_id} not found"
            )

        return self._jobs[job_id]

    def count(self) -> int:
        return len(self._jobs)

    def process_all(self):
        for job_id, job_obj in self._jobs.items():
            process_job(job_obj)
            print(f"\nJob {job_id} -> {job_obj.status}")

    def retry_failed_jobs(self):
        for job_obj in self._jobs.values():

            if not job_obj.customer.is_active:
                return

            if job_obj.status != 'failed':
                continue
            try:
                while job_obj.status == 'failed':
                    process_job(job_obj)
                    print(f"\nattempt {job_obj.attempts} -> {job_obj.status}")

                    if job_obj.status != 'failed':
                        break

            except MaximumAttemptsExceeded as e:
                print(e)
                break
        else:
            print(f"No Failed Jobs")

    def failed_generate_job(self, status):
        for job in self._jobs.values():
            if job.status == status:
                yield job

    def active_customer_failed_jobs(self):
        for job in self.failed_generate_job("failed"):
            if job.customer.is_active:
                yield job
