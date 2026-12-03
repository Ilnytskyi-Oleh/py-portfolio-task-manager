from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse


class LanguageSwitchTests(TestCase):
    def setUp(self) -> None:
        self.client = Client(HTTP_HOST="localhost")

    def test_set_language_uk_updates_ui_and_cache_headers(self) -> None:
        login_url = reverse("login")
        response = self.client.get(login_url)
        self.assertEqual(response.status_code, 200)
        self.assertIn("no-cache", response.get("Cache-Control", ""))
        self.assertIn("Cookie", response.get("Vary", ""))

        set_lang = self.client.post(
            reverse("set_language"),
            data={"language": "uk", "next": login_url},
            follow=False,
        )
        self.assertEqual(set_lang.status_code, 302)
        self.assertEqual(self.client.cookies.get("django_language").value, "uk")

        translated = self.client.get(login_url)
        self.assertEqual(translated.status_code, 200)
        self.assertContains(translated, '<h1 class="h4 mb-3">Увійти</h1>', html=True)
        self.assertIn("no-cache", translated.get("Cache-Control", ""))
        self.assertIn("Cookie", translated.get("Vary", ""))

        worker = get_user_model().objects.create_user(username="anna")
        self.client.force_login(worker)
        dashboard = self.client.get(reverse("tasks:index"))
        self.assertContains(dashboard, "Мова")
        self.assertContains(
            dashboard,
            '<button type="submit" name="language" value="uk" '
            'class="prefs-seg is-active" title="Українська" '
            'aria-pressed="true">UK</button>',
            html=True,
        )
