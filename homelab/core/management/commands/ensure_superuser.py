import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

User = get_user_model()


class Command(BaseCommand):
    help = "Creates a superuser if it does not exist"

    def handle(self, *args, **options):
        email = os.environ.get("DJANGO_SUPERUSER_EMAIL")
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")

        if not email or not password:
            self.stdout.write(
                self.style.WARNING("Superuser credentials not provided"),
            )
            return

        if User.objects.filter(email=email).exists():
            self.stdout.write(
                self.style.SUCCESS(f"Superuser with email {email} already exists"),
            )
        else:
            User.objects.create_superuser(
                email=email,
                password=password,
            )
            self.stdout.write(
                self.style.SUCCESS(f"Superuser created: {email}"),
            )
