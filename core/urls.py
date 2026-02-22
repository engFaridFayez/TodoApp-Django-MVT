from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

app_name = 'core'
urlpatterns = [
    path('tasks',views.tasks_list,name='tasks'),
    path('users/logout/',LogoutView.as_view(next_page='home'),name='logout'),
    path('tasks/new',views.create_task,name='create-task'),
    path('tasks/edit/<int:taskid>/',views.edit_task,name='edit-task'),
    path('tasks/delete/<int:taskid>/',views.delete_task,name='delete-task'),
    path('tasks/change/<int:taskid>/',views.change_task_status,name='change-task-status'),
]
