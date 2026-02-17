from django.urls import path

from contact_app import views

urlpatterns = [
    path("",views.student_list,name="student-list"),
    path("delete/<int:id>/",views.delete_student,name="delete-student"),
    path("create/",views.create_student,name="create-student"),
    path("update/<int:id>/",views.update_student,name="update-student"),
    
]