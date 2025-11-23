from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from users.models import Profile

class Command(BaseCommand):
    help = 'Create profiles for all users who dont have one'

    def handle(self, *args, **options):
        User = get_user_model()
        users_without_profiles = User.objects.filter(profile__isnull=True)
        
        self.stdout.write(f'Found {users_without_profiles.count()} users without profiles')
        
        for user in users_without_profiles:
            Profile.objects.get_or_create(user=user)
            self.stdout.write(f'Created profile for {user.username}')
        
        self.stdout.write(
            self.style.SUCCESS('Successfully created profiles for all users')
        )