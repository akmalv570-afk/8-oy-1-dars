from .models import Quote,DialyRandom
from django.utils import timezone
from .serializers import QuoteSerializer,UserSerializer
from django.shortcuts import get_object_or_404
from rest_framework.request import Request
from .permission import IsOwner
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated, AllowAny


class RegisterUserView(APIView):
    permission_classes = [AllowAny]

    def post(self,request:Request):
        serializer = UserSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(created_by = request.user)
        return Response({'message':"Yaratildi"},status=status.HTTP_201_CREATED)
    

class QuoteListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request:Request):
        quote = Quote.objects.all()
        serializer = QuoteSerializer(quote,many = True)
        return Response(serializer.data)
    
    def post(self,request:Request):
        serializer = QuoteSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(created_by = request.user)
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    


class QuoteDetailView(APIView):
    permission_classes = [IsAuthenticated,IsOwner]

    def get(self,request:Request,pk):
        quote = get_object_or_404(Quote, pk=pk, created_by=request.user)
        serializer = QuoteSerializer(quote,many = True)
        return Response(serializer.data)
    
    def post(self,request:Request):
        serializer = QuoteSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(created_by = request.user)
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    
    def put(self,request:Request,pk):
        quote = get_object_or_404(Quote,pk=pk,created_by = request.user)
        serializer = QuoteSerializer(quote,data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    
    def patch(self,request:Request,pk):
        quote = get_object_or_404(Quote,pk=pk,created_by = request.user)
        serializer = QuoteSerializer(quote,data = request.data,partial = True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    
    def delete(self,request,pk):
        quote = get_object_or_404(Quote,pk=pk,created_by = request.user)
        quote.delete()
        return Response({"message":"O'chirildi"},status=status.HTTP_204_NO_CONTENT)
    
class RandomQuoteView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        user = request.user
        today = timezone.localdate()

        dialy = DialyRandom.objects.filter(user = user,date = today).first()
        if dialy:
            serializer = QuoteSerializer(dialy.quote)
            return Response(serializer.data)
            
        import random
        count = Quote.objects.count()
        random_index = random.randint(0,count -1)
        quote = Quote.objects.all()[random_index]

        DialyRandom.objects.create(user=user,quote = quote,date = today)

        serializer = QuoteSerializer(quote)
        return Response(serializer.data)



