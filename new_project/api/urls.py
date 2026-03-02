from django.urls import path
from .views import task,mark,mark_delete,mark_undone,mark_edit

urlpatterns = [
    path('emp/',task,name='task'),
    path("mark/<int:pk>/",mark,name="mark"),
    path("markundone/<int:pk>/",mark_undone,name="mark_undone"),
    path('<int:pk>/',mark_delete,name="mark_delete"),
    # edit 
    path('edit/<int:pk>/',mark_edit,name="mark_edit")
]
