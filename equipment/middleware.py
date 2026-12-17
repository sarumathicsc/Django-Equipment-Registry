
class LearningMiddleware:
    #Initializes the middleware
    def __init__(self, get_response):
        #Gets the next middleware or view
        self.get_response = get_response

    #Runs for each request,Contains incoming request information
    def __call__(self, request):

        print("Request received!")
        #Passes request to the next component
        response = self.get_response(request)

        print("Response sent!")
        #Sends the response back
        return response
