from rest_framework import serializers
from app.models.models import (
    News, NewsImages, NewsSocials, NewsTitleTranslations,
    NewsShortdescTranslations, NewsContentTranslations
)

class NewsImagesWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsImages
        fields = ("image",)


class NewsSocialsWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsSocials
        fields = ("social", "icon")


class NewsTitleTranslationsWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsTitleTranslations
        fields = ("language", "label", "font", "family", "weight", "size")


class NewsShortdescTranslationsWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsShortdescTranslations
        fields = ("language", "label", "font", "family", "weight", "size")


class NewsContentTranslationsWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsContentTranslations
        fields = ("language", "label", "font", "family", "weight", "size")


class NewsWriteSerializer(serializers.ModelSerializer):
    images = NewsImagesWriteSerializer(many=True, required=False)
    socials = NewsSocialsWriteSerializer(many=True, required=False)
    title_translations = NewsTitleTranslationsWriteSerializer(many=True)
    shortdesc_translations = NewsShortdescTranslationsWriteSerializer(many=True)
    content_translations = NewsContentTranslationsWriteSerializer(many=True)
    
    class Meta:
        model = News
        fields = (
            "id", "category", "image", "video", "feature", "render", 
            "readtime", "slug", "date", "images", "socials", 
            "title_translations", "shortdesc_translations", "content_translations"
        )
    
    def create(self, validated_data):
        images_data = validated_data.pop('images', [])
        socials_data = validated_data.pop('socials', [])
        title_translations_data = validated_data.pop('title_translations')
        shortdesc_translations_data = validated_data.pop('shortdesc_translations')
        content_translations_data = validated_data.pop('content_translations')
        
        news = News.objects.create(**validated_data)
        
        for image_data in images_data:
            NewsImages.objects.create(news=news, **image_data)
        
        for social_data in socials_data:
            NewsSocials.objects.create(news=news, **social_data)
        
        for title_data in title_translations_data:
            NewsTitleTranslations.objects.create(news=news, **title_data)
        
        for shortdesc_data in shortdesc_translations_data:
            NewsShortdescTranslations.objects.create(news=news, **shortdesc_data)
        
        for content_data in content_translations_data:
            NewsContentTranslations.objects.create(news=news, **content_data)
        
        return news
    
    def update(self, instance, validated_data):
        images_data = validated_data.pop('images', None)
        socials_data = validated_data.pop('socials', None)
        title_translations_data = validated_data.pop('title_translations', None)
        shortdesc_translations_data = validated_data.pop('shortdesc_translations', None)
        content_translations_data = validated_data.pop('content_translations', None)
        
        instance.category = validated_data.get('category', instance.category)
        instance.image = validated_data.get('image', instance.image)
        instance.video = validated_data.get('video', instance.video)
        instance.feature = validated_data.get('feature', instance.feature)
        instance.render = validated_data.get('render', instance.render)
        instance.readtime = validated_data.get('readtime', instance.readtime)
        instance.slug = validated_data.get('slug', instance.slug)
        instance.date = validated_data.get('date', instance.date)
        instance.save()
        
        if images_data is not None:
            instance.newsimages_set.all().delete()
            for image_data in images_data:
                NewsImages.objects.create(news=instance, **image_data)
        
        if socials_data is not None:
            instance.newssocials_set.all().delete()
            for social_data in socials_data:
                NewsSocials.objects.create(news=instance, **social_data)
        
        if title_translations_data is not None:
            instance.newstitletranslations_set.all().delete()
            for title_data in title_translations_data:
                NewsTitleTranslations.objects.create(news=instance, **title_data)
        
        if shortdesc_translations_data is not None:
            instance.newsshortdesctranslations_set.all().delete()
            for shortdesc_data in shortdesc_translations_data:
                NewsShortdescTranslations.objects.create(news=instance, **shortdesc_data)
        
        if content_translations_data is not None:
            instance.newscontenttranslations_set.all().delete()
            for content_data in content_translations_data:
                NewsContentTranslations.objects.create(news=instance, **content_data)
        
        return instance