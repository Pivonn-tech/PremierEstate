from django.shortcuts import render, get_object_or_404
from .models import Property

def property_list(request):
    # Get all available properties, newest first
    properties = Property.objects.filter(is_available=True).order_by('-created_at')
    
    return render(request, 'listings/property_list.html', {'properties': properties})
    
    
    
def property_detail(request, pk):
    # Fetch the specific property or show 404 error if not found
    property = get_object_or_404(Property, pk=pk)
    
    return render(request, 'listings/property_detail.html', {'property': property})