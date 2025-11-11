from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    # Campo para la imagen de perfil
    image = models.ImageField(
        default='profile_pics/default.jpg',
        upload_to='profile_pics'
    )

    bio = models.CharField(max_length=255, blank=True)


    @receiver(post_save, sender=User)
    def create_user_profile(sender, instance, created, **kwargs):
        if created:
            Profile.objects.create(user=instance)

    # Función que guarda el perfil cuando se guarda el usuario
    @receiver(post_save, sender=User)
    def save_user_profile(sender, instance, **kwargs):
        instance.profile.save()