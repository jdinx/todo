from django.test import TestCase
from django.urls import reverse

from .models import Task


class TodoViewsTests(TestCase):
    def setUp(self):
        self.task = Task.objects.create(
            name="Pay bills",
            due_date="2026-04-01T10:00:00Z",
            reminder_date="2026-03-31T10:00:00Z",
            complete=False,
        )

    def test_index_shows_tasks(self):
        response = self.client.get(reverse("index"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Pay bills")

    def test_add_task_creates_task(self):
        response = self.client.post(
            reverse("add_task"),
            {
                "name": "Buy groceries",
                "due_date": "2026-04-02 09:00",
                "reminder_date": "2026-04-01 09:00",
                "complete": "",
            },
        )

        self.assertRedirects(response, reverse("index"))
        self.assertTrue(Task.objects.filter(name="Buy groceries").exists())

    def test_edit_task_updates_existing_task(self):
        response = self.client.post(
            reverse("edit_task", args=[self.task.id]),
            {
                "name": "Pay electric bill",
                "due_date": "2026-04-01 12:00",
                "reminder_date": "2026-03-31 12:00",
                "complete": "on",
            },
        )

        self.assertRedirects(response, reverse("index"))
        self.task.refresh_from_db()
        self.assertEqual(self.task.name, "Pay electric bill")
        self.assertTrue(self.task.complete)

    def test_toggle_complete_flips_state(self):
        response = self.client.post(
            reverse("toggle_complete", args=[self.task.id]),
            HTTP_REFERER=reverse("index"),
        )

        self.assertRedirects(response, reverse("index"))
        self.task.refresh_from_db()
        self.assertTrue(self.task.complete)
