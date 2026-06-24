from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

# class CustomPagination(PageNumberPagination):
#     page_size_query_param = 'page_size'
#     page_query_param = 'page_num'
#     max_page_size =2
#     def get_paginated_response(self, data):
#         return Response(
#             {
#                 'next':self.get_next_link(),
#                 'previous':self.get_previous_link(),
#                 'count':self.page.paginator.count,
#                 'page_size':self.page_size,
#                 'result':data

#             }
#         )
    
class CustomPagination(PageNumberPagination):
    page_size = 3  # Set a default for this specific class
    page_size_query_param = 'page_size'
    page_query_param = 'page_num'
    max_page_size = 3 

    def get_paginated_response(self, data):
        return Response({
            'next': self.get_next_link(),
            'previous': self.get_previous_link(),
            'count': self.page.paginator.count,
            'page_size': self.get_page_size(self.request), # Use the method to get current size
            'result': data
        })