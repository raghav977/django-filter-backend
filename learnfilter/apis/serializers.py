from rest_framework import serializers
from apis.models import Product
class ProductSerializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'