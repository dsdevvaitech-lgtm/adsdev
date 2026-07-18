import requests

url = "https://script.google.com/macros/s/AKfycbyCOoJCs2W3t8L7qz_VbPLd8PTV1spAzheVhOKojWhVhaFhM2xMmXwfVCrlK1Xx7egp/exec"
payload = {"name": "Test", "month": "July", "amount": 100}
res = requests.post(url, json=payload)
print(res.status_code, res.text)
