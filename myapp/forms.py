from xml.dom.minidom import Attr

from django import forms


class CreateTask(forms.Form):
    title = forms.CharField(
        max_length=200,
        label="Task Title",
        widget=forms.TextInput(attrs={"class": "input"}),
    )
    description = forms.CharField(
        label="description de la tarea",
        widget=forms.Textarea(attrs={"class": "input"}),
    )


class CreateNewProject(forms.Form):
    name = forms.CharField(max_length=200, label="Project Name")
