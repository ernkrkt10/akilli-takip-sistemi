from locust import HttpUser, task, between


class CareTrackUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def view_appointments(self):
        self.client.get("/appointments/", catch_response=True)

    @task
    def view_medications(self):
        self.client.get("/medications/", catch_response=True)