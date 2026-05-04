import functions_framework

@functions_framework.http
def hello_http(request):
    return "Hello from a container-based Cloud Function!"
