import django_filters
from .models import Customer

class CustomerFilter(django_filters.FilterSet):
    service = django_filters.AllValuesFilter(
        field_name='service',
        label='サービス種別',
    )
    business = django_filters.AllValuesFilter(
        field_name='business',
        label = '業務内容',
    )
    store = django_filters.AllValuesFilter(
        field_name='store',
        label = '受け取り店舗',
    )
    status = django_filters.AllValuesFilter(
        field_name='status',
        label = 'ステータス',
    )
    
    class Meta:
        model = Customer
        fields = ['service','business','store','status']
