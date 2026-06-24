from django.urls import path,include
from .import views 
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('animals',views.Animals,basename='animal')
router.register('animal_modelviewsets',views.AnimalUsingModelVIewSet,basename='animals_modelviewset')

urlpatterns = [
    path('students/', views.studentsview),
    path('student/<int:pk>/',views.studentdetailview),
    path('employees/',views.Employees.as_view()),#class based view...
    path('employee/<int:pk>/',views.EmployeeDetail.as_view()),
    path('customers/',views.Customers.as_view()),
    path('customer/<int:pk>/',views.CustomerDetails.as_view()),
    path('families/',views.Families.as_view()),
    path('familie/<int:pk>/',views.FamilieDetails.as_view()),
    path('',include(router.urls)),
    path('blogs/',views.Blogview.as_view()),
    path('comments/',views.CommentsView.as_view()),
    path('blog/<int:pk>/',views.BlogDetail.as_view()),

]