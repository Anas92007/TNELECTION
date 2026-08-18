from django.db import models


class ElectionConstituencySummary(models.Model):
    election = models.ForeignKey('elections.Election', on_delete=models.CASCADE, related_name='constituency_summaries')
    constituency = models.ForeignKey('constituencies.Constituency', on_delete=models.CASCADE, related_name='election_summaries')
    total_electors = models.PositiveIntegerField(null=True, blank=True)
    votes_polled = models.PositiveIntegerField(null=True, blank=True)
    turnout_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    nota_votes = models.PositiveIntegerField(null=True, blank=True)
    winner = models.ForeignKey('candidates.Candidate', on_delete=models.SET_NULL, null=True, blank=True, related_name='+')
    winning_margin = models.IntegerField(null=True, blank=True)
    total_candidates = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        unique_together = ('election','constituency')


class ElectionResult(models.Model):
    election = models.ForeignKey('elections.Election', on_delete=models.CASCADE, related_name='results')
    constituency = models.ForeignKey('constituencies.Constituency', on_delete=models.CASCADE, related_name='results')
    candidate = models.ForeignKey('candidates.Candidate', on_delete=models.CASCADE, related_name='results')
    votes = models.PositiveIntegerField()
    vote_share = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    position = models.PositiveIntegerField(null=True, blank=True)
    is_winner = models.BooleanField(default=False)
    winning_margin = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('election','constituency','candidate')

    def __str__(self):
        return f"{self.election.year} - {self.constituency.name} - {self.candidate.name}"
