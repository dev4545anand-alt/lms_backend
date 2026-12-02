from rest_framework import serializers
from review_management.models import Review


class ReviewSerializers(serializers.ModelSerializer):

    class Meta:

        model = Review

        fields = "__all__"

        read_only_fields = ["id","student"]