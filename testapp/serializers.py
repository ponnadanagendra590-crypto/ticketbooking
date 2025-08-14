
from rest_framework import serializers
from .models import Bus, Seat
from django.contrib.auth.models import User
from .models import Bookings

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True)
    class meta:
        model = User
        fields = ['username', 'email', 'password']
    def create(self,validate_date):
        user = User.objects.create_user(
            username = validate_date['username'],
            email = validate_date['email'],
            password = validate_date['password']
        )
        return user


class BusSerializers(serializers.ModelSerializer):
    class meta:
        model = Bus
        fields = '__all__'

class SeatSerializers(serializers.ModelSerializer):
    class meta:
        model = Seat
        fields = ['id','seat_number','is_booked']

class BookingSerializer(serializers.ModelSerializer):
    bus = serializers.StringRelatedField()
    seat = SeatSerializers
    user = serializers.StringRelatedField()

    class meta:
        model = Bookings
        fields = '__all__'
        read_only_fields = ['user', 'booking_time', 'seat']