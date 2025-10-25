from django.forms import ModelForm
from . models import To_Do_ListInfo

class listform(ModelForm):
    class Meta:
        model=To_Do_ListInfo
        fields="__all__"
        