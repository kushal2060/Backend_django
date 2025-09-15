from django import forms
from django.core.exceptions import ValidationError

class UploadFileForm(forms.Form):
    file = forms.FileField(
        label='Select a file',
        help_text='Only Excel (.xls, .xlsx) and CSV files are accepted. Max size: 5MB'
    )

    def clean_file(self):
        file = self.cleaned_data.get('file')
        if file:
            # Checking file size
            if file.size > 5 * 1024 * 1024: 
                raise ValidationError('File size must be under 5MB')

            # Checking file extension
            ext = file.name.split('.')[-1].lower()
            if ext not in ['xls', 'xlsx', 'csv']:
                raise ValidationError('Only Excel (.xls, .xlsx) and CSV files are allowed')

            
        return file