from rest_framework import serializers


class SimpleAnalyticsSerializer(serializers.Serializer):
    success = serializers.BooleanField()
    data = serializers.DictField()
    message = serializers.CharField()
