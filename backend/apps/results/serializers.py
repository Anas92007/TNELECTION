from rest_framework import serializers
from .models import ElectionResult, ElectionConstituencySummary


class ElectionConstituencySummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = ElectionConstituencySummary
        fields = '__all__'


class ElectionResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = ElectionResult
        fields = '__all__'

    def validate_votes(self, value):
        if value < 0:
            raise serializers.ValidationError('Votes cannot be negative')
        return value

    def validate_vote_share(self, value):
        if value is not None and (value < 0 or value > 100):
            raise serializers.ValidationError('Vote share must be between 0 and 100')
        return value
