# projects/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Project, Activity

@receiver(post_save, sender=Project)
def create_project_activity(sender, instance, created, **kwargs):
    if created:
        Activity.objects.create(
            user=instance.author,
            verb="опубликовал новый проект",
            target_name=instance.title,
            target_url=f"/projects/{instance.id}/"
        )