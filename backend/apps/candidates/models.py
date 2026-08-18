from django.db import models
from django.core.exceptions import ValidationError


class Candidate(models.Model):
    name = models.CharField(max_length=255)
    party = models.ForeignKey('parties.Party', on_delete=models.PROTECT, related_name='candidates')
    constituency = models.ForeignKey('constituencies.Constituency', on_delete=models.PROTECT, related_name='candidates')
    election = models.ForeignKey('elections.Election', on_delete=models.PROTECT, related_name='candidates')
    candidate_number = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('party','constituency','election','name')

    def __str__(self):
        return self.name
