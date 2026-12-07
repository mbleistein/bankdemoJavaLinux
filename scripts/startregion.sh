sleep 10
#curl -X 'POST' -H 'accept:application/json' -H 'Content-Type:application/json' -H 'X-Requested-With:XMLHttpRequest' -H 'Origin:http://localhost:10086' --cookie-jar cookie.txt -d '{}' 'http://localhost:10086/native/v1/regions/127.0.0.1/86/BANKDEMO/start'
python3 $(dirname -- "$0")/regionaction.py localhost 127.0.0.1 BANKDEMO start
