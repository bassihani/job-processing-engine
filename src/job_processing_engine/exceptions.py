class JobProcessingEngineException(Exception):
    pass

class JobNotFoundException(JobProcessingEngineException):
    pass

class MaximumAttemptsExceeded(JobProcessingEngineException):
    pass