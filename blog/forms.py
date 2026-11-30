from django import forms
from django.utils.text import slugify
from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'slug', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter post title'}),
            'slug': forms.TextInput(attrs={'placeholder': 'optional-url-slug'}),
            'content': forms.Textarea(attrs={'rows': 6, 'placeholder': 'Write your post content...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['slug'].required = False

    def clean_slug(self):
        slug = self.cleaned_data.get('slug')
        title = self.cleaned_data.get('title')
        base_slug = slugify(slug or title or '')
        if not base_slug:
            raise forms.ValidationError('Please provide a valid title or slug.')

        unique_slug = base_slug
        counter = 1
        queryset = Post.objects.filter(slug=unique_slug)
        if self.instance.pk:
            queryset = queryset.exclude(pk=self.instance.pk)
        while queryset.exists():
            unique_slug = f"{base_slug}-{counter}"
            counter += 1
            queryset = Post.objects.filter(slug=unique_slug)
            if self.instance.pk:
                queryset = queryset.exclude(pk=self.instance.pk)
        return unique_slug