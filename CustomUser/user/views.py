from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import CustomUser
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import UserSerializer, RegistrationSerializer


# Create your views here.
class LoginView(APIView):
    def post(self, request, *args, **kwargs):
        email = request.data.get('email')
        password = request.data.get('password')

        try:
            user = CustomUser.objects.get(email=email)

        except:
            return Response({
                "message": "User does not exist"
            }, status=401)

        if user.check_password(password):
            serializer = UserSerializer(user)

            token = RefreshToken.for_user(user)

            return Response({
                "User": serializer.data,
                "Access-Token": str(token.access_token),
                "Refresh-Token": str(token)
            })
        return Response({
            "message": "Wrong password"
        }, status=401)

class RegisterView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = RegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            user.set_password(request.data['password'])
            user.save()
            token = RefreshToken.for_user(user)

            return Response({
                "User": serializer.data,
                "Access-Token": str(token.access_token),
                "Refresh-Token": str(token)
            }, status=201)
        return Response(serializer.errors, status=400)