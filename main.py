import requests
import time
import os

class HealthChecker:
    def __init__(self, url):
        self.url = url
        self.timeout = 5

    def check_liveness(self):
        try:
            response = requests.get(self.url, timeout=self.timeout)
            if response.status_code == 200:
                return True
            else:
                return False
        except requests.exceptions.RequestException:
            return False

    def check_readiness(self):
        try:
            response = requests.get(self.url + '/health', timeout=self.timeout)
            if response.status_code == 200:
                return True
            else:
                return False
        except requests.exceptions.RequestException:
            return False

def main():
    url = 'http://example.com'
    checker = HealthChecker(url)
    while True:
        liveness = checker.check_liveness()
        readiness = checker.check_readiness()
        print(f'Liveness: {liveness}, Readiness: {readiness}')
        time.sleep(5)

        if not liveness:
            print('Liveness check failed. Restarting...')
            os.system('systemctl restart example-service')
        if not readiness:
            print('Readiness check failed. Restarting...')
            os.system('systemctl restart example-service')

if __name__ == '__main__':
    main()