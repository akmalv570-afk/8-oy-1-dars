from rest_framework import serializers
from .models import Quote
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True)

    class Meta:
        model = User
        fields = ['id','username','password']

    def create (self,validated_data):
        user = object.create_user(
            username = validated_data['username'],
            password = validated_data['password']
        )
        return user



class QuoteSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source = "created_by.username")
    
    class Meta:
        model = Quote
        fields = ['id','text','author','created_by','created_at']
        read_only_fields = ['created_by'] 
        
    