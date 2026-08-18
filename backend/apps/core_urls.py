from django.urls import include, path

urlpatterns = [
    path('elections/', include('apps.elections.urls')),
    path('constituencies/', include('apps.constituencies.urls')),
    path('parties/', include('apps.parties.urls')),
    path('candidates/', include('apps.candidates.urls')),
    path('results/', include('apps.results.urls')),
    path('analytics/', include('apps.analytics.urls')),
    path('predictions/', include('apps.predictions.urls')),
]
