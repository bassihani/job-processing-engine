python-job-processing-engine/
│
├── README.md
├── main.py
│
├── customer.py
├── job.py
├── processor.py
├── job_manager.py
├── exceptions.py
│
└── tests/
    ├── test_customer.py
    ├── test_job.py
    ├── test_processor.py
    └── test_job_manager.py

# 1. Run an entire module (file)
pytest tests/test_customer.py

# 2. Run a single test function in a module
pytest tests/test_job.py::test_job_starts

#3. Concepts learned
 OOPS -> Decorators(logs and retries) -> Generators -> Generators Filtering -> Generators Pipeline
