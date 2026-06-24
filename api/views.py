from django.shortcuts import render
from students.models import Student
from rest_framework.response import Response
from .serializers import StudentSerializer , EmployeeSerializer , CustomerSerializer , FamilySerializer, AnimalSerializer,CommenttSerializer,BlogSerializer
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from employee.models import Employee
from customer.models import Customer
from rest_framework import mixins, generics, viewsets
from family.models import Family
from animal.models import Animal
from blogs.models import *
from .paginations import CustomPagination


# Create your views here.

# normal function based view
@(['GET','POST'])
def studentsview(request):
    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many = True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)
        

# normal function based view with pk operation
@api_view(['GET','PUT','DELETE'])
def studentdetailview(request, pk):
    student = get_object_or_404(Student,pk = pk)
    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == 'PUT':
        serializer = StudentSerializer(student, request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_406_NOT_ACCEPTABLE)
    elif request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
#########################################################################################################################


# class based view with APIVIEW
class Employees(APIView):      #APIView automatically routes the incoming requests to appropriate function inside this class

    def get(self, request):    #if the request is GET the APIVIEW run this function automaticaly
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self,request):     #if the request is POST the APIVIEW run this function automaticaly
        serializer = EmployeeSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
   
# Class based view with APIVIEW with pk operation
class EmployeeDetail(APIView):
    def get_object(self, pk): # this is helper function to get the row or object based on pk HERE pk is given as parameter the value for the parameter is given inside from below functions
        return get_object_or_404(Employee, pk=pk)

    def get(self, request, pk):
        employee = self.get_object(pk) # The helper function is called and value is passed ie. pk  as argument of the helper function
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self,request,pk):
        employee = self.get_object(pk)# The helper function is called and value is passed ie. pk  as argument of the helper function
        serializer = EmployeeSerializer(employee)
        serializer = EmployeeSerializer(employee,data = request.data)    
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)  
      
    def delete(self,request,pk):
        employee = self.get_object(pk)   # The helper function is called and value is passed ie. pk  as argument of the helper function
        serializer = EmployeeSerializer(employee)
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
###########################################################################################################################
# class based view using generics and mixins    
class Customers(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    def get(self,request):
        return self.list(request) # here it uses a built function from the class we inherit known as mixins
                                  # and the behind code of list uses the queryset and serializer 
                                  # the behind code same as the normal logic we used to get 
                                  # like we pass the data into serializer and return the serializer.data
    
    def post(self,request):
        return self.create(request) # here it uses a built function from the class we inherit known as mixins
                                    # and the behind code of list uses the queryset and serializer 
                                    # the behind code same as the normal logic we used to POST
                                    # like we pass the data into serializer, validdate the serializer ,serializer.save 
                                    # and return the serializer.data
###############################################################################################################################

# class based view with generics and mixin with pk operations
class CustomerDetails(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer #---
    def get(self,request,pk):             #  |          this is same as above code just giving the pk built in fn's 
        return self.retrieve(request,pk)  #  |          behind code will filter the queryset which have all the objects with the pk..
    def put(self,request,pk):             #  |-------   
        return self.update(request,pk)    #  |          here the mixin provide the built in functions such as get,post,put delete..
    def delete(self,request,pk):          #  |          retriveModelMixin could give the built in get fn that allow work with pk..
        return self.destroy(request,pk)   #---          LIstModelMixin could give the built in get fn which dont support pk..
                                         #              similarly UpdateModelmixin,destroyModelMixin gives put and delete.. 
                                         #              generics.GenericAPIView automaticaly choose the function according to the request.method 
                                         #              it is same as APIVIEW used in class based view
                                         #quick note here put get post and delete are built in fuctions of the class mixins


###############################################################################################################################


#class based view with Generics 
class Families(generics.ListAPIView,generics.CreateAPIView):# here we can even simply the CRUD 
    queryset =Family.objects.all()
    serializer_class = FamilySerializer

class FamilieDetails(generics.RetrieveUpdateDestroyAPIView):#this is combinational class that support get,putdelete in single generic class.
    queryset = Family.objects.all()
    serializer_class = FamilySerializer #we just only want to give the all objects and serializer we dont want to write any functions
    lookup_field = 'pk'  #this will deal all the crud operation(post ,get put,delete) with only this code we dont need seperate fucntion for each

###############################################################################################################################


# class based views with viewset
class Animals(viewsets.ViewSet):    #this is similar to normal fucntion we need to manually write everthing only + 
    def list(self,request):         #is APIVIEW same as generics.ApiView and normal class based APIVIEW..
        queryset = Animal.objects.all()
        serializer = AnimalSerializer(queryset,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    def create(self,request):
        serializer = AnimalSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors)
    def retrieve(self,request,pk=None):
        queryset = get_object_or_404(Animal,pk=pk)
        serializer = AnimalSerializer(queryset)
        return Response(serializer.data,status=status.HTTP_200_OK)
    def update(self,request,pk=None):
        queryset = get_object_or_404(Animal,pk=pk)
        serializer = AnimalSerializer(queryset, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors)
# class based view with ModelVIewSET
class AnimalUsingModelVIewSet(viewsets.ModelViewSet):#you need to only pass the queryset and serializer  delete
    queryset = Animal.objects.all()              #and majour plus is this class wil handle all crud such put post get so this is the simplest.. 
    serializer_class = AnimalSerializer
    filterset_fields = ['blog_body']

###############################################################################################################################
'''
quick reference

                                      Simple class based view
        uses APIVIEW execte the function according to the request type(get,post,delete,put)
        we need to write every function manually
        advantage over normal function based view is
                .get rid of if elif else 
        need to use the function name as same like 
                    put for update 
                    get for retrive
                    post for submit or create
        
                    
                                    using mixins and generics for class based view
        generic.APIview is used as same as APIview
        mixin have some classes that gives inbuilt function so we dont really want to write the logic for each we just want to call the built in functions
                        class mixins(....)
                            queryset= ....
                            seriallizer = ....
                            def get()
                                return list()
                            def post()
                                return create()
         here the APIVIEW choose the correct function as per the type of request and that choosed function run the builtfunction

                                    using only Generic for creating Class Based View
        here we dont even want to write function everything is handled by generic class which have built in code 
        this will handle all crud with single class or 2 class if it need pk 
        we just wnat to specify the object(query set and serializer)
        we only want to speciflu loopkup field it there was  a pk 

                                    using Modelviewset for creating Class based view

        it is similar to the genrics the advantage over genric is we dont even have to give the lookup fields for pk 
        this only need single class, the class  contain queryset and serializer 
        we need to specify the defualt rooter for this 
        this will handle evey crud operation with only a single modelviewset Class

#########################################################################################################################
'''

# class based view with nested serialization..go to serializer and models.py to see the code 
#Here we also implmented pagination...go to settings.py to see the code ...run the url with path blogs because it fethces all the blogs...with pk operation it only fetch a single object so we dont need to use the pagination for a single object or data
class Blogview(generics.ListCreateAPIView):
    queryset = Blog.objects.all().prefetch_related('comment')
    serializer_class = BlogSerializer

    filterset_fields = ['blog_body']


class CommentsView(generics.ListCreateAPIView):
    queryset = Comments.objects.all()
    serializer_class = CommenttSerializer
    pagination_class = CustomPagination#here we have created a custom paginations(pagination.py) 
                                        #by overriding the pagination that we already setuped in settings.py 
                                        # which is global to all the view listing but by prvoding a custome pagination like this will override it and can be 
                                        # paginated with own way
                                        #read note book 
  
  


class BlogDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    lookup_field = 'pk'