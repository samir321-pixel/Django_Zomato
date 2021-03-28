#!/usr/bin/env python
import http.client
import json
import ssl
import requests

# host = 'wsgateway.ot.denhaag.nl'
# request_url = 'https://wsgateway.ot.denhaag.nl/extern/afvalris/v1'
request_url = 'https://seda-dev.mycleancity.nl/translator/seda'

# certificate_file = 'certificate_key.key'
# certificate_secret= 'client_certificate.cer'

context = ssl.SSLContext(ssl.PROTOCOL_SSLv23)
# context.load_cert_chain(certfile=certificate_secret, keyfile=certificate_file)

# data = {
#     "state"         : "Gemeld",
#     "gemeente"      : "Gemeente Den Haag",
#     "organisatie"   : "HMS",
#     "signal_id"     : "1",
#     "incident_start_date"   : "",
#     "postcode"      : "2595SJ",
#     "huisnummer"    : "13",
#     "huisletter"    : "D",
#     "huisnummertoevoeging"  : "",
#     "fractie"       : "Afval",
#     "type_inzamelmiddel"    : "Verzamelcontainer",
#     "meldingcategorie"      : "Plastic",
#     "meldingtekst"  : "Vol",
#     "updated_at"    : "",
#     "gps_x"         : "52.768545",
#     "gps_y"         : "4.825336",
#     "bijlagen_melding": [
#         {
#             "bijlage_melding_naam"  : "Foto1",
#             "bijlage_melding_inhoud": ""
#         }
#     ],
#     "bijlagen_afhandeling"  : ""
# }


payload = {
    "state": "New",
    "gemeente": "Gemeente Den Haag",
    "organisatie": "HMS",
    "signal_id": "MOR5436",
    "incident_start_date": "2021-02-02T19:25:03.456+01:00",
    "postcode": "2515 BR",
    "huisnummer": 888,
    "huisletter": "A",
    "huisnummertoevoeging": "",
    "fractie": "Chemisch afval",
    "type_inzamelmiddel": "Accu",
    "meldingcategorie": "",
    "meldingtekst": "Bijplaatsing",
    "updated_at": "2012-02-02T19:25:03.456",
    "gps_x": "4.484715762147300 ",
    "gps_y": "52.25586154560260",
    "bijlagen_melding": [
        {
            "bijlage_melding_naam": "Foto1",
            "bijlage_melding_inhoud": ""
        }
    ],
    "bijlagen_afhandeling": ""
}

request_headers = {
    'Authorization': 'A!33#GhNop$889ejk9%',
    'Content-Type': 'application/json'
}

# Create a connection to submit HTTP requests
# connection = http.client.HTTPSConnection(host, port=443, context=context)

# Use connection to submit a HTTP POST request
# connection.request(method="POST", url=request_url, headers=request_headers, body=json.dumps(data))


connection = requests.post(request_url, data=json.dumps(payload), headers=request_headers)

# Print the HTTP response from the IOT service endpoint
# response = connection.getresponse()
# response = connection.json()
# print(connection.status)
# data = connection.read().decode()
print("\n\n\nConnection", connection, connection.json(), connection.status_code)

'''

HMS_API = 'https://wsgateway.ot.denhaag.nl/extern/afvalris/v1'

print("Creating a signal in HMS ....")

# JSON for HMS create report api 
data = {
    "state"         : "Gemeld",
    "gemeente"      : "Gemeente Den Haag",
    "organisatie"   : "HMS",
    "signal_id"     : "1",
    "incident_start_date"   : "",
    "postcode"      : "2595SJ",
    "huisnummer"    : "13",
    "huisletter"    : "D",
    "huisnummertoevoeging"  : "",
    "fractie"       : "Afval",
    "type_inzamelmiddel"    : "Verzamelcontainer",
    "meldingcategorie"      : "Plastic",
    "meldingtekst"  : "Vol",
    "updated_at"    : "",
    "gps_x"         : "52.768545",
    "gps_y"         : "4.825336",
    "bijlagen_melding": [
        {
            "bijlage_melding_naam"  : "Foto1",
            "bijlage_melding_inhoud": ""
        }
    ],
    "bijlagen_afhandeling"  : ""
}

# A call to HMS api
response = requests.post(HMS_API, json=data)

print("HMS api response code : ", response.status_code)
print("Response : ", response.text)

'''
