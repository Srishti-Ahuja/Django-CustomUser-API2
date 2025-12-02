from rest_framework import serializers

from user.models import CustomUser


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'is_superuser', 'is_worker']

class RegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'is_superuser', 'is_worker', 'password']

    def save(self):
        username = self.validated_data['username']
        email = self.validated_data['email']
        is_superuser = self.validated_data['is_superuser']
        is_worker = self.validated_data['is_worker']

        user = CustomUser(username=username, email=email, is_superuser=is_superuser, is_worker=is_worker)
        user.save()
        return user