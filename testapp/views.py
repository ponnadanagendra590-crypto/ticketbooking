
# authicate, permission, token, status, response, generics, apiviews
from django.contrib.auth import authenticate
from django.http import HttpResponse
from rest_framework.permissions import IsAuthenticated
from rest_framework.authtoken.models import Token
from rest_framework import status, generics
from rest_framework.views import APIView
from .serializers import UserRegisterSerializer, BusSerializers, BookingSerializer
from .models import Bus,Seat,Bookings,Bookings
class RegisterView(APIView):
    def post(self, request):
        serializer = UserRegisterSerializer(data= request.data)
        if serializer.is_valid():
            user = serializer.save()
            token, created = Token.objects.get_or_create(user=user)
            return HttpResponse({'token':token.key}, status.HTTP_201_CREATED)
        return HttpResponse(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    def post(selfself, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username= username, password=password)

        if user:
            token, created =Token.objects.get_or_create(user=user)
            return HttpResponse({
                'token':token.key,
                'user_id': user.id
            }, status=status.HTTP_200_OK)
        else:
            return HttpResponse({'error':'Invalid Credentials'}, status=status.HTTP_401_UNAUTHORIZED)


from rest_framework import generics

class BusListCreateView(generics.ListCreateAPIView):
    queryset = Bus.objects.all()
    serializer_class = BusSerializers


class BusDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Bus.objects.all()
    serializer_class = BusSerializers

class BookingView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        seat_id = request.data.get('seat')
        try:
            seat = Seat.objects.get(id = seat_id)
            if seat.is_booked:
                return HttpResponse({'error': 'Seat already booked'}, status=status.HTTP_400_BAD_REQUEST)
            seat.is_booked = True
            seat.save()

            booking = Bookings.objects.create(
                user = request.user,
                bus = seat.bus,
                seat = seat
            )
            serializer = BookingSerializer(booking)
            return HttpResponse(serializer.data, status=status.HTTP_201_CREATED)
        except Seat.DoesNotExist:
            return HttpResponse({'error':'Invalid Seat ID'}, status=status.HTTP_400_BAD_REQUEST)
class UserBookingView(APIView):
    permission_classes= [IsAuthenticated]

    def get(self, request, user_id):
        if request.user.id != user_id:
            return HttpResponse({'error':'Unautherized'}, status=status.HTTP_401_UNAUTHORIZED)

        bookings = Bookings.objects.filter(user_id= user_id)
        serializer = BookingSerializer(bookings, many=True)
        return HttpResponse(serializer.data)

