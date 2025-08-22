import requests
url = "https://mia194t.app.n8n.cloud/webhook-test/018f3674-9c46-4573-b49c-989d11f655ba"  # حطي لينك الـ webhook هنا
data = {
    "user": "Toqa",
    "message": "AIzaSyD1O1_ZMJ2evTLILIqOg-tVIwQ3S2dWoQU"
}
response = requests.post(url, json=data)
print(response.status_code, response.text)