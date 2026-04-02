import hashlib #para el payin
import requests #para el payin
import time #para el payout
import hmac #para el payout
import json

def generate_verification(merchant_id, operation_number, amount, currency, key_monnet):
    verif = str(merchant_id) + operation_number + amount + currency + key_monnet
    return hashlib.sha512(verif.encode("utf-8")).hexdigest()

MERCHANT_ID = "00"
OPERATION_NUMBER = "12345"
AMOUNT = "10.00"
CURRENCY = "ARS"
KEY_MONNET = "mi_key_secreta"

verification = generate_verification(MERCHANT_ID, OPERATION_NUMBER, AMOUNT, CURRENCY, KEY_MONNET)

body = {
    "data": {
        "payinMerchantID": MERCHANT_ID,
        "payinAmount": AMOUNT,
        "payinCurrency": CURRENCY,
        "payinMerchantOperationNumber": OPERATION_NUMBER,
        "payinMethod": "TCTD",
        "payinVerification": verification,
        "payinCustomerName": "test",
        "payinCustomerLastName": "test",
        "payinCustomerEmail": "test@test.com",
        "payinCustomerPhone": "963852741",
        "payinCustomerTypeDocument": "DNI",
        "payinCustomerDocument": "10257466",
        "payinRegularCustomer": "test",
        "payinCustomerID": "test",
        "payinDiscountCoupon": "test",
        "payinLanguage": "ES",
        "payinExpirationTime": "120",
        "payinDateTime": "test",
        "payinTransactionOKURL": "https://www.yourwebsite.com/success",
        "payinTransactionErrorURL": "https://www.yourwebsite.com/error",
        "payinFilterBy": "test",
        "payinCustomerAddress": "test",
        "payinCustomerCity": "test",
        "payinCustomerRegion": "test",
        "payinCustomerCountry": "test",
        "payinCustomerZipCode": "test",
        "payinCustomerShippingName": "test",
        "payinCustomerShippingPhone": "963852741",
        "payinCustomerShippingAddress": "test",
        "payinCustomerShippingCity": "test",
        "payinCustomerShippingRegion": "test",
        "payinCustomerShippingCountry": "test",
        "payinCustomerShippingZipCode": "test",
        "payinProductID": "1",
        "payinProductDescription": "test",
        "payinProductAmount": "1",
        "payinProductSku": "1",
        "payinProductQuantity": "1",
        "URLMonnet": "https://cert.monnetpayments.com/api-payin/v1/online-payments",
        "typePost": "json"
    }
}

#print(body), comento esta linea porque la use para verificar que el body se estaba armando correctamente

URL = "https://cert.monnetpayments.com/api-payin/v1/online-payments"

response = requests.post(URL, json=body)
print(response.status_code)
print(response.json())

# Hasta aca va la implementacion del Payin 

MERCHANT_ID_PAYOUT = "22"

def build_sign_content(method, merchant_id, body_str, timestamp):
    resource_path = f"/api/v1/{merchant_id}/payouts"
    hashed_body = hashlib.sha256(body_str.encode("utf-8")).hexdigest()
    return f"{method}:{resource_path}?timestamp={timestamp}:{hashed_body}"

timestamp = str(int(time.time() * 1000))
print(build_sign_content("POST", MERCHANT_ID_PAYOUT, '{"test": "data"}', timestamp))

API_SECRET = "mi_api_secret"
API_KEY = "mi_api_key"

def generate_payout_signature(sign_content, api_secret):
    return hmac.new(
        api_secret.encode("utf-8"),
        sign_content.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()

sign_content = build_sign_content("POST", MERCHANT_ID_PAYOUT, '{"test": "data"}', timestamp)
signature = generate_payout_signature(sign_content, API_SECRET)
print("Signature:", signature)

def create_payout(merchant_id, api_key, api_secret):
    body = {
        "country": "ARG",
        "amount": 1000,
        "currency": "ARS",
        "orderId": "R123456",
        "description": "test payout",
        "beneficiary": {
            "name": "Sergio",
            "lastName": "test",
            "email": "test@test.com",
            "document": {
                "type": 2,
                "number": "11123456781"
            }
        },
        "destination": {
            "bankAccount": {
                "alias": "pruebaAliasCotelessa"
            }
        }
    }

    body_str = json.dumps(body, separators=(",", ":"))
    ts = str(int(time.time() * 1000))
    sign_content = build_sign_content("POST", merchant_id, body_str, ts)
    signature = generate_payout_signature(sign_content, api_secret)

    url = f"https://cert.api.payout.monnet.io/api/v1/{merchant_id}/payouts?timestamp={ts}&signature={signature}"
    headers = {"monnet-api-key": api_key}

    response = requests.post(url, json=body, headers=headers)
    print(response.status_code)
    print(response.json())

create_payout(MERCHANT_ID_PAYOUT, API_KEY, API_SECRET)

# Hasta aca va la implementacion del Payout 