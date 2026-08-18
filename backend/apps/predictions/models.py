from django.db import models


class Prediction(models.Model):
    election = models.ForeignKey('elections.Election', on_delete=models.CASCADE, related_name='predictions')
    constituency = models.ForeignKey('constituencies.Constituency', on_delete=models.CASCADE, related_name='predictions')
    model_name = models.CharField(max_length=255)
    model_version = models.CharField(max_length=64, blank=True)
    predicted_party = models.ForeignKey('parties.Party', on_delete=models.SET_NULL, null=True, related_name='+')
    probability = models.DecimalField(max_digits=5, decimal_places=4, null=True, blank=True)
    prediction_date = models.DateTimeField(auto_now_add=True)
    feature_version = models.CharField(max_length=64, blank=True)
    status = models.CharField(max_length=50, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-prediction_date']

    def __str__(self):
        return f"Prediction {self.id} - {self.election.year} - {self.constituency.name}"
