from rest_framework import serializers

class CourseSerializer(serializers.Serializer):
    video_id = serializers.CharField()
    title = serializers.CharField()
    description = serializers.CharField()
    channel = serializers.CharField()
    search_query = serializers.CharField()
    published_at = serializers.DateField()
    # duration = serializers.CharField()
    thumbnail = serializers.URLField()
