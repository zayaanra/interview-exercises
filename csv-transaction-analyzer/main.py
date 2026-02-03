import csv

from datetime import datetime

NUM_COLUMNS = 5

def main():
    results = {
        "total_transactions": 0,
        "total_amount_by_currency": {},
        "transactions_by_user": {},
        "skipped_rows": 0
    }

    with open('test.csv', newline='') as f:
        reader = csv.reader(f, delimiter=',', quotechar='|')
        next(reader)

        skipped_rows = 0
        for row in reader:
            if len(row) != NUM_COLUMNS:
                skipped_rows += 1
                continue
            
            transaction_id, user_id, amount, currency, date = row

            if not currency:
                skipped += 1
                continue

            try:
                float(amount)
                datetime.strptime(date, "%m-%d-%Y")
            except:
                skipped_rows += 1
                continue

            results["total_transactions"] += 1
            results["total_amount_by_currency"][currency] = round(float(amount) + results["total_amount_by_currency"].get(currency, 0.0), 2)
            results["transactions_by_user"][user_id] = 1 + results["transactions_by_user"].get(user_id, 0)

        results["skipped_rows"] += skipped_rows
    
if __name__ == "__main__":
    main()