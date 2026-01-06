from django.http import HttpResponse

def receive_data(request):
    temp = request.GET.get('temp')
    hum = request.GET.get('hum')
    return HttpResponse(f"Données reçues : {temp} °C | {hum} %")
def dashboard(request):
    return HttpResponse("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Cold Chain Monitoring</title>
        <style>
            body {
                font-family: Arial;
                text-align: center;
                background: #f4f6f8;
            }
            .card {
                background: white;
                padding: 20px;
                margin: 50px auto;
                width: 300px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
            }
            h1 { color: #007BFF; }
            .value { font-size: 30px; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Cold Chain Monitoring</h1>
            <p>Température</p>
            <p class="value">-- °C</p>
            <p>Humidité</p>
            <p class="value">-- %</p>
        </div>
    </body>
    </html>
    """)
