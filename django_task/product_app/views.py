from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import UploadFileForm
from .models import Product
import pandas as pd

required_columns = {'sku', 'name', 'category', 'price', 'stock_qty', 'status'}

def upload_products(request):
    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)

        if form.is_valid():
            file = request.FILES['file']
            try:
                # Making pandas read the file based on its extension
                file_ext = file.name.split('.')[-1].lower()
                
                if file_ext in ['xls', 'xlsx']:
                    df = pd.read_excel(file)
                elif file_ext == 'csv':
                    df = pd.read_csv(file)
                
            except Exception as e:
                messages.error(request, f"Error reading file: {str(e)}")
                return render(request, 'upload.html', {'form': form})

            # Check for missing columns
            missing_columns = required_columns - set(df.columns)
            if missing_columns:
                messages.error(request, f"Missing required columns: {', '.join(missing_columns)}")
                return render(request, 'upload.html', {'form': form})

            # Save products to the database
            products_created = 0
            try:
                for _, row in df.iterrows():
                    product = Product(
                        sku=row['sku'],
                        name=row['name'],
                        category=row['category'],
                        price=row['price'],
                        stock_qty=row['stock_qty'],
                        status=row['status']
                    )
                    product.save()
                    products_created += 1

                messages.success(request, f"Success! {products_created} products uploaded successfully.")
                # After successful upload refresh the page
                return redirect('upload_products')
            except Exception as e:
                messages.error(request, f"Error saving products: {str(e)}")
                return render(request, 'upload.html', {'form': form})
    else:
        form = UploadFileForm()
    
    return render(request, 'upload.html', {'form': form})