from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from pymongo import MongoClient
from django.contrib.auth.hashers import make_password, check_password

# Connect to MongoDB
client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["myapp"]               # your database
users_collection = db["users"]     # collection for users


# Signup API
class SignupView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response({"error": "Username and password are required"}, status=status.HTTP_400_BAD_REQUEST)

        # check if user already exists
        if users_collection.find_one({"username": username}):
            return Response({"error": "Username already taken"}, status=status.HTTP_400_BAD_REQUEST)

        # hash the password before saving
        hashed_password = make_password(password)

        users_collection.insert_one({
            "username": username,
            "password": hashed_password
        })

        return Response({"message": "User created successfully"}, status=status.HTTP_201_CREATED)


# Login API
class LoginView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response({"error": "Username and password required"}, status=status.HTTP_400_BAD_REQUEST)

        user = users_collection.find_one({"username": username})

        if user and check_password(password, user["password"]):
            return Response({"message": "Login successful"}, status=status.HTTP_200_OK)

        return Response({"error": "Invalid credentials"}, status=status.HTTP_400_BAD_REQUEST)
