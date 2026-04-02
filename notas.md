
## Francisco Aguiar Parera

## Funcionamiento
tiene dos integraciones:

Payin se construye el body con los datos de la transacción y del cliente,
se genera un hash con los datos clave como firma de seguridad
(payinVerification), y se hace un POST al endpoint de Monnet.

Payout la autenticación es más compleja porque se están enviando fondos.
Se genera una firma combinando el método HTTP, el path, 
el timestamp y el body. La firma va en la URL como parametro
y el API Key en el header.

## Como correrlo
 dependencias:
pip install requests

Ejecutar:
python main.py

Las credenciales son de prueba.