from django.db import models


class Party(models.Model):
    name = models.CharField(max_length=255)
    abbreviation = models.CharField(max_length=32, db_index=True, blank=True)
    party_code = models.CharField(max_length=64, unique=True)
    description = models.TextField(blank=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
