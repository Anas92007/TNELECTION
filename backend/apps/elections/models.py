from django.db import models


class Election(models.Model):
    YEAR_CHOICES = [(y, str(y)) for y in range(1950, 2100)]

    year = models.PositiveIntegerField(choices=YEAR_CHOICES)
    name = models.CharField(max_length=255)
    election_type = models.CharField(max_length=100, blank=True)
    election_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-year', 'name']

    def __str__(self):
        return f"{self.year} - {self.name}"
