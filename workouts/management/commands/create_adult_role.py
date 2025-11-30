from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission, User
from django.contrib.contenttypes.models import ContentType
from workouts.models import ExerciseType

class Command(BaseCommand):
    help = 'Creates the Adult group with permissions for ExerciseType management'

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name='Adult')
        
        if created:
            self.stdout.write(self.style.SUCCESS('Created "Adult" group'))
        else:
            self.stdout.write(self.style.WARNING('"Adult" group already exists'))
        
        content_type = ContentType.objects.get_for_model(ExerciseType)
        permissions = Permission.objects.filter(content_type=content_type)
        
        group.permissions.set(permissions)
        self.stdout.write(self.style.SUCCESS(f'Assigned {permissions.count()} permissions to "Adult" group'))
        
        first_user = User.objects.first()
        if first_user and not first_user.groups.filter(name='Adult').exists():
            first_user.groups.add(group)
            self.stdout.write(self.style.SUCCESS(f'Assigned "Adult" group to user: {first_user.username}'))
        elif first_user:
            self.stdout.write(self.style.WARNING(f'User {first_user.username} already has "Adult" group'))
        else:
            self.stdout.write(self.style.WARNING('No users found in the database'))
