from rest_framework import serializers
from app.models.models import Branches, BranchPhone

class BranchPhoneWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = BranchPhone
        fields = ("phone",)


class BranchesWriteSerializer(serializers.ModelSerializer):
    phones = BranchPhoneWriteSerializer(many=True)
    
    class Meta:
        model = Branches
        fields = (
            "id", "name", "location", "image", "area", "city", 
            "district", "open", "time", "latitude", "longitude", "phones"
        )
    
    def create(self, validated_data):
        phones_data = validated_data.pop('phones')
        
        branch = Branches.objects.create(**validated_data)
        
        for phone_data in phones_data:
            BranchPhone.objects.create(branch=branch, **phone_data)
        
        return branch
    
    def update(self, instance, validated_data):
        phones_data = validated_data.pop('phones', None)
        
        instance.name = validated_data.get('name', instance.name)
        instance.location = validated_data.get('location', instance.location)
        instance.image = validated_data.get('image', instance.image)
        instance.area = validated_data.get('area', instance.area)
        instance.city = validated_data.get('city', instance.city)
        instance.district = validated_data.get('district', instance.district)
        instance.open = validated_data.get('open', instance.open)
        instance.time = validated_data.get('time', instance.time)
        instance.latitude = validated_data.get('latitude', instance.latitude)
        instance.longitude = validated_data.get('longitude', instance.longitude)
        instance.save()
        
        if phones_data is not None:
            instance.branchphone_set.all().delete()
            for phone_data in phones_data:
                BranchPhone.objects.create(branch=instance, **phone_data)
        
        return instance