import logging
import time

class Logger:
    def __init__(self):
        self.logger = logging.getLogger('agent')
        self.logger.setLevel(logging.INFO)
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)
        self.metrics = {'verifications': 0, 'accuracy': 0.0, 'latency': []}

    def log(self, message):
        self.logger.info(message)

    def increment_metric(self, key):
        if key in self.metrics:
            self.metrics[key] += 1

    def add_latency(self, latency):
        self.metrics['latency'].append(latency)

    def get_metrics(self):
        return self.metrics
