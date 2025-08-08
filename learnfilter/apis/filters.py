import django_filters
from apis.models import Product

class CustomProductFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name='price',lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price',lookup_expr='lte')
    
    class Meta:
        model = Product
        fields = ['min_price','max_price']