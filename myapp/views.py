from django.shortcuts import render

def Churn_rate(request):

    ICC = ''
    CLC = ''
    churn_rate = ''
    error = ''

    if request.method == 'POST':

        try:
            ICC = int(request.POST.get('InitCust', '0'))
            CLC = int(request.POST.get('CustLost', '0'))

            if ICC > 0 and 0 <= CLC <= ICC:
                churn_rate = round((CLC * 100) / ICC, 2)
                print("Customers Lost Count =", CLC)
                print("Initial Customers Count =", ICC)
                print("Churn Rate =", churn_rate)

            else:
                error = "Enter valid customer counts."

        except ValueError:
            error = "Enter valid numbers."

    return render(request, 'myapp/math.html', {
        'ICC': ICC,
        'CLC': CLC,
        'churn_rate': churn_rate,
        'error': error
    })

# Create your views here.
