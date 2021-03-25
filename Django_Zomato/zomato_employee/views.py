from django.shortcuts import render
from .models import *
from .serializers import *
from datetime import datetime
from rest_framework import generics, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.core.exceptions import ObjectDoesNotExist
from rest_framework.filters import SearchFilter


class ManageZomatoEmployeeViewSets(generics.ListAPIView):
    queryset = Zomato_Employee.objects.all().order_by('-created_at')
    serializer_class = ZomatoEmployeeSerializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_superuser or self.request.user.is_admin:
            serializer = self.get_serializer(self.get_queryset(), many=True)
            return Response(serializer.data, status=200)


class ManageZomatoEmployeeUpdateViewSets(generics.RetrieveUpdateAPIView):
    queryset = Zomato_Employee.objects.all().order_by('-created_at')
    serializer_class = ZomatoEmployeeSerializers

    def perform_create(self, serializer):
        if self.request.user.is_superuser or self.request.user.is_admin:
            serializer = self.get_serializer(data=self.request.data)
            if serializer.is_valid(raise_exception=True):
                user_query = User.objects.get(id=self.request.data.get('user'))
                user_query.is_employee = True
                user_query.is_student = False
                user_query.save()
                serializer.save(first_name=user_query.first_name, last_name=user_query.last_name, active=True,
                                user=user_query)
                try:
                    qrcode_img = qrcode.make(self.request.data['first_name'] + " employee")
                    canvas = Image.new('RGB', (290, 290), 'white')
                    draw = ImageDraw.Draw(canvas)
                    canvas.paste(qrcode_img)
                    username = self.request.data['first_name']
                    fname = f'intershala_code-{username}' + '.png'
                    buffer = BytesIO()
                    canvas.save(buffer, 'PNG')
                    user_query.qr_code.save(fname, File(buffer), save=True)
                    canvas.close()
                except:
                    pass
                return Response(serializer.data, status=200)
            elif not serializer.is_valid:
                return Response(serializer.errors)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=401)

    def destroy(self, request, *args, **kwargs):
        if self.request.user.is_superuser or self.request.user.is_admin:
            try:
                instance = self.queryset.get(id=self.kwargs["id"])
                user_query = User.objects.get(id=instance.user.id)
                user_query.is_employee = False
                user_query.is_student = True
                user_query.save()
            except ObjectDoesNotExist:
                return Response({"DOES_NOT_EXIST": "Does not exist"}, status=400)
            instance.delete()
            return Response({"Employee Deleted": "Access Granted"}, status=200)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=401)

    def update(self, request, *args, **kwargs):
        if self.request.user.is_superuser or self.request.user.is_admin:
            try:
                instance = IntershalaEmployee.objects.get(id=self.kwargs["id"])
            except ObjectDoesNotExist:
                return Response({"DOES_NOT_EXIST": "Does not exist"}, status=400)
            serializer = self.get_serializer(instance, data=self.request.data, partial=True)
            if serializer.is_valid(raise_exception=True):
                serializer.save(updated_at=datetime.now())
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=401)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=401)
