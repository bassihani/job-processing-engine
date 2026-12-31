import pytest
from job_processing_engine.jobmanager import JobManager
from job_processing_engine.job import Job
from job_processing_engine.customer import Customer
from job_processing_engine.exceptions import JobNotFoundException

def test_job_manager_add_jobs():
    customer1 = Customer(111, "Mark", "Mark_stain@gmail.com", is_active=True)
    job1 = Job(111, customer1)

    customer2 = Customer(1, "Joseph", "jl2@gmail.com", is_active=False)
    job2 = Job(100, customer=customer2)

    jobmanager = JobManager()
    assert jobmanager.count() == 0
    jobmanager.add(job1)
    jobmanager.add(job2)
    assert jobmanager.count() == 2


def test_look_up_job_successfully():
    customer1 = Customer(1, "Joseph", "jl2@gmail.com", is_active=True)
    job1 = Job(100, customer=customer1)

    customer2 = Customer(2, "Ashish", "Ashish_sharma@gmail.com", is_active=True)
    job2 = Job(200, customer=customer2)

    # adding job
    jobmanager = JobManager()
    jobmanager.add(job1)
    jobmanager.add(job2)

    # look up job
    returned_job = jobmanager.get_job(job1.id)
    assert returned_job.customer.name == "Joseph"
    assert returned_job.customer.name != "Ashish"


def test_look_up_job_successfully():
    customer1 = Customer(1, "Joseph", "jl2@gmail.com", is_active=True)
    job1 = Job(100, customer=customer1)

    customer2 = Customer(2, "Ashish", "Ashish_sharma@gmail.com", is_active=True)
    job2 = Job(200, customer=customer2)

    # adding job
    jobmanager = JobManager()
    jobmanager.add(job1)
    jobmanager.add(job2)

    #verify exception raised
    with pytest.raises(JobNotFoundException, match="Job with id 999 not found"):
            # look up job
            jobmanager.get_job(999)


def test_job_manager_process_all_jobs():
    customer1 = Customer(1, "John", "john@test.com", True)
    customer2 = Customer(2, "Mary", "mary@test.com", False)
    job1 = Job(101, customer1) 
    job2 = Job(102, customer2)
    job3 = Job(999, customer1)
    manager = JobManager()
    manager.add(job1)
    manager.add(job2)
    manager.add(job3)
    manager.process_all()

def test_retry_failed_jobs():
    customer1 = Customer(1, "John", "john@test.com", True)
    job1 = Job(101, customer1) 
    job2 = Job(999, customer1)
    manager = JobManager()
    manager.add(job1)
    manager.add(job2)
    manager.process_all()
    manager.retry_failed_jobs()


def test_generate_job():
    customer1 = Customer(1, "John", "john@test.com", True)
    customer2 = Customer(2, "Mary", "mary@test.com", False)
    job1 = Job(101, customer1) 
    job2 = Job(102, customer2)
    job3 = Job(999, customer1)
    manager = JobManager()
    manager.add(job1)
    manager.add(job2)
    manager.add(job3)
    manager.process_all()
    for job in manager.failed_generate_job("failed"):
         print(f"---------Job id {job.id}")



def test_active_customer_failed_jobs():
    customer1 = Customer(1, "John", "john@test.com", True)
    customer2 = Customer(2, "Mary", "mary@test.com", False)
    job1 = Job(101, customer1) 
    job2 = Job(102, customer2)
    job3 = Job(999, customer1)
    manager = JobManager()
    manager.add(job1)
    manager.add(job2)
    manager.add(job3)
    manager.process_all()
    for job in manager.active_customer_failed_jobs():
        print(f"---------Job id {job.id}")

