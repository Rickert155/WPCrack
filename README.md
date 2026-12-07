# WPCrack project

## Инструмент для проверки форм аутентификации веб-приложений на базе WordPress на наличие уязвимости к атакам методом перебора учётных данных (Brute Force).

> Инструмент разрабатывается и поддерживается исключительно в целях этичного тестирования на проникновение веб-приложений на WordPress.

> Использование данного инструмента допустимо только с разрешения владельца соответствующего сайта.

> Автор инструмента не несёт ответственности за незаконное использование данного инструмента третьими лицами.  


**Requirements**  
- GNU/Linux
- Firefox
- Python3 

### Добавление прокси
Инструмент поддерживает прокси socks5  

При первом запуске будет создана директория **~/.config/wpcrack** и в нее будет добавлен файл **settings.json** с дефолтными настройками прокси:
```json
{
    "proxy": {
        "schema": "https",
        "protocol": "socks5h://127.0.0.1:1080"
    }
}
```
Прокси будет использоваться в Selenium. Для работы без прокси значения ключей *schema* и *protocol* стоит оставить пустыми. В таком случае прокси использоваться не будет.  

### Обновление полей login/password
По умолчанию поля **login** и **password** имеют *name* **log** и **pwd**. Если на тестируемом веб-приложении поля отличаются - необходимо внести правки в *settings.json*.
```json
{
    "fields":{
        "login":"log",
        "password":"pwd",
        "submit":"wp-submit"
    }
}
```
### Headless режим
По умолчанию **headless** режим включен. Для отключения **headless** режима необходимо установить значение **False** для ключа **headless**.
```json
{
    "headless":false
}
```

### Логирование
Логи попыток запросов и ошибки фиксируются в **~/.config/wpcrack/logs/wpcrack.log**

### Как использовать
Для начала необходимо выяснить, какие есть пользователи.  

**Пассивный метод выявления пользователей**  
Для избежания большой нагрузки на веб-приложение стоит сначала использовать пассивный метод поиска пользователей веб-приложения. 
```sh
python3 -m wpcrack check-users \
        --url=https://example.com \
        --workers=20
```
Этот модуль проверяет:
- /wp-json/wp/v2/users/
- /wp-json/wp/v2/user/<id>
- /wp-json/wp/v2/posts/
- /wp-json/wp/v2/posts/<id>  

На большинстве веб-приложений в действительности будет запрещен доступ к **/wp-json/wp/v2/users**, по этой причине стоит попробовать перебор id пользователей. Это тоже не гарантирует поиск пользователей, но повышает на это шанс. Через api **/wp-json/wp/v2/posts** можно проверить посты веб-приложения, и проверя каждый по отдельности можно будет с большей вероятностью установить авторов, и как следствие, пользователей приложения.  

Данный модуль проверяет контроль доступа к api веб-приложения, которые могут выдать информацию о существующих пользователях системы и расширяет вектор атаки на само приложение.  

**Особенности/недостатки модуля**  
Модуль записывает результат в документ json следующих api:
- /wp-json/wp/v2/users/
- /wp-json/wp/v2/user/<id>

Модуль обрабатывает в многопоточном режиме только перебор пользователей. Это значит, что перебор постов может занять длительное время.  

**Активный метод выявление пользователей**  
```sh
python3 -m wpcrack brute-users \
         --url=https://example.com/wp-login.php \
         --users=users.txt
```
**brute-users** перебирает имена пользователей из словаря.  

## License
![wtfpl license logo](https://www.wtfpl.net/wp-content/uploads/2012/12/wtfpl-badge-2-64x15.png)  
```sh
            DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE
                    Version 2, December 2004

 Copyright (C) 2026 Rickert155 <maksim@webcadev.ru>

 Everyone is permitted to copy and distribute verbatim or modified
 copies of this license document, and changing it is allowed as long
 as the name is changed.

            DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE
   TERMS AND CONDITIONS FOR COPYING, DISTRIBUTION AND MODIFICATION

  0. You just DO WHAT THE FUCK YOU WANT TO.
```
