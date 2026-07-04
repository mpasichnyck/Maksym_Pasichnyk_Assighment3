deposit_account = {"client_id": "C1025","balance": 5000.0,"currency": "UAH",
"interest_rate": 0.08, # 8% річних
"is_active": True}

suma_vidsotkiv=deposit_account["balance"]*deposit_account["interest_rate"]
deposit_account["balance"]=deposit_account["balance"]+suma_vidsotkiv
deposit_account["last_update_type"]="interest accrual"
deposit_account["is_active"]=False
print(f"Інформація про клієнта з номером ID {deposit_account['client_id']}: {deposit_account}")