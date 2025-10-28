from rest_framework.pagination import PageNumberPagination

class CustomPagination(PageNumberPagination):
    page_size = 3
    max_page_size = 5
    page_query_param = 'Page_size'
    