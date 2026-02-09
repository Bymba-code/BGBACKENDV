from rest_framework import serializers
from app.models.models import Branches, BranchPhone

class BranchPhoneNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = BranchPhone
        fields = ("id", "phone")


class BranchesReadSerializer(serializers.ModelSerializer):
    phones = BranchPhoneNestedSerializer(
        many=True,
        read_only=True,
        source='branchphone_set'
    )
    
    class Meta:
        model = Branches
        fields = (
            "id", "name", "location", "image", "area", "city", 
            "district", "open", "time", "latitude", "longitude", "phones"
        )