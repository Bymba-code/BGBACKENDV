from rest_framework import serializers
from app.models.models import (
    News, NewsImages, NewsSocials, NewsTitleTranslations,
    NewsShortdescTranslations, NewsContentTranslations
)

class NewsImagesNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsImages
        fields = ("id", "image")


class NewsSocialsNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsSocials
        fields = ("id", "social", "icon")


class NewsTitleTranslationsNestedSerializer(serializers.ModelSerializer):
    language = serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = NewsTitleTranslations
        fields = ("id", "language", "label", "font", "family", "weight", "size")


class NewsShortdescTranslationsNestedSerializer(serializers.ModelSerializer):
    language = serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = NewsShortdescTranslations
        fields = ("id", "language", "label", "font", "family", "weight", "size")


class NewsContentTranslationsNestedSerializer(serializers.ModelSerializer):
    language = serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = NewsContentTranslations
        fields = ("id", "language", "label", "font", "family", "weight", "size")


class NewsReadSerializer(serializers.ModelSerializer):
    category = serializers.PrimaryKeyRelatedField(read_only=True)
    images = NewsImagesNestedSerializer(
        many=True,
        read_only=True,
        source='newsimages_set'
    )
    socials = NewsSocialsNestedSerializer(
        many=True,
        read_only=True,
        source='newssocials_set'
    )
    title_translations = NewsTitleTranslationsNestedSerializer(
        many=True,
        read_only=True,
        source='newstitletranslations_set'
    )
    shortdesc_translations = NewsShortdescTranslationsNestedSerializer(
        many=True,
        read_only=True,
        source='newsshortdesctranslations_set'
    )
    content_translations = NewsContentTranslationsNestedSerializer(
        many=True,
        read_only=True,
        source='newscontenttranslations_set'
    )
    
    class Meta:
        model = News
        fields = (
            "id", "category", "image", "video", "feature", "render", 
            "readtime", "slug", "date", "images", "socials", 
            "title_translations", "shortdesc_translations", "content_translations"
        )