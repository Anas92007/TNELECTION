from django.db import models


class Constituency(models.Model):
    RESERVED_CHOICES = [
        ('GENERAL', 'General'),
        ('SC', 'Scheduled Caste'),
        ('ST', 'Scheduled Tribe'),
    ]

    constituency_number = models.PositiveIntegerField(unique=True)
    name = models.CharField(max_length=255, db_index=True)
    district = models.CharField(max_length=255, db_index=True)
    reserved_category = models.CharField(max_length=20, choices=RESERVED_CHOICES, default='GENERAL')
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['constituency_number']

    def __str__(self):
        return f"{self.constituency_number} - {self.name}"
