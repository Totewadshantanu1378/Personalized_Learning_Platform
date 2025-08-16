from django.conf import settings
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination
from rest_framework import status
from .serializers import CourseSerializer

import csv
import os

class CoursePagination(PageNumberPagination):
    page_size = 9
    page_size_query_param = 'page_size'
    max_page_size = 100
    
class CourseListView(APIView):
    def get(self, request):
        query = request.query_params.get('search' , '').lower()
        file_path = os.path.join(settings.BASE_DIR, 'courses', 'data', 'tech_courses_youtube1.csv')

        # Read all courses from CSV
        courses = []
        with open(file_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                courses.append(row)

        # Apply pagination manually
        if query :
            courses = [
                c for c in courses if query in c['title'].lower() or query in c['channel'].lower() or 
                query in c['description'] or query in c['search_query']
            ]
        # we call the view of pagintion 
        paginator = CoursePagination()
        paginated = paginator.paginate_queryset(courses , request)
        return paginator.get_paginated_response(paginated)
        