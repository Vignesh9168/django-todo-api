
from rest_framework import serializers 


from .models import todo_table 


class todo_serializer(serializers.ModelSerializer):
    class Meta:
        model = todo_table 
        fields = "__all__"

        