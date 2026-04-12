from django import forms

from .models import Message


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ["name", "email", "subject", "content"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "你的名字"}),
            "email": forms.EmailInput(attrs={"placeholder": "name@example.com"}),
            "subject": forms.TextInput(attrs={"placeholder": "想咨询什么内容"}),
            "content": forms.Textarea(attrs={"placeholder": "写下你想推荐、投稿或合作的内容", "rows": 6}),
        }
