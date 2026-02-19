from rest_framework import serializers

class MenusSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=120)
    category = serializers.CharField(required=False, allow_blank=True)
    price = serializers.FloatField(required=False)
    is_available = serializers.BooleanField(default=True)
    created_at = serializers.DateField(required=False)

class OrderEventsSerializer(serializers.Serializer):
    order_id = serializers.IntegerField()        # ID de Vehiculo (Postgres)
    class Event:
        CREATED = "created"
        SENT_TO_KITCHEN = "sent_to_kitchen"
        SERVED = "served"
        PAID = "paid"
        CANCELLED = "cancelled"

        CHOICES = [
            (CREATED, "Created"),
            (SENT_TO_KITCHEN, "Sent to kitchen"),
            (SERVED, "Served"),
            (PAID, "Paid"),
            (CANCELLED, "Cancelled")
        ]
    event_type = serializers.ChoiceField(choices=Event.CHOICES, default=Event.SENT_TO_KITCHEN)       # ObjectId (string) de service_types
    class Source:
        WEB = "web"
        MOBILE = "mobile"
        SYSTEM = "system"

        CHOICES = [
            (WEB, "Web"),
            (MOBILE, "Mobile"),
            (SYSTEM, "System")
        ]
    source = serializers.ChoiceField(choices=Source.CHOICES, default=Source.SYSTEM)
    note = serializers.CharField(max_length=120)
    created_at = serializers.DateField(required=False)