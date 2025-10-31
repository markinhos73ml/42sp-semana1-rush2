comandos para utilizar na validação

ruff check

mypy --strict .

pytest test_loader.py

python3 loader.py "./arquivonaoexiste.txt"
python3 loader.py "./arquivovazio.txt"
python3 loader.py "./arquivovazio.txt"
python3 loader.py "./arquivovazio.jsonl"
python3 loader.py "./accounts.jsonl"
python3 loader.py "./accounts.csv"
