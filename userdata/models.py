from django.db import models
from django.contrib.auth.models import User


class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    label = models.CharField(max_length=100)
    type = models.CharField(max_length=10, choices=[('bus', 'bus'), ('stop', 'stop')])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "favorites"
        unique_together = ['user', 'label', 'type']

    def __str__(self):
        return f"{self.user.username} - {self.label} ({self.type})"


class SavedRoute(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='saved_routes')
    from_location = models.CharField(max_length=200)
    to_location = models.CharField(max_length=200)
    detail = models.CharField(max_length=200)
    type = models.CharField(max_length=10, choices=[('bus', 'bus'), ('stop', 'stop')])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "saved_routes"

    def __str__(self):
        return f"{self.user.username} - {self.from_location} → {self.to_location}"
